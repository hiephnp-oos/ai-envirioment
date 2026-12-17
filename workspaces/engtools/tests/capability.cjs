const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict')
const ctx=vm.createContext({})
vm.runInContext(process.argv[2]?fs.readFileSync(process.argv[2],'utf8'):fs.readdirSync('src/engine').sort().map(p=>fs.readFileSync('src/engine/'+p,'utf8')).join('\n'),ctx)
function call(q){
 const res=ctx.bridge(JSON.stringify(q))
 if(res.startsWith('!'))throw Error(res)
 return q.op==='block'?res:JSON.parse(res)
}
function study(rows,adjust={},tablesOnly=false){
 const mode='capability',a={rows},c=call({op:'config',mode,selection:a,headers:rows[0].map(x=>x.toLowerCase()),nativeForm:true})
 assert(c.direct||adjust.stage)
 const result=call({op:'run',mode,a,tablesOnly,options:{...c.options,...adjust}})
 for(const [sheet,s] of result.sheets.entries()){
  for(let start=0;start<s.count;start+=2000){
   const lines=call({op:'block',sheet,start}).split('\n')
   assert.equal(lines.length,Math.min(2000,s.count-start))
   for(const line of lines)assert(line.split('\t').length<=s.width)
  }
  for(const spec of s.charts){
   const ref=result.sheets.find(p=>p.name===spec.extra.source)||s
   assert(spec.start>=2&&spec.end<=ref.count)
   for(const k of spec.y)assert(k>=1&&k<=ref.width)
   if(spec.type==='fit'&&spec.extra.traces){
    const t=spec.extra.traces
    assert.deepEqual(t.map(p=>p.y),spec.y)
    for(const p of t){
     assert(p.n+1<=s.count)
     for(const r of ctx.reports[sheet].rows.slice(1,p.n+1))assert(Number.isFinite(r[p.x-1])&&Number.isFinite(r[p.y-1]))
    }
   }
  }
 }
 return result
}
function sample(seed){return call({op:'sample',kind:'capability',seed}).rows}
for(let i=1;i<=60;i++){
 const a=sample(i),result=study(a)
 assert.equal(result.pages.length,5)
 const x=a.slice(1).map(r=>r[1]),m=x.reduce((s,v)=>s+v,0)/x.length
 const within=x.slice(1).reduce((s,v,j)=>s+Math.abs(v-x[j]),0)/(x.length-1)/1.1283791670955126
 const overall=Math.sqrt(x.reduce((s,v)=>s+(v-m)**2,0)/(x.length-1))
 const cap=ctx.reports.find(s=>s.name==='Capability').rows[1]
 for(const [j,sd] of [[5,within],[9,overall]])assert(Math.abs(cap[j]-Math.min(m-96,104-m)/(3*sd))<1e-8)
}
const a=sample(121)
const plain=study(a,{},true)
assert.equal(plain.pages.length,0)
assert(plain.sheets.every(p=>!p.charts.length&&!/^(Plot|Fit) /.test(p.name)))
const numbers=JSON.stringify(ctx.reports.find(p=>p.name==='Capability').rows)
study(a)
assert.equal(JSON.stringify(ctx.reports.find(p=>p.name==='Capability').rows),numbers)
for(const r of a.slice(1)){r[2]=99;r[3]=101}
study(a)
const fit=ctx.reports.find(s=>s.name.startsWith('Fit '))
assert.equal(fit.charts[0].extra.traces.length,6)
const values=ctx.reports.find(p=>p.name==='Capability').rows[1]
assert(Math.abs(values[5]-.2733471735)<1e-8&&Math.abs(values[9]-.2730793084)<1e-8)
assert.equal(fit.rows.slice(1).reduce((s,r)=>s+(r[3]||0),0),125)
for(const r of a.slice(1))r[2]=null
study(a)
assert.equal(study(a).pages[0].panel.cpk,'—')
for(const r of a.slice(1))r[1]=100
study(a)
assert.equal(ctx.reports.find(s=>s.name.startsWith('Fit ')).rows[1][3],125)
const b=sample(131)
for(let i=126;i<=4200;i++)b.push([i,100+Math.sin(i),96,104,100])
study(b)
const stages=[['Sequence','Measurement','LSL','USL','Stage']]
for(let i=0;i<80;i++)stages.push([i,100+i%5,95,105,Math.floor(i/5)])
assert.equal(study(stages,{stage:'Stage',limit:'2'}).pages.filter(p=>p.kind==='fit').length,2)
assert.equal(ctx.reports.find(p=>p.name==='Capability').rows.length,17)
console.log('Capability bridge passed: 60 seeded Cpk/Ppk pairs, limits, constant, blocks, staged budget')
