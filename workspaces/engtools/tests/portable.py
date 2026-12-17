"""Run from the repository root. The ZIP test payload exists only in memory."""
import json,hashlib,io,sys,subprocess,re,tempfile,zipfile,warnings
from pathlib import Path
from xml.etree import ElementTree as ET
from openpyxl import Workbook,load_workbook
sys.path.insert(0,'tools')
from check_xlam import check,embed,MAIN,ROOT,REL,UI,ribbon,source
from build import payloads
def check_negative(stream):
    try:check(stream)
    except (ValueError,KeyError,zipfile.BadZipFile):return
    raise AssertionError('accepted invalid package')
def archive(parts,duplicate=False):
    target=io.BytesIO()
    with zipfile.ZipFile(target,'w') as z:
        for p,b in parts.items():z.writestr(p,b)
        if duplicate:
            with warnings.catch_warnings():
                warnings.simplefilter('ignore');z.writestr('xl/workbook.xml','<dup/>')
    return target
def package_tests(real=None):
    if real:
        check(real)
        with zipfile.ZipFile(real) as z:parts={name:z.read(name) for name in z.namelist()}
    else:
        parts={'_rels/.rels':f'<Relationships xmlns="{REL}"><Relationship Id="book" Target="xl/workbook.xml" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument"/></Relationships>'.encode(),
        '[Content_Types].xml':f'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Override PartName="/xl/workbook.xml" ContentType="{MAIN}"/></Types>'.encode(),
        'xl/workbook.xml':b'<workbook/>','xl/_rels/workbook.xml.rels':f'<Relationships xmlns="{REL}"><Relationship Id="vba" Target="vbaProject.bin" Type="http://schemas.microsoft.com/office/2006/relationships/vbaProject"/></Relationships>'.encode(),'xl/vbaProject.bin':b'STRUCTURAL TEST ONLY'}
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)/'fixture.zip';embed(archive(parts),dest)
            with zipfile.ZipFile(dest) as z:parts={k:z.read(k) for k in z.namelist()}
    check(archive(parts));check_negative(archive(parts,True))
    ui='customUI/customUI14.xml'
    for k,old,new in [('[Content_Types].xml',MAIN,'application/vnd.ms-excel.sheet.macroEnabled.main+xml'),('_rels/.rels',ui,'missing.xml'),(ui,'ButtonLabel','BogusCallback'),(ui,'id="save"','id="newrun"'),(ui,'image="ico_save"','image="missing"') if b'ico_save' in parts[ui] else (ui,'id="save"','id="save" image="missing"'),('xl/_rels/workbook.xml.rels','vbaProject.bin','gone.bin')]:
        assert old.encode() in parts[k],old
        check_negative(archive({**parts,k:parts[k].replace(old.encode(),new.encode())}))
    check_negative(archive({**parts,ui:b'<'}));check_negative(archive({**parts,'xl/vbaProject.bin':b''}))
    check_negative(archive({k:v for k,v in parts.items() if k!='xl/vbaProject.bin'}))
    if b'ico_menuRun' in parts[ui]:
        png='customUI/images/menuRun.png'
        check_negative(archive({k:v for k,v in parts.items() if k!=png}))
        check_negative(archive({**parts,png:parts['customUI/images/newrun.png']}))
        check_negative(archive({**parts,png:b'broken image'}))
        check_negative(archive({**parts,'[Content_Types].xml':parts['[Content_Types].xml'].replace(b'image/png',b'image/svg')}))
        print('Four icon rejection checks passed')
    print('OPC positive and 10 negative inspections passed', 'Excel candidate' if real else 'synthetic only')
def check_string_bridge(module):
    # Regression for the 64-bit VBA compile failure on String$(size, vbNullChar).
    query=module.split('Public Function Query(',1)[1].split('End Function',1)[0]
    assert 'ByRef size As LongPtr' in module and 'size As LongPtr' in query
    assert 'charCount As Long' in query
    checks=['JsStringToPointer(js, ptr, size)','If size = 0 Then GoTo finished',
            'size > 0 And size <= &H3FFFFFFF And ptr <> 0','charCount = CLng(size)',
            'String$(charCount, vbNullChar)','CopyBytes StrPtr(reply), ptr, CLngPtr(LenB(reply))']
    positions=[query.index(k) for k in checks]
    assert positions==sorted(positions)
    for count in (1, 32768, 0x3fffffff):
        assert count*2<=0x7fffffff
    print('VBA string bridge static regression check passed')

def progress_checks():
    from progress import follow
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/'dot.steps'
        events=[]
        try:
            with follow(path,events.append,interval=10):
                path.write_bytes(b'begin-inspection\ncapture-range\nC:/private/name\nchart-5\n')
                raise RuntimeError('test interruption')
        except RuntimeError as err:
            assert str(err)=='test interruption'
        assert events==['Excel VBA / begin-inspection','Excel VBA / capture-range','Excel VBA / chart-5']
    print('Stage reporting, sanitization and interruption checks passed')

def static():
    progress_checks()
    check_string_bridge(Path("src/vba/Runtime.bas").read_text("ascii"))
    s=source();assert 'VBProject' not in s and 'Shell(' not in s
    for p in [*Path('src/vba').glob('*.bas'),*Path('src/forms').glob('*.vba')]:
        module=p.read_text('ascii');assert module.startswith('Option Explicit')
        assert max(map(len,module.splitlines()))<1023
        for kind in ['Sub','Function']:
            assert len(re.findall(r'^(?:Private|Public) '+kind+r' ',module,re.M))==module.count('End '+kind),p
    for p in Path('src/forms').glob('*.json'):
        spec=json.loads(p.read_text());assert p.with_suffix('.vba').exists()
        names=[x[1] for x in spec['controls']];assert len(set(names))==len(names)
    for p,h in [('JsonConverter.bas','876b86501bb113dc35d18d0b6441fbded2bf9fc8'),('LICENSE','9f4e8752496a84729862547d31c3587d4bd59d0c')]:
        b=(ROOT/'vendor/VBA-JSON'/p).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h
    labels=json.load(open('src/i18n/strings.json',encoding='utf8'))
    controls=json.loads(Path("src/forms/SettingsForm.json").read_text())["controls"]
    inputs=[item[1][4:] for item in controls if item[1].startswith('inp_')]
    form=Path("src/forms/SettingsForm.vba").read_text()
    assert len(inputs)==15 and 'Split("'+ ' '.join(inputs)+'", " ")' in form
    assert all('opt_'+i in labels for i in inputs)
    assert all(x+w<=506 and y+h<=330 for _,_,x,y,w,h in controls)
    picker=json.loads(Path("src/forms/PickerForm.json").read_text())["controls"]
    controls={item[1] for item in picker}
    assert all(prefix+str(i) in controls for i in range(7) for prefix in ('Pick','Box','L'))
    assert all(x+w<=396 and y+h<=305 for _,_,x,y,w,h in picker)
    keys=json.loads(subprocess.check_output(['node','-e',"""const fs=require('fs'),vm=require('vm'),ctx=vm.createContext({});vm.runInContext(fs.readFileSync('src/engine/app.js','utf8'),ctx);console.log(JSON.stringify([...Object.keys(ctx.defaults),...Object.values(ctx.schema).flatMap(Object.keys)]))"""]))
    assert all("opt_"+key in labels for key in keys)
    print("Picker fields, captions and form bounds checked")
    assert all(v['en'] and v['vi']==v['zh-Hans']=='' for v in labels.values())
    tree=ET.parse('src/ribbon/customUI14.xml').getroot();ribbon(tree,s)
    for elem in tree.iter():
        if elem.get('id'):assert elem.get('id') in labels
    menus=tree.findall('.//{*}menu')
    buttons=tree.findall('.//{*}button')
    assert len(menus)==7 and len(buttons)==53
    assert {node.get('image') for node in menus+buttons}=={'ico_'+p.stem for p in Path('src/ribbon/icons').glob('*.png')}
    assert all(m.get('size')=='large' for m in menus)
    ids={b.get("id") for b in buttons}
    template_ids={'T%02d'%i for i in range(1,21)}
    direct={'samples','newrun','save','preset','help','rangePdf','rangeCsv','pdf','csv'}
    cmd=Path("src/vba/Commands.bas").read_text()
    assert all('"'+k+'"' in cmd for k in direct) and 'Like "T##"' in cmd
    assert {p.stem for p in Path("templates").glob("*.xlsx")}==template_ids
    modes=json.loads(subprocess.check_output(['node','-e',"""const fs=require('fs'),vm=require('vm'),ctx=vm.createContext({});vm.runInContext(fs.readFileSync('src/engine/app.js','utf8'),ctx);console.log(JSON.stringify(Object.keys(ctx.schema)))"""]))
    assert ids==template_ids|direct|(set(modes)-{'inspect'}) and len(ids)==53
    print('53 command IDs resolved to VBA routes, templates or engine configuration')
    print('All seven menus and 53 commands mapped to icons')
    engine,*assets=list(payloads());assert len(assets)==20
    for key in re.findall(r'\b(?:Tr|T|rowLabels|note|sheet)\("([^"]+)"',s+engine[1]):
        assert key in labels,key
    assert not re.search(r'\b(?:MsgBox|InputBox)\s*\(?\s*"',s)
    for p in Path('templates').glob('*.xlsx'):
        w=load_workbook(p);assert not w._external_links and 'Instructions' in w and 'Common Data' in w and len(w.sheetnames)>2
        for ws in w:
            assert ws.protection.sheet and ws.page_setup.fitToWidth==1
            if ws.title=='Dashboard':assert ws._charts
            for row in ws:
                for cell in row:
                    if cell.data_type=='f':assert cell.protection.locked and '[' not in cell.value
    for path in Path('src/vba').glob('*.bas'):
        assert not re.search(r'(?<![.\w])(?:Cells|Range|Rows|Columns)\(',path.read_text('ascii')),path
    print('VBA inventory, dependency hashes, form, callback, label and 20 XLSX structure checks passed')
def fixtures():
    root=Path('tests/fixtures');m=json.loads((root/'MANIFEST.json').read_text())
    for name,h in m['files'].items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==h,name
    print(len(m['files']),'fixture hashes passed')
if __name__=='__main__':
    if '--regenerate' in sys.argv:
        def snapshot():return {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for folder in ['tests/reference','tests/fixtures','templates'] for p in Path(folder).glob('*') if p.is_file()}
        old=snapshot()
        for p in ['tests/generators/data.py','tests/generators/constants.py','tools/templates.py']:subprocess.run([sys.executable,p],check=True)
        new=snapshot();assert old==new,[n for n in old if old[n]!=new.get(n)]
        print('Regeneration matched byte for byte')
    static();fixtures();package_tests()
    if '--xlam' in sys.argv:package_tests(sys.argv[sys.argv.index('--xlam')+1])
    with tempfile.TemporaryDirectory() as d:
        f=Path(d)/'unicode.xlsx';w=Workbook();w.active.append(['ID','Tên']);w.active.append(['00123','中文']);w.save(f)
        with zipfile.ZipFile(f) as z:parts={p:z.read(p) for p in z.namelist()}
        ordered=Path(d)/'order.xlsx'
        w=Workbook();w.active.append(['ID']);w.active.append(['wrong']);s=w.create_sheet('First');s.append(['ID']);s.append(['first visible'])
        buf=io.BytesIO();w.save(buf)
        with zipfile.ZipFile(buf) as src,zipfile.ZipFile(ordered,'w',8) as target:
         for n in src.namelist():
          b=src.read(n)
          if n=='xl/workbook.xml':b=re.sub(rb'(<sheet [^>]+/>)(<sheet [^>]+/>)',rb'\2\1',b)
          target.writestr(n,b)
        subprocess.run(['node','tests/capability.cjs'],check=True)
        subprocess.run(['node','tests/audit.cjs','',ordered],check=True)
        bad=Path(d)/'macro.zip';bad.write_bytes(archive({**parts,'xl/macrosheets/sheet1.xml':'<untrusted/>'}).getvalue())
        subprocess.run(['node','tests/engine.js',f,bad],check=True)
