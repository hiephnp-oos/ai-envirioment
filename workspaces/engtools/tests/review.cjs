// Diagnostic observations for PLAN-REVIEW.md. No acceptance assertions.
const fs=require('fs'),vm=require('vm'),ctx=vm.createContext({})
vm.runInContext(fs.readdirSync('src/engine').sort().map(n=>fs.readFileSync('src/engine/'+n,'utf8')).join('\n'),ctx)
ctx.run({mode:'spc',a:{rows:ctx.parseCSV(fs.readFileSync('tests/fixtures/shift.csv','utf8'))},options:{order:'Sequence',rules:'12345678'}})
const rows=name=>ctx.reports.find(p=>p.name===name).rows.slice(1)
const points=rows('Control')
console.log({points:points.length,flagged:points.filter(r=>r[9]||r[14]).length,
  rules:points.flatMap(r=>[r[9],r[14]]).filter(Boolean).flatMap(x=>x.split(',')).length,
  dashboard:rows('Dashboard')[0][7]})
try {
  ctx.run({mode:'fish',a:{rows:[['6M','Cause','Status','Evidence or reason'],['Machien','x','Verified','ref']]},options:{}})
  console.log('Accepted fishbone rows',rows('Fishbone'))
} catch (e) { console.log('Rejected category',String(e)) }
