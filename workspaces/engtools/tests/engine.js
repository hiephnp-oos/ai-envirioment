const fs=require('fs'),vm=require('vm'),assert=require('assert');
const ctx=vm.createContext({});
vm.runInContext(fs.readdirSync('src/engine').sort().map(n=>fs.readFileSync('src/engine/'+n,'utf8')).join('\n'),ctx);
const e=require('./reference/answers.json'),constants=require('./reference/constants.json');
function near(x,y,t=1e-6){if(Array.isArray(y)){assert.equal(x.length,y.length);y.forEach((v,i)=>near(x[i],v,t));}else assert(Math.abs(x-y)<=t*Math.max(1e-10,Math.abs(y)),x+' vs '+y);}
function fixture(n){return {rows:ctx.parseCSV(fs.readFileSync('tests/fixtures/'+n+'.csv','utf8'))};}
function run(mode,a,options={},b,extra={}){ctx.run({mode,a:typeof a==='string'?fixture(a):a,options,b:typeof b==='string'?fixture(b):b,...extra});return ctx.reports;}
function rows(name){return ctx.reports.find(p=>p.name===name).rows.slice(1);}
function reject(fn){assert.throws(fn);}
assert.equal(ctx.bridge('{"op":"smoke"}'),'OK');
for(const n in constants)near([...ctx.rangeD[n],ctx.c4(+n)],constants[n],5e-5);
for(const s of ['n5','reordered']){
 run('inspect',s);near([...rows('Results')[0].slice(1,6),...rows('Histogram').map(r=>r[3])],e.n5,1e-9);
}
for(const n of [0,1,2,8,16,32,128,50000]){
 run('inspect','n'+n);
 assert.equal(rows('Histogram').reduce((s,r)=>s+r[3],0),n);
}
run('inspect','groups');assert.equal(rows('Results').length,13);assert.equal(ctx.reports.find(p=>p.name==='Histogram').charts.length,12);
reject(()=>run('clean','collision'));run('inspect','traps',{unitColumn:'Unit'});assert.equal(rows('Included').length,0);
assert.equal(ctx.number('1,234'),null);assert.equal(ctx.number('1e-3'),.001);
for(const s of [true,false,'1.2a','1e309','1e-400','',null])assert.equal(ctx.number(s),null);
ctx.cfg.decimal=',';assert.equal(ctx.number('1,5'),1.5);ctx.cfg.thousands='yes';assert.equal(ctx.number('1.234,5'),1234.5);
assert.equal(ctx.number('11.22,3'),null);assert.equal(ctx.stamp(60,false),null);assert.equal(ctx.stamp('2025-02-29',false),null);
assert.equal(ctx.parseCSV('"a""b","a\r\nb"')[0][1],'a\r\nb');reject(()=>ctx.parseCSV('"bad'));assert.equal(ctx.encodeCSV([['001','=x','+y','-z','@a']]).risks,4);
const wide=fixture('wide'),long=run('stack',wide)[0];assert.equal(JSON.stringify(run('unstack',long)[0].rows),JSON.stringify(wide.rows));
reject(()=>run('stack',{rows:[['ID','A'],['X',1],['X',2]]}));
run('bom','bomA',{},'bomB');assert.equal(rows('Added')[0][1],'C');assert.equal(rows('Deleted')[0][1],'A');assert.equal(rows('Changed')[0][1],'revision');
run('merge','bomA',{keys:'Child'},'bomB');assert.equal(rows('Unused').length,1);assert.equal(rows('Merge')[0][0],'Unmatched');
run('combine',null,{},null,{files:[fixture('wide'),fixture('bomA')]});assert.equal(rows('Combined').length,4);
run('fill',{rows:[['ID'],['x'],[''],['']]});assert.equal(rows('Fill log').length,2);
run('split','wide');assert.equal(ctx.reports.length,3);
console.log('M1/M2 data cases including 50k rows passed');
let s=e.stable,opts={order:'Sequence',lsl:'8',usl:'20'};
run('capability','stable',opts);
const cap=rows('Capability')[0];near([cap[2],cap[3],cap[8],cap[9],cap[13],cap[14],cap[24]],[s.within,s.s,s.pp,s.ppk,...s.ad,s.ppm]);near(cap.slice(25),[...s.ci,...s.pkci]);
let v=ctx.indices([14,16,18],2,8,20,16,.95);near([v.c.width,v.c.k,v.c.high,v.c.low],e.nist,1e-9);
for(const [type,sizes,kind] of [['measurement',[1],'I-MR'],['measurement',[2],'Xbar-R'],['measurement',[11],'Xbar-S'],['measurement',[2,3],'Xbar-S'],['defects',[3],'c'],['defects',[2,3],'u'],['defectives',[3],'np'],['defectives',[2,3],'p']])assert.equal(ctx.recommend(type,sizes),kind);
for(const type of ['defects','defectives']){
 const staged={rows:[['Count','Size','Stage'],[1,10,'A'],[3,10,'A'],[2,30,'B'],[4,20,'B']]};
 const params={type,measure:'Count',rowOrder:'yes',stage:'Stage'};
 run('spc',staged,params);
 near(rows('Control').map(r=>r[5]),[.1,.3,2/30,.2]);
 near(rows('Control').map(r=>r[6]),[.2,.2,.12,.12]);
 reject(()=>run('spc',staged,{...params,chart:type==='defects'?'c':'np'}));
 let options={type,measure:'Count',rowOrder:'yes'};run('spc','attributes',options);let a=fixture('attributes');a.rows.slice(1).forEach(r=>r[1]=10);run('spc',a,options);
}
run('spc','stable',{...opts,subgroup:'Batch',chart:'Xbar-S'});assert.equal(rows('Control').length,30);
run('spc','stable',{...opts,stage:'Stage'});assert.equal(rows('Dashboard').length,2);
reject(()=>run('spc','stable',{...opts,stage:'Stage',freeze:'yes'}));
reject(()=>run('spc','n5',{rowOrder:'yes',freeze:'yes'}));
run('spc','constant',{rowOrder:'yes'});run('spc','shift',opts);assert(rows('Dashboard')[0][7]>0);
let sh=fixture('shift'),base={rows:sh.rows.slice(0,101)},next={rows:[sh.rows[0],...sh.rows.slice(101)]};
run('update',next,opts,base);let ctrl=rows('Control');assert.equal(ctrl[0][6],ctrl[110][6]);assert(ctrl[110][9]);
for(const [i,z] of [[1,[4]],[2,Array(9).fill(1)],[3,[1,2,3,4,5,6]],[4,Array.from({length:14},(_,i)=>i%2)],[5,[2.5,2.5,0]],[6,[2,2,2,2,0]],[7,Array(15).fill(.1)],[8,[2,-2,2,-2,2,-2,2,-2]]])assert.equal(ctx.nelson(z,String(i)),String(i));
console.log('M3 limits, distributions, estimates and signals passed');
for(const name of ['gage','cross']){
 run('gage',name);near(rows('ANOVA').slice(0,4).map(r=>r[3]),e[name].ms);near(rows('Variation').slice(0,4).map(r=>r[1]),e[name].variance);assert.equal(rows('Variation')[6][1],e[name].ndc);
}
run('design');assert.equal(rows('Study').length,90);
run('pareto','pareto',{count:'Count'});near(rows('Pareto').map(r=>r[1]),e.pareto);
run('oee','oee');near(rows('Production')[0][4],e.OEE);assert(rows('Production')[1][2]>1);
run('tolerance','stack');near(rows('Stack')[0].slice(0,3),e.stack);
run('convert','n5');near(rows('Trial')[0][3],8/25.4);
run('spec','n5',{lsl:'9'});assert.equal(rows('Trial')[0][3],'FAIL');
let preset=JSON.stringify({version:1,name:'Weekly',mode:'inspect',options:{supplier:'Supplier',unitColumn:'Unit'}});
assert.equal(ctx.readPreset(preset).version,2);
for(const p of ['{',preset.replace('1','3'),preset.replace('Supplier','../../path'),preset.replace('supplier','macro')])reject(()=>ctx.readPreset(p));
run('workflow',null,{lsl:'8',usl:'12'},null,{saved:preset,files:['weekly0','weekly1'].map(fixture)});assert.equal(rows('Dashboard').length,4);
reject(()=>ctx.validate('workflow',{steps:'shell'},true));
if(process.argv[2]){
 const data=fs.readFileSync(process.argv[2]).toString('base64');
 assert.equal(ctx.readFileData({data}).rows[1][0],'00123');
 reject(()=>ctx.readFileData({data:data.slice(0,200)}));
}
console.log('M4-M6 study, manufacturing, workflow and schema cases passed');
if(process.argv[3])reject(()=>ctx.readFileData({data:fs.readFileSync(process.argv[3]).toString('base64')}));
let initial=run('spc',base,{...opts,freeze:'yes'}),lock=ctx.readPreset(rows('Frozen')[0][0]);
let history=initial.find(x=>x.name==='History');
let one=run('update',{rows:next.rows.slice(0,7)},lock.options,base,{history});
let pre=rows('Control')[0][6];history=one.find(x=>x.name==='History');
run('update',{rows:next.rows.slice(0,7)},lock.options,base,{history});
assert.equal(rows('History').length,106);
let changed=JSON.parse(JSON.stringify(next.rows.slice(0,2)));
changed[1][changed[0].indexOf('Measurement')]=999;
assert.throws(()=>run('update',{rows:changed},lock.options,base,{history}),/Existing reading changed/);
run('update',{rows:[next.rows[0],...next.rows.slice(7)]},lock.options,base,{history});
assert.equal(rows('Control').length,112);near(rows('Control')[111][6],pre);
reject(()=>run('gage',{rows:fixture('gage').rows.slice(0,-1)}));
reject(()=>run('fish',{rows:[['6M','Cause','Status','Evidence or reason'],['People','x','Verified','']]}));
run('fish',{rows:[['6M','Cause','Status','Evidence or reason'],['People','x','Verified','ref']]});
assert(ctx.reports[0].fish);
let attr=fixture('attributes');attr.rows[2][1]=0;reject(()=>run('spc',attr,{type:'defects',measure:'Count',rowOrder:'yes'}));
reject(()=>run('spc','stable',{order:'Stage'}));
reject(()=>run('spc','attributes',{type:'defects',measure:'Count',rowOrder:'yes',chart:'c'}));
run('spc','stable',{...opts,exclude:'2',cause:'calibration'});assert.equal(rows('Control')[0][9],'Excluded');
run('capability','stable',{order:'Sequence',usl:'20'});assert.equal(rows('Capability')[0][4],undefined);
let mixed={rows:[['Measurement','Batch'],[1,1],[2,1],[3,2],[4,2],[5,2]]};
run('spc',mixed,{rowOrder:'yes',subgroup:'Batch'});assert.equal(rows('Dashboard')[0][10],'Xbar-S');
reject(()=>run('spc',mixed,{rowOrder:'yes',subgroup:'Batch',chart:'Xbar-R'}));
function simulation(){
 // Fixed in advance. At least 185 of seeds 1..200 within 0.3 of mu=0 and 0.3 of sigma=1.
 // Rule 2 on nine planted values at +2 sigma must signal by observation 109 in all studies.
 let pass=0,detected=0;
 for(let seed=1;seed<=200;seed++){
  let state=seed*217;
  function uniform(){state=state*16807%2147483647;return state/2147483647;}
  let x=Array.from({length:100},()=>Math.sqrt(-2*Math.log(uniform()))*Math.cos(2*Math.PI*uniform()));
  let base={rows:[['Measurement'],...x.map(v=>[v])]},next={rows:[['Measurement'],...Array.from({length:9},()=>[2])]};
  run('update',next,{rowOrder:'yes',rules:'2'},base);
  let points=rows('Control'),mean=points[0][6],sigma=(points[0][8]-mean)/3;
  if(Math.abs(mean)<.3&&Math.abs(sigma-1)<.3)pass++;
  if(points[108][9]==='2')detected++;
 }
 console.log('Simulation of production JS engine',pass,detected,'of 200');assert(pass>=185&&detected===200);
}
simulation();
for(let kind of ['p','np','c','u']){
 let a=fixture('attributes');if(kind==='np'||kind==='c')a.rows.slice(1).forEach(r=>r[1]=10);
 run('spc',a,{type:kind==='p'||kind==='np'?'defectives':'defects',measure:'Count',rowOrder:'yes',chart:kind});
 near(rows('Control')[0][6],e.attribute[kind][0]);near(rows('Control').map(r=>r[8]),e.attribute[kind][1]);
}
for(let method of ['Xbar-R','Xbar-S']){
 run('capability',{rows:[['Measurement','Group'],[1,1],[2,1],[4,2],[6,2],[7,3],[11,3]]},{rowOrder:'yes',subgroup:'Group',chart:method,usl:'15'});
 near([rows('Control')[0][6],rows('Capability')[0][2]],method==='Xbar-R'?e.xbarR:e.xbarS);
}
console.log('Independent attribute and Xbar limits passed');

// Exercise the real form bridge, including VBA-JSON's escaped LF expansion.
{
 const [lengths,defects]=[[["Sequence","Measurement"],[1,100],[2,101],[3,99],[4,100],[5,102],[6,100],[7,99],[8,101],[9,100],[10,98],[11,101],[12,100],[13,99],[14,100],[15,101],[16,102],[17,99],[18,100],[19,101],[20,100],[21,98],[22,100],[23,101],[24,99],[25,100],[26,101],[27,100],[28,99],[29,100],[30,110]],[["Category","Count"],["Bavia",20],["Tray xuoc",42],["Bien dang",8],["Sai kich thuoc",18],["Nut",7],["Khac",5]]];
 for(const mode of ['capability','spc','dashboard','pareto']){
  const rowsIn=mode==='pareto'?defects:lengths;
  const q={op:'config',nativeForm:true,mode,headers:rowsIn[0].map(x=>x.toLowerCase())};
  const form=JSON.parse(ctx.bridge(JSON.stringify(q)));
  assert(!form.edit.includes('\r')&&form.edit.includes('\n'));
  const box=form.edit.replace(/\n/g,'\r\n');
  const round=ctx.configure({...q,edit:box});
  assert.equal(round.edit,form.edit);
  assert.equal(round.options[mode==='pareto'?'count':'order'],mode==='pareto'?'Count':'Sequence');
  reject(()=>ctx.configure({...q,edit:box.replace(/[\r\n]/g,'')}));
  reject(()=>ctx.configure({...q,edit:'bogus=no'}));
  reject(()=>ctx.configure({...q,edit:'limit=12\nlimit=10'}));
  const short=mode==='pareto'?'category=Category\ncount=Count':'measure=Measurement\norder=Sequence\nunit=mm\nlsl=95\nusl=105\nchart=auto';
  for(const delim of ['\n','\r','\r\n','\r\r\n']){
   const {options}=JSON.parse(ctx.bridge(JSON.stringify({...q,edit:short.replace(/\n/g,delim)})));
   const reports=run(mode,{rows:rowsIn.map(r=>r.slice())},options);
   const charts=name=>reports.find(p=>p.name===name).charts;
   if(mode==='pareto'){
    assert.equal(charts('Pareto')[0].type,'pareto');near(rows('Pareto')[2][2],.8);
   }else{
    assert.equal(charts('Control').length,2);
    assert(charts('Control').every(c=>c.start===2&&c.end===31));
    assert.equal(charts('Dashboard').length,1);
    assert.equal(rows('Control')[29][9],'1');near(rows('Capability')[0][5],1.01077698279);
   }
  }
  reject(()=>ctx.readPreset(JSON.stringify({version:2,mode,name:'Short',options:{}})));
 }
 console.log('Analysis form round trips and chart specifications passed');
}
