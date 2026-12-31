"""Run from the repository root. The ZIP test payload exists only in memory."""
import json,hashlib,io,sys,subprocess,re,tempfile,zipfile,warnings
from pathlib import Path
from xml.etree import ElementTree as ET
from openpyxl import Workbook,load_workbook
sys.path.insert(0,'tools')
from check_xlam import check,embed,MAIN,ROOT,REL,UI,ribbon,source
from build import payloads, validate_payloads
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
    for k,old,new in [('[Content_Types].xml',MAIN,'application/vnd.ms-excel.sheet.macroEnabled.main+xml'),('_rels/.rels',ui,'missing.xml'),(ui,'ButtonLabel','BogusCallback'),(ui,'id="goA01"','id="goA02"'),(ui,'image="ico_goA01"','image="missing"') if b'ico_goA01' in parts[ui] else (ui,'id="goA01"','id="goA01" image="missing"'),('xl/_rels/workbook.xml.rels','vbaProject.bin','gone.bin')]:
        assert old.encode() in parts[k],old
        check_negative(archive({**parts,k:parts[k].replace(old.encode(),new.encode())}))
    check_negative(archive({**parts,ui:b'<'}));check_negative(archive({**parts,'xl/vbaProject.bin':b''}))
    check_negative(archive({k:v for k,v in parts.items() if k!='xl/vbaProject.bin'}))
    if b'ico_groupA' in parts[ui]:
        png='customUI/images/groupA.png'
        check_negative(archive({k:v for k,v in parts.items() if k!=png}))
        check_negative(archive({**parts,png:parts['customUI/images/goA01.png']}))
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

def linked_binding_checks():
    runtime = Path('src/vba/Runtime.bas').read_text('ascii')
    linked = Path('src/vba/Linked.bas').read_text('ascii')
    build = Path('tools/build.py').read_text()
    assert 'CurrentRegion' not in runtime
    assert 'assetSheet.Range("F1").Value2' in runtime and "sheet.Range('F1').Value2=len(rows)" in build
    assert 'If Len(engineScript) = 0 Then' in runtime
    assert 'gridStatus = "returned"' in runtime and 'Err.Description' in runtime.split('Public Function ETGrid(')[1]
    bind = linked.split('Public Sub BindGrid(')[1].split('End Sub')[0]
    assert bind.index('probeResult = ETGrid(') < bind.index('zone.FormulaArray') < bind.index('zone.Calculate')
    assert 'If gridStatus <> "not called" Then Exit For' in bind
    assert 'HasArray' in bind and 'zone.Value2 =' not in bind
    print('Static ETGrid asset loading, formula binding and diagnostic guards passed')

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

def declarations():
    from vba_check import check_modules, check_declarations
    files,entries = check_modules(ROOT)
    with tempfile.TemporaryDirectory() as folder:
        sample = Path(folder)/'Runtime.bas'
        for code, reason in [
            ('Require (folder.Attributes And 1024) = 0, "Unsupported folder link"', 'ambiguous Require'),
            ('Require (item.Attributes And 1024) = 0, "Unsupported file link"', 'ambiguous Require'),
            ('If active Then require (flags And 1024) <> 0, "link"', 'ambiguous Require'),
            ('Private Function AssetTable() As Variant\nEnd Function\nPrivate rooted As Boolean','after procedure'),
            ('Dim tab As Worksheet','reserved VBA'),
            ('Public Function ReferencePreview(ByVal area As Range) As Collection\n'
             'Set ReferencePreview = response("formulas")\n'
             'If MsgBox(ReferencePreview(1)(3)) <> vbOK Then Err.Raise 18\nEnd Function',
             'ambiguous result indexing'),
            ('Public Sub Loaded()\nEnd Sub\nPublic Sub loaded()','duplicate public')
        ]:
            sample.write_text(code)
            try:
                check_declarations([sample])
            except ValueError as exc:
                assert reason in str(exc)
            else:
                raise AssertionError(code)
        sample.write_text('Private rooted As Boolean\nPublic Sub Paint()\nSheet1.Tab.Color = 0\nEnd Sub')
        assert 'paint' in check_declarations([sample])
        sample.write_text('Call Require((folder.Attributes And 1024) = 0, "Unsupported folder link")\n'
                          'Require (Len(name) = 0), "allowed"\n'
                          'If (item.Attributes And 1024) = 0 Then Visit item\n'
                          'Debug.Print "Require (x And 1024) = 0, why"')
        check_declarations([sample])
        intake = (ROOT / 'src/vba/InputData.bas').read_text('ascii')
        for obj, kind in [('folder', 'folder'), ('item', 'file')]:
            guard = f'Call Require(({obj}.Attributes And 1024) = 0, "Unsupported {kind} link")'
            assert intake.count(guard) == 1, guard
    print(f'VBA declarations passed for {files} files, {entries} public procedures and negative cases')


def ribbon_startup_checks():
    # VBA evaluates all arguments, including error text on a successful Require.
    code = source()
    def body(name):
        match = re.search(r'(?ims)^Public (Function|Sub) ' + name + r'\(.*?^End \1', code)
        assert match, name
        return match[0]
    for name in ('Home', 'Preference', 'UiLanguage', 'Audit', 'CachedLabel'):
        assert not re.search(r'(?i)\bTr\s*\(', body(name)), name + ' re-enters Ribbon translation'
    tr = body('Tr')
    assert tr.index('UiLanguage()') < tr.index('For i =') < tr.index('Next') < tr.index('Set labels =')
    assert tr.count('UiLanguage()') == 1
    print('Ribbon startup static checks passed: language lookup, label cache and nonrecursive logging')

def family_startup_checks():
    code = Path("src/vba/Working.bas").read_text("ascii")
    start = code.split("Public Sub StartWork(")[1].split("End Sub")[0]
    assert "familyID = anchor.CodeName" not in start, "Blank CodeName can match an untagged original"
    assert start.index("Require Len(familyID) > 0") < start.index("For Each item In")
    assert 'Require Len(WorkTag(member, "Run")) > 0' in start
    assert 'FamilyKey(anchor.CodeName, anchor.Name)' in start
    print("Working family guards passed for missing CodeName and malformed run tags")

def static():
    family_startup_checks()
    ribbon_startup_checks()
    declarations()
    progress_checks()
    subprocess.run([sys.executable, 'tests/excel_busy.py'], check=True)
    linked_binding_checks()
    check_string_bridge(Path("src/vba/Runtime.bas").read_text("ascii"))
    s=source()
    # HasVBProject is a Boolean safety check. Project access remains build-only.
    forbidden=re.compile(r'\b(?:VBProject|ActiveVBProject|VBComponents|VBE|Shell)\b',re.I)
    assert all(forbidden.search(t) for t in ['book.vbproject','editor.ActiveVBProject','Shell ("x")'])
    assert not forbidden.search(s+'\n'+'\n'.join(p.read_text('ascii') for p in Path('src/forms').glob('*.vba')))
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
    assert all(v['en'] and set(v)=={'en','vi','zh-Hans'} for v in labels.values())
    tree=ET.parse('src/ribbon/customUI14.xml').getroot();ribbon(tree,s)
    from ribbon_v2 import mapping,generate,layout
    xml,translations=generate()
    assert Path('src/ribbon/customUI14.xml').read_text()==xml
    assert translations==json.loads(Path('src/ribbon/v2/labels.json').read_text())
    labels.update(translations)
    tabs=tree.findall('.//{*}tab')
    assert len(tabs)==5 and not tabs[0].get('getVisible')
    assert not layout['default_optional_tabs']
    assert all(t.get('getVisible')=='WorkspaceState' for t in tabs[1:])
    assert [len(t.findall('.//{*}button')) for t in tabs[1:]]==[46,34,44,39]
    footers=json.loads(Path('src/ribbon/v2/GroupLabels.json').read_text('utf8'))
    groups=tree.findall('.//{*}group')
    assert len(groups)==len(footers)==35 and {g.get('id') for g in groups}==set(footers)
    assert all(g.get('getLabel')=='ButtonLabel' and labels[g.get('id')]==footers[g.get('id')] for g in groups)
    assert all(e.get('id') in labels for e in tree.iter() if e.get('getLabel'))
    assert len(tabs[0].findall('.//{*}menu'))==10
    assert len(tree.findall('.//{*}checkBox'))==7
    buttons=tree.findall('.//{*}button')
    tools=[b for b in buttons if re.fullmatch('[A-I][0-9]{2}',b.get('tag',''))]
    for prefix in ('quick','direct','go'):
        expected=[k for k,r in mapping.items() if prefix!='quick' or r['main_shortcut']=='True']
        selected=[b for b in tools if b.get('id').startswith(prefix)]
        assert sorted(b.get('tag') for b in selected)==sorted(expected)
        for b in selected:
            k=b.get('tag')
            assert b.get('id')==prefix+k and b.get('image')=='ico_'+prefix+k
            assert b.get('size','normal')==(mapping[k]['optional_size'] if prefix=='direct' else 'normal')
            assert all(k not in label and label.strip() for label in labels[prefix+k].values())
    assert len(tools)==353 and all(b.get('onAction')=='Click' and b.get('getEnabled')=='Enabled' for b in tools)
    cmd=Path('src/vba/Commands.bas').read_text()
    assert 'Dispatch "go" & ctl.Tag' in cmd and 'OpenTemplate' not in cmd
    template_ids={'T%02d'%i for i in range(1,21)}
    assert {p.stem for p in Path("templates").glob("*.xlsx")}==template_ids
    retired=template_ids|set("bom tolerance convert spec oee".split())
    assert not {b.get('id') for b in buttons} & retired
    assert 'toolID = Right$(action, 3)' in cmd
    assets=list(payloads())
    validate_payloads(assets)
    for i in range(len(assets)):
        try:validate_payloads(assets[:i]+assets[i+1:])
        except ValueError:pass
        else:raise AssertionError("Accepted missing asset")
    assert 'build.validate_payloads(build.payloads())' in Path('tools/runtime_check.py').read_text()
    engine,registry,examples=assets[:3]
    approved=Path('src/ribbon/v2/HelpContentDelta.json').read_bytes()
    assert hashlib.sha256(approved).hexdigest()=='f2f706d631e0393924d36444233b4f1e3a8f24a7eac9fac799f8f34b3e40e76f'
    assert hashlib.sha256(Path('src/ribbon/v2/GroupLabels.json').read_bytes()).hexdigest()=='2b496fa15f8ce11398f228dbc12f2899702ddb4ef1e51a0c6a076e63e66e8254'
    assert dict(assets)['Tips']==Path('src/ribbon/v2/RibbonTooltips.json').read_text('utf8')
    previews={k:v for k,v in assets if k.startswith('Help')}
    titles=json.loads(registry[1])
    lessons=json.loads(Path('src/ribbon/v2/HelpContentDelta.json').read_text('utf8'))
    assert len(previews)==len(lessons['tools'])==163
    old_invalid=grids=mode_count=0
    affected=set()
    for tool in lessons['tools']:
        assert titles[tool['id']]['Title']==[tool['title'][k].split('  ')[0] for k in ('en','vi','zh-Hans')]
        lesson=json.loads(previews['Help'+tool['id']])
        assert 'validationStatus' not in lesson
        for lang,idx in (('vi',1),('zh-Hans',2)):
            mode_count+=1
            assert all(titles[tool['id']]['Sections'][i][idx].strip() for i in (1,3))
            for words in [tool['title'],lesson['purpose'],lesson['quickUse'],lesson['example'].get('note',tool['title'])]:
                assert words['en'].strip() and words[lang].strip()
            for block in lesson['example']['before']+lesson['example']['after']:
                if 'title' in block:assert block['title']['en'].strip() and block['title'][lang].strip()
        for field in ('purpose','quickUse','input','output'):
            assert lesson[field]==tool[field] and all(lesson[field][lang].strip() for lang in ('en','vi','zh-Hans'))
        for side in ('before','after'):
            assert lesson['example'][side]
            for b in lesson['example'][side]:
                if b['type']=='chart':
                    assert b['description'] and all(0<=x<x+w<=216 and 0<=y<y+h<=72 for x,y,w,h,c in b['shapes'])
                elif b['type'] in ('table','heatmap'):
                    grids+=1
                    assert len(b['grid'])==len(b['rows'])
                    cols=max(len(row) for row in b['rows'])
                    for lang in ('vi','zh-Hans'):
                        assert tool['title'][lang] and lesson['purpose'][lang] and lesson['quickUse'][lang]
                        for size,cells in b['grid']:
                            for j,_,_,span in cells:
                                if lang=='vi' and j>=b['grid'][0][0]:
                                    old_invalid+=1
                                    affected.add(tool['id'])
                                x=216*j/cols
                                width=(216-x if j==size-1 else 216/cols)-1
                                assert span>0 and 0<width and x+width<=216,(tool['id'],lang,j,width)
                    for row,(size,cells) in zip(b['rows'],b['grid']):
                        assert size==len(row) and all(str(row[j])==text for j,text,_,_ in cells)
                else:assert b['type']=='fishbone' and b['branches']
    assert mode_count==326
    assert (grids,old_invalid,len(affected))==(319,24,14)
    form=Path('src/forms/ToolFinder.vba').read_text()
    assert 'If row(1) > cols Then cols = row(1)' in form and 'cols = block("grid")(1)(1)' not in form
    assert 'For secondaryIndex = 0 To 1' in Path('src/vba/Acceptance.bas').read_text()
    print("319 grids per language pair, 24 prior invalid widths reproduced, zero after correction")
    print("163 bilingual Help previews and 19 localized footers verified")
    catalog=json.loads(registry[1])
    tables=json.loads(examples[1])
    core={k for k,v in catalog.items() if v['Route']=='feature'}
    assert len(core)==70 and core<=tables.keys()
    assert set(tables)=={k for k,v in catalog.items() if v['Example']=='table'}
    assert sum(bool(v['Example']) for v in catalog.values())>=122
    assert all(len(v['Sections'])==5 and all(len(a)==3 and all(a) for a in v['Sections']) for v in catalog.values())
    assert len(catalog)==163 and registry[0]=='Catalog'
    assert all(len(set(v['Title']))>=1 and len(v['Help'])==3 and all(v['Help']) and v['Route'] not in retired for v in catalog.values())
    assert {k:v['Route'] for k,v in catalog.items()}=={k:v['route'] for k,v in mapping.items()}
    assert all(k in v['Search'] and all(v['Guide']) and len(v['Guide'])==3 for k,v in catalog.items())
    for i,locale in enumerate(('en','vi','zh-Hans')):
        manual=Path('docs/validation/Help-'+locale+'.md').read_text('utf8')
        for v in catalog.values():
            assert v['Help'][i] in manual
            assert '**'+v['Guide'][0]+'**' in v['Help'][i] and v['Guide'][i] in v['Help'][i]
    spec=json.loads(Path('src/forms/ToolFinder.json').read_text())
    ui=Path('src/forms/ToolFinder.vba').read_text()
    assert 'Me.Caption = "EngTools  /  Help Center"' in ui
    assert 'primary.Font.Bold = selected' in ui and 'PairLines y, content("quickUse")' in ui and 'Details.ScrollBars = 2' in ui and 'HelpTopic' not in ui
    for i,(_,name,x,y,w,h) in enumerate(spec['controls']):
        assert 0<=x<x+w<=spec['Width']-12 and 0<=y<y+h<=spec['Height']-30
        for _,other,a,b,c,d in spec['controls'][:i]:
            assert x+w<=a or a+c<=x or y+h<=b or b+d<=y,(name,other)
        if name.startswith(('English','LocalName')) and name[-1].isdigit():
            assert 'Sub '+name+'_Click()' in ui
    print("163 trilingual guides, bilingual headings, clickable rows and control bounds checked")
    print("353 Ribbon tool controls, 5 tabs, 163 catalog items, 25 retired commands excluded")
    for key in re.findall(r'\b(?:Tr|CachedLabel|T|rowLabels|note|sheet)\("([^"]+)"',s+engine[1]):
        assert key in labels or key.endswith('.') and any(k.startswith(key) for k in labels),key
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
        subprocess.run(['node','tests/waves.cjs'],check=True)
        subprocess.run([sys.executable,'tests/routes.py'],check=True)
        subprocess.run([sys.executable,'tests/qa_delta.py'],check=True)
        subprocess.run([sys.executable,'tests/boundaries.py'],check=True)
        subprocess.run([sys.executable,'tests/runner.py'],check=True)
        subprocess.run([sys.executable,'tests/windows90.py'],check=True)
        subprocess.run([sys.executable,'tests/benchmarks.py'],check=True)
        subprocess.run(['node','tests/dashboard.cjs'],check=True)
        subprocess.run(['node','tests/linked.cjs'],check=True)
        subprocess.run(['node','tests/audit.cjs','',ordered],check=True)
        bad=Path(d)/'macro.zip';bad.write_bytes(archive({**parts,'xl/macrosheets/sheet1.xml':'<untrusted/>'}).getvalue())
        subprocess.run(['node','tests/engine.js',f,bad],check=True)
