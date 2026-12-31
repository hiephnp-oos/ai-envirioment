const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict')
const ctx=vm.createContext({})
vm.runInContext(fs.readdirSync('src/engine').sort().map(p=>fs.readFileSync('src/engine/'+p,'utf8')).join('\n'),ctx)
function call(q){
 const raw=ctx.bridge(JSON.stringify(q))
 if(raw[0]==='!')throw Error(raw)
 return JSON.parse(raw)
}
const a=call({op:'sample',kind:'imr',seed:121});a.rows=a.rows.slice(0,101).map(x=>x.slice(0,2))
const mode='dashboard',options=call({op:'config',mode,nativeForm:true,selection:a,headers:a.rows[0].map(x=>x.toLowerCase())}).options
const q={op:'run',mode,options,a,quick:true,linked:true}
const meta=call(q)
function grid(i,m=meta){
 const p=m.sheets[i]
 return call({op:'grid',settings:JSON.stringify({mode,options}),a,sheet:i,name:p.name,width:p.width,height:p.count}).rows
}
assert.deepEqual(meta.sheets.slice(0,2).map(p=>[p.name,p.count,p.width]),[['Control',101,20],['Dashboard',2,12]])
const control=grid(0),db=grid(1)
assert.deepEqual(db[0],['Group','Stage','n','Mean','s','Ppk','Cpk','Signals','Status','Chart','Method','Flagged points'])
assert.equal(control[1][10],null) // ETGrid emits CVErr(xlErrNA), MIN over this series is an error
assert.equal(meta.sheets[0].charts[1].y[0],11)
assert.equal(db[1][2],100)
assert.deepEqual(db[1].slice(5,7),['',''])
assert.equal(typeof db[1][3],'number')
assert(Math.abs(db[1][3]-100.35683)<1e-9)
a.rows[1][1]+=50
assert(Math.abs(grid(1)[1][3]-db[1][3]-.5)<1e-9)
assert.equal(grid(0)[1][5],a.rows[1][1])
a.rows.forEach((r,i)=>r.push(i?(i%2?'A':'B'):'Lot'))
options.groups='Lot'
const grouped=call(q),g=grid(1,grouped)
assert.deepEqual(g.slice(1).map(r=>r[2]),[50,50])
a.rows[1][1]-=50
assert(Math.abs(grid(1,grouped)[1][3]-g[1][3]+1)<1e-9)
const vba=fs.readFileSync('src/vba/Reports.bas','utf8')
assert(vba.includes('If Not extra.Exists("linked") And (kind = "line"'))
console.log('Dashboard seed 121, missing first MR, +0.5 D2, grouped +1 and linked axis guard passed')
