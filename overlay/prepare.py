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
        const currentList = () => inSelectedUnit(faults().filter(isPresentOrPending));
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
replace("            const f = listed(), pages = scrolls ? 1 : Math.max(1, Math.ceil(f.length / perPage));","""            const f = listed(), pages = scrolls ? 1 : Math.max(1, Math.ceil(f.length / perPage));
            const excluded = currentList().length - f.length;""")
replace(" + (pages > 1 ? '  ' + (page + 1) + '/' + pages : ''), ["," + (pages > 1 ? '  ' + (page + 1) + '/' + pages : '') + (excluded ? '  (' + excluded + ' hidden)' : ''), [")
replace("            if (!f.length && phase !== 'scanning') {","""            if (!f.length && phase !== 'scanning' && excluded) {
                cv.text(excluded + ' faults hidden - see Settings', 800, 390 + mid, 32, t.warn, {align:'center',font:'bold'});
                return;
            }
            if (!f.length && phase !== 'scanning') {""")
replace("'No faults stored' : 'No answer'", "'No active or pending faults' : 'No answer'")
# Do not change raw diagnostic totals, Check Control, reports or original clear operation.
s=s.replace("'Fault Scanner'", "'M_FaultScanner'")
spec['title']='M_FaultScanner'
spec['version']='2.15.11'
for item in spec.get('texts',{}).values():
    if 'title' in item: item['title']='M_FaultScanner'
for screen in spec.get('screens',[]):
    if screen.get('title')=='Fault Scanner': screen['title']='M_FaultScanner'
spec['description'] += ' | Results and counters show active or pending faults and respect local exclusions. Experimental; test parked.'
main_path.write_text(s,encoding='utf-8')
spec_path.write_text(json.dumps(spec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
shutil.copyfile(overlay/'hidden_faults.js',app/'hidden_faults.js')
# Native 140px custom icon, using the original Canvas API.
icon_script=root/'kit/tools/m_fault_icon.js'
icon_script.write_text("""const fs=require('fs');
const {Canvas}=require('../runtime/canvas');
const c=new Canvas(140,140);
c.roundRect(2,2,136,136,22,'#111923');
c.strokeRoundRect(3,3,134,134,21,3,'#298cff');
for (const [x,col] of [[20,'#41c3ff'],[35,'#1554af'],[50,'#e90025']]) c.convex([[x,16],[x+13,16],[x+3,36],[x-10,36]],col);
c.text('M',83,37,29,'#ffffff',{font:'bold',align:'center'});
c.strokeRoundRect(24,49,80,48,6,5,'#ffffff');
c.fillRect(44,40,36,5,'#ffffff');c.fillRect(55,45,12,5,'#ffffff');
c.fillRect(15,62,9,24,'#ffffff');c.fillRect(104,62,12,24,'#ffffff');
c.circle(105,93,18,'#e1001a');c.text('!',105,103,27,'#ffffff',{font:'bold',align:'center'});
c.text('FAULT',70,125,18,'#ffffff',{font:'bold',align:'center'});
fs.writeFileSync(process.argv[2],c.png(9));""",encoding='utf-8')
subprocess.run(['node',str(icon_script),str(app/'icon.png')],check=True)
print('Overlay applied; original diagnostics preserved.')
