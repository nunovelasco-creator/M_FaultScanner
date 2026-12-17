#!/usr/bin/env python3
import json, shutil, subprocess, sys
from pathlib import Path
root=Path(sys.argv[1]).resolve()
overlay=Path(__file__).resolve().parent
app=root/'apps/dtc_scanner'
spec_path=app/'app.json'
spec=json.loads(spec_path.read_text(encoding='utf-8'))
assert spec['id']=='dtc_scanner' and spec['version']=='2.15.10'
main_path=app/'main.js'
s=main_path.read_text(encoding='utf-8')
def replace(old,new):
    global s
    if s.count(old)!=1: raise RuntimeError('Unexpected upstream: '+old[:100])
    s=s.replace(old,new,1)
replace("const DEMO = require('./demo');","const DEMO = require('./demo');\nconst { HiddenFaults, makeSheet, isPresentOrPending } = require('./hidden_faults');")
replace("        const FILE = path.join(ctx.dataDir, 'last_scan.json');","        const hidden = new HiddenFaults(ctx.dataDir, log);\n        const FILE = path.join(ctx.dataDir, 'last_scan.json');")
replace("        const listed = () => (only === null ? faults() : faults().filter((d) => d.addr === only));","""        const visibleFaults = () => hidden.visible(faults().filter(isPresentOrPending));
        const inSelectedUnit = (rows) => only === null ? rows : rows.filter((d) => d.addr === only);
        const listed = () => inSelectedUnit(visibleFaults());""")
replace("const f = faults(), active = f.filter((d) => d.status & 1).length, n =", "const f = visibleFaults(), active = f.filter((d) => d.status & 1).length, n =")
replace("im ? '+ ' + im + ' info' : 'stored'", "im ? '+ ' + im + ' info' : 'active or pending'")
replace("const act = e.dtcs.some((d) => d.status & 1), n = e.dtcs.length;", """const shownFaults = hidden.visible(e.dtcs.map((d) => Object.assign({addr:e.addr}, d)).filter(isPresentOrPending));
                const act = shownFaults.some((d) => d.status & 1), n = shownFaults.length;""")
replace("'faults') : 'OK', x + cw", "'faults') : e.nrc ? 'No data' : '0 visible', x + cw")
replace("if (/^Faults/.test(String(title)) && faults().length)", "if (/^Faults/.test(String(title)) && listed().length)")
replace("                const c = diff();\n                right = 'Last scan '", """                const rawChanges = diff();
                const visibleKeys = new Set(visibleFaults().map(d => fkey(d.addr,d)));
                const c = rawChanges && { at: rawChanges.at,
                    fresh: new Set(Array.from(rawChanges.fresh).filter(k => visibleKeys.has(k))),
                    gone: hidden.visible(rawChanges.gone.filter(isPresentOrPending)) };
                right = 'Last scan '""")
replace("        // Settings > Developer report as QR", """        // Separate read-only active/pending scan; do not overwrite normal scan history or clear anything.
        async function readHiddenFaults() {
            if (busy) throw new Error('Another diagnostic operation is running');
            busy = true;
            try {
                await getDiag();
                if (useDemo() || !diag || !diag.available) throw new Error('Real diagnostic connection required');
                const result = [];
                let answered = 0;
                const read = async (params, mem) => {
                    const replies = await diag.functional(0x19, params);
                    replies.forEach((uds, addr) => {
                        const p = parseDtcReply(uds, params);
                        if (p.ok) answered++;
                        p.dtcs.forEach(d => result.push({addr,code:d.code,status:d.status,mem}));
                    });
                };
                await read([0x02, 0x05], 'fault');
                if (!answered) throw new Error('No control unit answered');
                if (settings.get('info')) {
                    try { await read([0x17, 0x05, 0x01], 'info'); }
                    catch(e) { log.warn('Hidden faults info: ' + e); }
                }
                return result.filter(isPresentOrPending);
            } finally { busy = false; changed(); }
        }
        if (ctx.settingsRow) ctx.settingsRow({
            label: 'Hidden Faults',
            value: () => hidden.size + ' hidden from results and counters',
            open: () => makeSheet({
                store:hidden, scan:readHiddenFaults, name:ecuName, status:statusInfo, describe,
                changed:()=>{detail=null;page=0;scroll.faults.y=0;changed();}
            })
        });
        // Settings > Developer report as QR""")
# Faults uses the same filtered list and the same empty state regardless of exclusions.
replace("'No faults stored' : 'No answer'", "'No faults to display' : 'No answer'")
# Do not change raw diagnostic totals, Check Control, reports or original clear operation.
s=s.replace("'Fault Scanner'", "'M_Scanner'")
spec['title']='M_Scanner'
spec['version']='2.15.11'
for item in spec.get('texts',{}).values():
    if 'title' in item: item['title']='M_Scanner'
for screen in spec.get('screens',[]):
    if screen.get('title')=='Fault Scanner': screen['title']='M_Scanner'
spec['description'] += ' | Results and counters show active or pending faults and respect local exclusions. Experimental; test parked.'
main_path.write_text(s,encoding='utf-8')
spec_path.write_text(json.dumps(spec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
shutil.copyfile(overlay/'hidden_faults.js',app/'hidden_faults.js')
# Approved M_Scanner artwork, cropped to the native 140px icon.
icon = overlay/'m_scanner.png'
import hashlib
assert hashlib.sha256(icon.read_bytes()).hexdigest() == '4fd06187e8e9adbab29b9b959781226d509aa792d5f3149e00e4cdb09f057c83'
shutil.copyfile(icon, app/'icon.png')
print('Overlay applied; original diagnostics preserved.')
