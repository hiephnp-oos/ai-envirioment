"""No Excel calls. Native Office evidence is a separate gate."""
from pathlib import Path
import base64,hashlib,io,json,subprocess,sys,zipfile,warnings
from xml.etree import ElementTree as ET
sys.path.insert(0,'tools')
from build import payloads,validate_payloads
from catalog import catalog
from excel_runner import inventory
from excel_cases import review_required
from ribbon_v2 import generate
from rc_verify import normalized

proof=Path('docs/rc')
hashes={name:sha for sha,name in (r.split('  ',1) for r in (proof/'SHA256SUMS.txt').read_text().splitlines())}
for name,h in hashes.items():
    if name.startswith('src/'):assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==h,name
reference=proof/'customUI14-tooltip-reference.xml'
assert hashlib.sha256(reference.read_bytes()).hexdigest()==hashes[reference.name]
def signature(root):
    return [(e.tag,e.attrib,len(e)) for e in root.iter()]
xml=Path('src/ribbon/customUI14.xml').read_text()
assert generate()[0]==xml
assert signature(ET.fromstring(xml))==signature(ET.parse(reference).getroot())
assets=dict(payloads())
validate_payloads(assets.items())
tips=json.loads(assets['Tips'])
controls={e.get('id'):e for e in ET.fromstring(xml).iter() if e.tag.split('}')[-1] in ('button','menu','checkBox')}
assert len(controls)==343 and set(controls)==set(tips['controlToKey'])
registry=catalog()
for name,el in controls.items():
    key=tips['controlToKey'][name]
    assert key==(el.get('tag') if el.get('tag') in registry else name)
    record=tips['toolsAndControls'][key]
    assert el.get('getScreentip')=='HelpScreenTip' and el.get('getSupertip')=='HelpSuperTip'
    assert record['screenTip'] and all(record['superTip'][lang].strip() for lang in ('vi','zh-Hans'))
    if key in registry:assert record['screenTip']==registry[key]['Title'][0]
assert len(inventory())==438 and len(registry)==146
assert sum(bool(x['Example']) for x in registry.values())==122
for tool in json.loads(Path('src/ribbon/v2/HelpContentDelta.json').read_text())['tools']:
    row=registry[tool['id']]
    body=json.loads(assets['Help'+tool['id']])
    for i,field in enumerate(('purpose','input','quickUse','output')):
        assert body[field]==tool[field] and row['Sections'][i]==[body[field][l] for l in ('en','vi','zh-Hans')]
    for side in ('before','after'):
        for source,built in zip(tool['example'][side],body['example'][side],strict=True):
            assert all(built[k]==v for k,v in source.items())
assert normalized('Foo = "ABC"')==normalized('foo = "ABC"')!=normalized('foo = "abc"')
print('V3 authored bytes, 146 IDs, 122 loaders, 24 manual routes, 343 tooltips and full reference tree OK')
print('Windows cases requiring additional observations:',sorted(k for k in inventory() if review_required(k)))
def archive(dup=False):
    b=io.BytesIO()
    with warnings.catch_warnings(),zipfile.ZipFile(b,'w',8) as z:
        warnings.simplefilter('ignore',UserWarning)
        z.writestr('[Content_Types].xml','spreadsheetml macroEnabled')
        z.writestr('xl/workbook.xml','<workbook><sheet r:id="r1"/></workbook>')
        z.writestr('xl/_rels/workbook.xml.rels','<Relationship Id="r1" Type="/worksheet" Target="worksheets/sheet1.xml"/>')
        z.writestr('xl/vbaProject.bin',b'inert marker')
        z.writestr('xl/externalLinks/externalLink1.xml','<externalLink/>')
        for _ in range(2 if dup else 1):z.writestr('xl/worksheets/sheet1.xml','<sheetData><c r="A1"><v>7</v></c></sheetData>')
    return b.getvalue()
cases=[dict(op='file',data=base64.b64encode(b).decode()) for b in [archive(),archive(True),archive()[:-8]]]
script=r"""
const vm=require('vm'),fs=require('fs'),assert=require('assert'),ctx=vm.createContext({});
vm.runInContext(fs.readdirSync('src/engine').sort().map(n=>fs.readFileSync('src/engine/'+n,'utf8')).join('\n'),ctx);
let [ok,duplicate,truncated]=JSON.parse(fs.readFileSync(0,'utf8')).map(q=>ctx.bridge(JSON.stringify(q)));
assert.deepStrictEqual(JSON.parse(ok).rows,[[7]]);
assert.match(duplicate,/^!unsafe OPC/);assert.match(truncated,/^!ZIP/);
assert.throws(()=>ctx.parseCSV(','.repeat(16385)),/dimensions/);
assert.throws(()=>ctx.parseCSV('"truncated'),/Unclosed/);
let files=Array.from({length:257},(_,i)=>({name:'f'+i,rows:[['A'],[i]]}));
let run=files=>ctx.bridge(JSON.stringify({op:'run',mode:'combine',files,options:{}}));
assert.match(run(files),/^!Batch file limit/);assert(!run(files.slice(1)).startsWith('!'));
let wide=Array.from({length:100},(_,i)=>({name:'w'+i,rows:[[String(i)],...Array.from({length:200},()=>[2])]}));
assert.match(run(wide),/^!Combined output/);
let q={op:'references',mode:'trace',top:1,left:1,right:3,bottom:5,formulas:[[2,1,'=B2'],[2,2,'=A2'],[3,1,'=INDIRECT("A2")'],[4,1,"='[absent.xlsx]A'!A1"]]};
let unknown=JSON.parse(ctx.bridge(JSON.stringify(q))).unresolved;
assert.equal(unknown.filter(v=>v[2].includes('Cycle')).length,2);
assert.equal(unknown.filter(v=>v[2].includes('Unknown')).length,2);
assert.match(ctx.bridge(JSON.stringify({...q,mode:'absolute',formulas:[[2,1,'=Table1[Value]']]})),/^!Unsupported/);
"""
subprocess.run(['node','-e',script],input=json.dumps(cases),text=True,check=True)
print('Parser limits, malformed CSV, inert OPC macro/link parts, duplicate and truncated archive, batch widths, cycles and unknown references OK')
