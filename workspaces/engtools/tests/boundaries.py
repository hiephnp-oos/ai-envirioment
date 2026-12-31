"""Check boundary fixtures against the shipped JS code, outside Excel."""
import sys,subprocess,json
sys.path.insert(0,'tools')
from excel_contracts import blocks,validate
from catalog import catalog
from excel_cases import fixture,ORACLES
cases=[(k,*case) for k in catalog() for case in blocks(k)]
count=len(cases)
for k in ORACLES:
    f=fixture(k)
    q=dict(op='feature',id=k,a=dict(rows=f['rows']),params=f.get('params',''))
    if k=='D02':q['a']['rows'][4][0]={'error':'#N/A'}  # Excel fixture injects =NA() here
    if f.get('other'):q['b']=dict(rows=f['other'])
    cases.append((k,q,0,f['cells']))
script=r"""
const fs=require('fs'),vm=require('vm'),ctx=vm.createContext({})
vm.runInContext(fs.readdirSync('src/engine').sort().map(p=>fs.readFileSync('src/engine/'+p,'utf8')).join('\n'),ctx)
console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(([k,q,s])=>{
 const raw=ctx.bridge(JSON.stringify(q))
 return raw[0]==='!'?raw:ctx.bridge(JSON.stringify({op:'block',sheet:s,start:0}))
})))
"""
data=json.loads(subprocess.check_output(['node','-e',script],input=json.dumps(cases).encode()))
bad=[]
for (k,q,s,e),raw in zip(cases,data,strict=True):
    try:validate(raw,e)
    except Exception as exc:bad.append((k,str(exc),raw[:140]))
for err in bad:print(err)
assert not bad
print(count,'boundary probes and',len(data)-count,'runner fixtures passed against the portable bridge')
