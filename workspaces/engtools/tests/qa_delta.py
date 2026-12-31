"""Replay supplied independent probes using shipped JS and strict typed cells."""
import json,sys
from pathlib import Path
sys.path.insert(0,'tools')
from excel_contracts import validate
from excel_cases import equal
import subprocess
source=Path('.')
probes=json.loads(Path('tests/qa/ReferenceProbes.json').read_text())
js=r'''const fs=require('fs'),vm=require('vm');const root=process.argv[1];const ctx=vm.createContext({});vm.runInContext(fs.readdirSync(root).sort().map(p=>fs.readFileSync(root+'/'+p,'utf8')).join('\n'),ctx);let inputs=JSON.parse(fs.readFileSync(0,'utf8'));const out=inputs.map(p=>{const reply=ctx.bridge(JSON.stringify(p.request));if(reply.startsWith('!'))return {error:reply};return {panels:JSON.parse(JSON.stringify(ctx.reports.map(x=>({name:x.name,rows:x.rows}))))}});process.stdout.write(JSON.stringify(out));'''
actual=json.loads(subprocess.check_output(['node','-e',js,str(source/'src/engine')],input=json.dumps(probes).encode()))
assert len(probes)==len(actual)==33
for p,a in zip(probes,actual):
    if p['error']:
        assert p['error'].lower() in a.get('error','').lower(),(p['name'],a)
    else:
        assert 'error' not in a and p['checks'],(p['name'],a.get('error'))
        for panel,i,j,w in p['checks']:
            v=a['panels'][panel]['rows'][i][j]
            assert equal(v,w) and (w!='' or v==''),(p['name'],i,j,v,w)
print('Independent QA probes passed 33/33')
