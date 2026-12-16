'use strict';
const fs = require('fs');
const path = require('path');
const key = d => String(d.addr) + ':' + String(d.code).toUpperCase() + ':' + (d.mem || 'fault');
// UDS status: bit 0 = testFailed (present), bit 2 = pendingDTC.
const isPresentOrPending = d => Number.isInteger(d.status) && d.status >= 0 && d.status <= 0xFF && (d.status & 0x05) !== 0;
class HiddenFaults {
    constructor(dir, log) {
        this.file = path.join(dir, 'hidden_faults.json');
        this.log = log;
        this.items = new Map();
        try {
            const rows = JSON.parse(fs.readFileSync(this.file, 'utf8'));
            if (Array.isArray(rows)) for (const d of rows) {
                if (d && Number.isInteger(d.addr) && /^[0-9A-F]{6}$/i.test(String(d.code))) this.items.set(key(d), d);
            }
        } catch (e) { if (e.code !== 'ENOENT') log.warn('Hidden faults load: ' + e); }
    }
    has(d) { return this.items.has(key(d)); }
    get size() { return this.items.size; }
    entries() { return Array.from(this.items.values()); }
    visible(rows) { return rows.filter(d => !this.has(d)); }
    toggle(d) {
        const next = new Map(this.items);
        if (next.has(key(d))) next.delete(key(d));
        else next.set(key(d), {addr:d.addr, code:d.code, mem:d.mem || 'fault', status:d.status});
        try {
            fs.writeFileSync(this.file + '.tmp', JSON.stringify(Array.from(next.values())), {mode:0o600});
            fs.renameSync(this.file + '.tmp', this.file);
            this.items = next;
            return true;
        } catch(e) { this.log.warn('Hidden faults save: ' + e); return false; }
    }
}
function makeSheet(o) {
    let rows = [], focus = 0, page = 0, running = false, saved = false, message = 'Scan for active and pending faults. Select a code to hide it.';
    function list() {
        const all = new Map((saved ? o.store.entries() : rows).map(d => [key(d), d]));
        return Array.from(all.values()).sort((a,b) => a.addr-b.addr || String(a.code).localeCompare(String(b.code)) || String(a.mem).localeCompare(String(b.mem)));
    }
    async function read() {
        if (running) return;
        running = true; rows = []; saved = false; page = 0; message = 'Reading active and pending faults...';
        try {
            rows = Array.from(new Map((await o.scan()).filter(isPresentOrPending).map(d => [key(d), d])).values());
            message = rows.length ? rows.length + ' active or pending faults. Select a code to hide it.' : 'No active or pending faults found.';
        }
        catch(e) { message = 'Scan failed: ' + String(e.message || e); }
        finally { running=false; }
    }
    function controls() {
        const all = list(), pages=Math.max(1,Math.ceil(all.length/5));
        page=Math.min(page,pages-1);
        const shown=all.slice(page*5,page*5+5);
        const a=[
            {x:40,y:48,w:270,h:50,label:running?'Reading...':'Scan active / pending',act:read},
            {x:1010,y:48,w:150,h:50,label:'Previous',act:()=>{page=Math.max(0,page-1);}},
            {x:1170,y:48,w:150,h:50,label:'Next',act:()=>{page=Math.min(pages-1,page+1);}},
            {x:1330,y:48,w:230,h:50,label:'Back',act:()=> 'close'},
            {x:1240,y:476,w:320,h:49,label:saved?'Scan results':'Saved hidden',act:()=>{
                if (running) return;
                saved=!saved; page=0;
                message=saved?'Saved exclusions. Select a code to show it again.':'Only active or pending faults from the last scan are listed.';
            }}
        ];
        shown.forEach((d,i)=>a.push({x:40,y:150+i*64,w:1520,h:56,d,act:()=>{
            if (running) return;
            if(o.store.toggle(d)){message=o.store.size+' excluded from fault results and counters.';o.changed();}
            else message='Could not save selection.';
        }}));
        return {a,pages,all};
    }
    return {
        title:'Hidden Faults',
        draw(r,t) {
            r.clear(t.bg);
            const {a,pages}=controls(); focus=Math.min(focus,a.length-1);
            a.forEach((b,i)=>{
                const selected=i===focus;
                r.roundRect(b.x,b.y,b.w,b.h,9,selected?(t.sel||t.accent):t.panel);
                if (!b.d) {r.text(b.label,b.x+b.w/2,b.y+33,24,t.text,{align:'center',font:'bold'});return;}
                const d=b.d, s=o.status(saved ? d.status : d.status & 0x05), hidden=o.store.has(d);
                r.text(d.code,b.x+18,b.y+35,28,t.text,{font:'bold'});
                const fit=(str,max)=>{str=String(str||'');while(str.length>1&&r.textWidth(str,22)>max)str=str.slice(0,-1);return str;};
                r.text(fit(o.name(d.addr),295),b.x+185,b.y+34,22,t.text);
                r.text(s.label+(d.mem==='info'?' INFO':''),b.x+515,b.y+34,22,t[s.sev]||t.text);
                r.text(fit(o.describe(d.addr,d.code),610),b.x+765,b.y+34,22,t.dim);
                const x=b.x+b.w-54,y=b.y+12;
                r.strokeRoundRect(x,y,32,32,4,2,t.text);
                if(hidden)r.polyline([[x+6,y+16],[x+13,y+23],[x+27,y+7]],4,t.text);
            });
            r.text('Hidden Faults  |  '+o.store.size+' hidden  |  '+(page+1)+'/'+pages,330,80,26,t.text,{font:'bold'});
            r.text(message.slice(0,130),40,130,22,t.dim);
            r.text('BMW Check Control and raw diagnostic reports are unchanged.',40,500,20,t.dim);
            return a.map((b,i)=>({x:b.x,y:b.y,w:b.w,h:b.h,act:()=>{focus=i;return b.act();}}));
        },
        move(d){focus=Math.max(0,Math.min(controls().a.length-1,focus+d));},
        press(){return controls().a[focus].act();},
        back(){return 'close';},
        top(){return focus===0;}
    };
}
module.exports={HiddenFaults,makeSheet,key,isPresentOrPending};
