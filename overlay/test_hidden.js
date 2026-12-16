'use strict';
const assert=require('assert'), fs=require('fs'), os=require('os'),path=require('path');
const {HiddenFaults,isPresentOrPending}=require('./hidden_faults');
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
