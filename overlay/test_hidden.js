'use strict';
const assert=require('assert'), fs=require('fs'), os=require('os'),path=require('path');
const {HiddenFaults,makeSheet,isPresentOrPending}=require('./hidden_faults');
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'m-fault-'));
const log={warn:()=>{}};
try {
 const a={addr:7,code:'21F25A',mem:'fault',status:4}, active={...a,status:1}, other={...a,addr:8}, info={...a,mem:'info'};
 let h=new HiddenFaults(dir,log);
 assert(h.toggle(a));assert(h.has(active));assert(!h.has(other));assert(!h.has(info));
 const raw=[active,other,info]; assert.deepStrictEqual(h.visible(raw),[other,info]);assert.equal(raw.length,3);
 const scan=[active,{...other,status:0x04},{...other,status:0x08},{...other,status:0x20},{...other,status:0x80},{...other,status:0},{...other,status:undefined},{...other,status:-1},{...other,status:0x100},{...info,status:0x85}];
 const verified=h.visible(scan.filter(isPresentOrPending));
 assert.deepStrictEqual(verified,[scan[1],scan[9]]);
 assert.equal(scan.length,10,'raw diagnostics stay untouched');
 h=new HiddenFaults(dir,log);assert(h.has(active));assert.equal(h.size,1);assert(h.toggle(active));assert.equal(h.size,0);
 assert.equal(new HiddenFaults(dir,log).size,0);
 fs.rmSync(dir,{recursive:true});assert(!h.toggle(a));assert.equal(h.size,0);
 console.log('Hidden faults tests passed');
}finally{fs.rmSync(dir,{recursive:true,force:true});}

;(async () => {
    const dir=fs.mkdtempSync(path.join(os.tmpdir(),'m-fault-sheet-'));
    try {
        const store=new HiddenFaults(dir,log), active={addr:7,code:'100001',status:1}, pending={addr:8,code:'200002',status:4};
        const stale={addr:7,code:'300003',status:8}, saved={addr:9,code:'400004',status:8};
        assert(store.toggle(saved));
        const paints=[];
        let refreshes=0;
        const sheet=makeSheet({store,scan:async()=>[active,pending,stale,pending],status:()=>({label:'',sev:'text'}),name:()=>'',describe:()=>'',changed:()=>refreshes++});
        const draw=()=>{paints.length=0;return sheet.draw({clear(){},roundRect(){},strokeRoundRect(){},polyline(){},textWidth(){return 0;},text(s){paints.push(String(s));}},{});};
        await draw()[0].act(); const buttons=draw();
        assert(paints.includes(active.code)&&paints.includes(pending.code));
        assert(!paints.includes(stale.code)&&!paints.includes(saved.code));
        assert.equal(paints.filter(x=>x===pending.code).length,1);
        buttons[5].act();
        assert(store.has(active)&&refreshes===1);
        assert.deepStrictEqual(store.visible([active,pending].filter(isPresentOrPending)),[pending]);
        draw()[4].act(); const savedButtons=draw();
        assert(paints.includes(saved.code)&&paints.includes(active.code));
        savedButtons[5].act(); assert(!store.has(active)&&refreshes===2);
        console.log('Hidden Faults button, saved exclusions and shared visibility tests passed');
    } finally {fs.rmSync(dir,{recursive:true,force:true});}
})().catch(e=>{console.error(e);process.exitCode=1;});
