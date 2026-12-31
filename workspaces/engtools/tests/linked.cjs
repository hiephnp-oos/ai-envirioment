const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict')
const ctx=vm.createContext({})
vm.runInContext(fs.readdirSync('src/engine').sort().map(p=>fs.readFileSync('src/engine/'+p,'utf8')).join('\n'),ctx)
function call(q){
 const raw=ctx.bridge(JSON.stringify(q))
 if(raw[0]==='!')throw Error(raw)
 return JSON.parse(raw)
}
function setup(mode,kind,seed){
 const a=call({op:'sample',kind,seed})
 const options=call({op:'config',mode,nativeForm:true,selection:a,headers:a.rows[0].map(x=>x.toLowerCase())}).options
 const meta=call({op:'run',mode,options,a,quick:true,linked:true})
 function grid(name){
  const sheet=meta.sheets.findIndex(s=>s.name.startsWith(name)),p=meta.sheets[sheet]
  const {rows}=call({op:'grid',settings:JSON.stringify({mode,options}),a,sheet,name:p.name,width:p.width,height:p.count})
  assert.equal(rows.length,p.count)
  assert(rows.every(r=>r.length===p.width))
  return rows
 }
 return {rows:a.rows,grid,meta}
}
for(const seed of [1,42,121,999]){
 const {rows,grid,meta}=setup('capability','capability',seed)
 assert.equal(meta.pages.length,1)
 const initial=grid('Fit ')
 rows[1][1]=110
 const changed=grid('Fit ')
 assert.notEqual(initial[1][13],changed[1][13])
 assert.notEqual(initial[2][13],changed[2][13])
 assert.equal(changed[15][13],110)
 assert.equal(changed.reduce((sum,r,i)=>i?sum+r[1]:0,0),125)
 assert.notDeepEqual(initial.slice(1,19).map(r=>r[1]),changed.slice(1,19).map(r=>r[1]))
 const width=changed[2][0]-changed[1][0]
 assert(Math.abs(changed[1][0]+(changed[1][4]*18-.5)*width-changed[6][13])<1e-9)
 rows[1][2]=99
 assert.throws(()=>grid('Fit '),/specification/)
 for(const row of rows.slice(1)){row[2]=99;row[1]=100}
 const constant=grid('Fit ')
 assert.equal(constant[1][13],'-')
 assert.equal(constant[9][13],99)
 assert.equal(Math.max(...constant.slice(1).map(r=>r[1])),125)
 const dashboard=setup('dashboard','imr',seed)
 const old=dashboard.grid('Dashboard')
 dashboard.rows[2][1]=130
 assert.notEqual(dashboard.grid('Dashboard')[1][3],old[1][3])
 assert.equal(dashboard.grid('Control')[2][17],130)
 const pareto=setup('pareto','pareto',seed)
 pareto.rows[6][1]=1000
 const sorted=pareto.grid('Pareto')
 assert.equal(sorted[1][1],1000)
 assert.equal(sorted.at(-1)[2],1)
 const gage=setup('gage','gage',seed)
 const v=gage.grid('Variation')
 gage.rows[1][3]+=5
 assert.notEqual(gage.grid('Variation')[5][4],v[5][4])
 gage.rows[1][3]=''
 assert.throws(()=>gage.grid('Variation'))
}
console.log('Linked grids passed: 4 seeds, capability bins, limits, constant, Dashboard signals, Pareto re-sort, GRR and invalid edits')
