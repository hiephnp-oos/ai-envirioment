const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict')
const ctx=vm.createContext({})
vm.runInContext(fs.readdirSync('src/engine').sort().map(p=>fs.readFileSync('src/engine/'+p,'utf8')).join('\n'),ctx)
function run(id,rows,params=''){
 const call=q=>{let s=ctx.bridge(JSON.stringify(q));if(s.startsWith('!'))throw Error(s);return s}
 const meta=JSON.parse(call({op:'feature',id,a:{rows},params}))
 const p=meta.sheets[0]
 assert(p.count>1&&p.width>0)
 return call({op:'block',sheet:0,start:0}).split('\n').map(r=>r.split('\t').map(x=>x[0]==='n'?+x.slice(1):x.slice(1)))
}
const x=[['X'],[1],[2],[3]]
assert.equal(run('A04',[['ID'],['A'],['A'],['A'],['B']]).filter(r=>r.at(-1)==='Duplicate').length,2)
assert.equal(run('A06',[['ID'],['a::b']],':')[1][1],'')
assert.equal(run('A07',[['X'],['1,5']],',')[1][0],1.5)
assert.throws(()=>run('A08',[['X'],['03/04/26']],'DMY'))
assert.equal(run('D01',x)[1][2],2)
assert.equal(run('D04',[['X'],...[1,2,3,4,5,6,7,8].map(n=>[n])]).length,5)
assert.equal(run('G02',x,'2')[1][3],1)
assert(Math.abs(run('G08',[['A','B'],[1,9],[11,3]])[1][1]-.00275945618522)<1e-10)
assert.equal(run('G13',[['X','Y'],[1,3],[2,5],[3,7]])[1][0],2)
assert.equal(run('E11',x,'0|1|1|3')[3][1],3)
assert.equal(run('E12',[['X'],[0],[0]],'0|1|0.5|5')[2][1],0)
assert.equal(run('H10',[['Plan','LotSize','SampleSize','Ac','Re','Inspected','Count'],['TRAIN',500,20,1,2,19,1]])[1][1],'Incomplete')
console.log('Wave regression checks passed')
assert.equal(run('G15',x,'1|2|0.05|0.8|1')[1][0],34)
assert.equal(run('G15',x,'1|2|0.05|0.8|2')[1][0],64)
assert.equal(run('G12',[['A','B'],[1,3],[2,4]])[1][0],0)
const study=[['Part','Operator','Trial','Measurement']]
for(let o=0;o<2;o++)for(let part=1;part<4;part++)for(let t=1;t<=2;t++)study.push([part,o,t,part+o+t])
assert(Math.abs(run('F04',study)[1][0]-Math.sqrt(Math.PI)/2)<1e-10)
assert.throws(()=>run('F12',study))
study.slice(1).forEach(r=>r[0]+=3*r[1])
assert(Math.abs(run('F12',study)[1][0]-.5)<1e-10)
assert.throws(()=>run('F04',study))
assert.throws(()=>run('E17',x,'1:3'))
assert.equal(run('D12',x)[2][0],'Lognormal')
function change(expr){return ctx.bridge(JSON.stringify({op:'references',formulas:[[1,2,expr]],top:1,bottom:2,left:1,right:2,mode:'absolute'}))}
assert.equal(JSON.parse(change('=A1&"A1"')).formulas[0][2],'=$A$1&"A1"')
for(const f of ['=A3','=INDIRECT("A1")','=Other!A1','=A1+[file]B1'])assert(change(f).startsWith('!'))

const attr=[['Defectives','Inspected'],...Array.from({length:25},()=>[9,10])]
ctx.run({mode:'spc',a:{rows:attr},options:{type:'defectives',chart:'p',measure:'Defectives',size:'Inspected',rowOrder:'yes'}})
assert.equal(ctx.reports.find(p=>p.name==='Control').rows[1][8],1)
assert(Math.abs(ctx.reports.find(p=>p.name==='Theoretical limits').rows[1][4]-1.1846049894)<1e-9)
const keys=['DEMO','R1','scheme','normal','II','major',1,'units']
const header=n=>Array.from({length:n},(_,i)=>'C'+i)
const plan=[...keys,100,500,20,1,2,'invented','single']
const lookup={op:'feature',id:'H10',a:{rows:[header(11),[...keys,500,20,1]]},b:{rows:[header(15),plan]}}
assert(!ctx.bridge(JSON.stringify(lookup)).startsWith('!'))
assert.equal(ctx.reports[0].rows[1][1],'Accept')
lookup.b.rows.push(plan)
assert(ctx.bridge(JSON.stringify(lookup)).startsWith('!'))
lookup.b.rows.pop()
lookup.b.rows[1][14]='redirect'
assert(ctx.bridge(JSON.stringify(lookup)).startsWith('!'))
const graph={op:'references',top:1,bottom:3,left:1,right:3,mode:'trace',formulas:[[1,2,'=$A$1+2'],[1,3,'=B1*3']]}
assert.deepEqual(JSON.parse(ctx.bridge(JSON.stringify(graph))).edges,[['1,2','1,1'],['1,3','1,2']])
graph.mode='keep'
assert.equal(JSON.parse(ctx.bridge(JSON.stringify(graph))).formulas[0][2],'=$A$1+2')
graph.formulas.push([1,1,'=C1'])
assert.equal(JSON.parse(ctx.bridge(JSON.stringify(graph))).formulas.length,0)
graph.mode='absolute'
assert(ctx.bridge(JSON.stringify(graph)).startsWith('!'))
