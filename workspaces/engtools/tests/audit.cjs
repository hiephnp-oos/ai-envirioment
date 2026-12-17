const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict')
const ctx=vm.createContext({})
vm.runInContext(process.argv[2]?fs.readFileSync(process.argv[2],'utf8'):fs.readdirSync('src/engine').sort().map(p=>fs.readFileSync('src/engine/'+p,'utf8')).join('\n'),ctx)
let failures=0
function test(name,fn){try{fn();console.log('PASS',name)}catch(e){failures++;console.error('FAIL',name,e.message.slice(0,160))}}
function config(q){const a=ctx.bridge(JSON.stringify({op:'config',...q}));if(a.startsWith('!'))throw Error(a);return JSON.parse(a)}
const modes=Object.keys(ctx.schema)
test('Settings survives loss of every line break',()=>{
 const q={mode:'settings'},form=config(q)
 assert.deepEqual(config({...q,edit:form.edit.replace(/[\r\n]/g,'')}).options,form.options)
})
test('Partial settings, round trip and strict stored presets',()=>{
 const options=config({mode:'settings',edit:'decimal=,\r\nrules=1234'}).options
 assert.equal(Object.keys(options).length,15)
 const settings=JSON.stringify({name:'_defaults',version:2,mode:'settings',options})
 for(const mode of modes){
  const q={mode,settings,nativeForm:true},form=config(q)
  assert.equal(form.options.decimal,',');assert.equal(form.options.rules,'1234')
  assert.deepEqual(config({...q,edit:form.edit.replace(/\n/g,'\r\n')}),form)
  const saved=JSON.stringify({name:'Study',version:2,mode,options:form.options})
  assert.deepEqual(config({mode,saved,nativeForm:true}),form)
 }
 for(const edit of ['','rules=90','decimal=x','alpha=1','bars=1','parts=1','operators=1','trials=1','limit=0','confidence=1','good=40','__proto__=x','cpk=1\ncpk=2'])assert.throws(()=>config({mode:'settings',edit}),edit)
 assert.throws(()=>config({mode:'settings',settings:'{}'}))
})
test('All '+modes.length+' legacy editors preserve boundaries',()=>{
 for(const mode of modes){const q={mode},f=config(q);assert.deepEqual(config({...q,edit:f.edit.replace(/[\r\n]/g,'')}).options,f.options)}
})
test('Fishbone rejects unknown 6M',()=>assert.throws(()=>ctx.run({mode:'fish',options:{},a:{rows:[['6M','Cause','Status','Evidence or reason'],['Machien','x','Verified','ref']]}})))
test('Shift reports individual rule hits and flagged points',()=>{
 ctx.run({mode:'spc',options:{order:'Sequence',rules:'12345678'},a:{rows:ctx.parseCSV(fs.readFileSync('tests/fixtures/shift.csv','utf8'))}})
 const row=ctx.reports.find(p=>p.name==='Dashboard').rows[1]
 assert.equal(row[7],62);assert.equal(row[11],23)
})
if(process.argv[3])test('First sheet resolved through workbook relationships',()=>{
 const data=fs.readFileSync(process.argv[3]).toString('base64')
 assert.equal(ctx.readFileData({data}).rows[1][0],'first visible')
})
test('CSV exported over VBA-JSON has exactly one CRLF per record',()=>{
 const rows=[['ID','Name'],['001','a\\n'],['002','x']]
 const raw=ctx.bridge(JSON.stringify({op:'csv',rows}))
 const decoded=JSON.parse(raw.replace(/\\(\\|n)/g,(m,c)=>c==='n'?'\\r\\n':m))
 assert.equal(decoded.csv,'"ID","Name"\r\n"001","a\\n"\r\n"002","x"')
})
test('Compare, combineOpen and clean run on synthetic inputs',()=>{
 const a={rows:[['ID','Value'],['a',1]]},b={rows:[['ID','Value'],['a',2]]}
 ctx.run({mode:'compare',a,b,options:{}})
 assert.equal(ctx.reports[0].rows[1][3],2)
 ctx.run({mode:'combineOpen',files:[a,b],options:{}})
 assert.equal(ctx.reports[0].rows.length,3)
 ctx.run({mode:'clean',a,options:{}})
 assert.equal(ctx.reports[0].rows.length,2)
})
process.exitCode=failures?1:0
test('Compact picker preserves advanced settings and routes chart pages',()=>{
 const head=['sequence','measurement']
 for(const mode of modes){
  if(mode==='settings')continue
  const form=config({mode,nativeForm:true,headers:head})
  assert(form.primary.length<=7)
  const fields=[...form.primary,...form.more]
  assert.equal(new Set(fields).size,fields.length)
  assert(fields.every(k=>k in form.options))
  assert(Object.keys(ctx.schema[mode]).every(k=>fields.includes(k)))
  assert.deepEqual(config({mode,nativeForm:true,headers:head,edit:form.edit}).options,form.options)
 }
 const spc=config({mode:'spc',headers:head,nativeForm:true})
 assert.equal(spc.options.order,'Sequence')
 assert(!spc.primary.includes('rules'))
 const data={rows:[['Sequence','Measurement'],[1,10],[2,11],[3,9],[4,12],[5,18]]}
 const r=ctx.run({mode:'spc',a:data,options:spc.options})
 assert(!r.preview.includes('[['))
 assert.equal(r.pages.length,2)
 assert.equal(r.pages[0].name,'Control')
 assert(!r.sheets[0].charts[0].title.includes('[]'))
 assert(r.sheets[0].charts[1].title.includes('Moving range'))
 const cap=ctx.run({mode:'capability',a:data,options:{order:'Sequence',lsl:'5',usl:'15'}})
 assert.equal(cap.pages[0].kind,'fit')
 assert(cap.pages[0].summary.includes('Cpk'))
 const pareto=ctx.run({mode:'pareto',options:{count:'Count'},a:{rows:[['Category','Count'],['A',80],['B',20]]}})
 assert.equal(pareto.pages[0].kind,'pareto')
 assert(pareto.pages[0].summary.includes('80%'))
})
process.exitCode=failures?1:0
