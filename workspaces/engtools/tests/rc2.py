"""Portable verification of the selection, supplied content and safety contracts."""
from pathlib import Path as P
from collections import Counter
import sys,json,hashlib,csv,zipfile,tempfile,re,copy
sys.path.insert(0,'tools')
import excel_runner as runner,delta,rc_windows as rc
from excel_cases import audit_lane,fixture
from catalog import catalog
from vba_check import check_modules
from scipy.stats import ttest_ind,ttest_rel
from types import SimpleNamespace
from unittest.mock import patch
def reject(fn):
    try:fn()
    except (ValueError,AssertionError):return
    raise AssertionError('Negative test accepted')
root=P('docs/rc2/design')
read=lambda p:json.loads(p.read_text('utf8'))
rows=runner.inventory()
hist,pending=delta.reviewed(rows)
assert len(pending)==15 and 'I13-repeat' in pending and hist['full']['I13-repeat']=='PASS'
prior=delta.manifest(delta.BASE/'prior.sha256')
assert delta.revision(prior)==delta.SEED['baseline']['source']
assert all(hashlib.sha256(P(p).read_bytes()).hexdigest()==sha for p,sha in prior.items() if p.startswith(('src/ribbon/','runtime/','vendor/','src/engine/','tests/reference/','tests/fixtures/')) or p in ['tests/seeds.csv','tests/oracles.json','src/features.csv','src/examples.json'])
print('Verified 438 definitions, independent oracles, reviewed source, pinned runtime, engine, Ribbon and QA/Full history union')
def choose(files,mode='delta',history=hist):return delta.plan_for(rows,mode,files,history,pending)
smoke=choose([],mode='smoke')
assert set(x[0] for x in smoke['ids'])==set('ABCDEFGHI') and not smoke['benchmarks']
assert len(smoke['ids'])==len(set(smoke['ids'])) and all(k+'-functional' in smoke['ids'] for k in delta.SEED['minimum_smoke_tools'])
small=choose(['src/vba/SheetAudit.bas'])
assert set(smoke['ids'])|pending<=set(small['ids']) and len(set(small['ids']))==len(small['ids'])<438
assert set(small['ids'])>=set(runner.targets('group',rows,'C'))
assert small==choose(['src/vba/SheetAudit.bas']*2)
for change in (None,['unknown.foo'],['src/vba/Commands.bas'],['src/vba/Working.bas'],['src/vba/Runtime.bas'],['src/vba/Reports.bas'],['tests/oracles.json']):
    expanded=choose(change)
    assert expanded['ids']==list(rows) and len(expanded['benchmarks'])==4
assert choose([],history={})['ids']==list(rows)
with patch.object(delta,'manifest',side_effect=FileNotFoundError):
    assert delta.selection(rows,'delta','new')['ids']==list(rows)
assert all(x['status']=='NOT RUN' for x in rows.values())
build=dict(source='a'*64,xlam_sha256='b'*64)
state=dict(rows=rows,benchmarks={},mode='delta',environment={'sessions':[]},plan=list(small['ids']),build=build)
state['seal']=delta.seal(state)
assert runner.compatible(state,rows,build,True)
assert not runner.compatible(state,rows,dict(build,xlam_sha256='c'*64),True)
assert not runner.compatible(state,rows,dict(build,source='d'*64),True)
assert not runner.compatible(dict(state,plan=state['plan'][:-1]),rows,build,True)
print('Smoke',len(smoke['ids']),'cases. Deterministic union, history, fallbacks, shared dependencies, resume identity, no inherited PASS OK')
for first,width in ((1,2),(1,3),(4,3)):
    row=[None]*(width+2)+['Address','Review','Evidence']
    assert audit_lane(row,first,width)==first+width+2
    reject(lambda:audit_lane(row+row,first,width))
    reject(lambda:audit_lane(row[1:],first,width))
class Sheet:
    def __init__(self,test,name):self.t=test;self.method=name
    def Range(self,address):
        ci=self.t.confidence_interval()
        return SimpleNamespace(Value2=self.method+' independent approximately normal' if address=='E5' else
                               [[4 if self.method.startswith('Paired') else -4,*map(float,(self.t.statistic,self.t.df,self.t.pvalue,*ci))]])
a,b=zip(*fixture('G01')['rows'][1:])
rc.wizard(Sheet(ttest_rel(b,a),'Paired B - A'),Sheet(ttest_ind(a,b,equal_var=False),'Welch'))
print('Audit lane 2/3/offset columns, duplicate and displacement rejection. SciPy paired and Welch t, df, p, 95% CI OK')
ui=P('src/forms/ToolFinder.vba').read_text('ascii')
view=ui.split('Private Sub SetViewport')[1].split('End Sub')[0]
assert not any(x in view for x in ['RenderHelp','RefreshContent','Controls.Clear','Dispatch','currentIndex ='])
assert 'ResultsBar.Value = pos' in view and 'ResultsBar.Enabled = limit > 0' in view
assert ui.count('SpecialEffect = 3')>=2 and 'words("en"), False, key' in ui
assert 'ShowResult ResultsBar.Value + 1' not in ui.split('Private Sub ResultsBar_Change')[1].split('End Sub')[0]
assert all(f'Case {n}:' in ui for n in (33,34,35,36,38,40))
layout=read(root/'NativeLayout.json')
assert len(list(csv.DictReader((root/'NativeUIAcceptance.csv').open(encoding='utf-8-sig'))))==13
ids=[row[1] for row in read(P('src/forms/ToolFinder.json'))['controls']]
assert len(ids)==len(set(ids)) and set(layout['control_contract']['new_root_labels'])<=set(ids)
for sample in layout['samples']:
    width,height=sample['client_width_pt'],sample['client_height_pt']
    assert min(10,(height-136)//32)==sample['visible_rows']
    assert (width-20<850)==sample['compact']
    visible=[v['rect_pt'] for v in sample['controls'] if v['visible']]
    for i,(x,y,w,h) in enumerate(visible):
        assert x>=0 and y>=0 and x+w<=width and y+h<=height
        for a,b,c,d in visible[:i]:assert x+w<=a or a+c<=x or y+h<=b or b+d<=y
reg=catalog()
assert P('src/OutputUX.json').read_bytes()==(root/'RC2/OutputUX.json').read_bytes()
assert Counter(t['OutputKind'] for t in reg.values())==dict(direct=16,data=27,audit=18,analysis=79,file=6)
for v in read(P('src/OutputUX.json'))['tools']:
    assert reg[v['id']]['OutputKind']==v['primary_output_type'] and reg[v['id']]['Route']==v['route']
labels=read(P('src/i18n/strings.json'))
for k,v in {**layout['localized_labels'],**read(root/'RC2/OutputStrings.json')}.items():
    assert labels[k]==v and len({tuple(sorted(re.findall(r'{[^}]+}',s))) for s in v.values()})==1
assert {k for k,t in reg.items() if not t['Example']}==set(delta.SEED['manual_input_tools'])
print('Native design samples, control pool, viewport separation, keyboard, authored labels, placeholder parity, 146 patterns and 24 manual routes OK')
code='\n'.join(t.read_text('ascii') for d in ('src/forms','src/vba') for t in P(d).iterdir() if t.suffix in ('.vba','.bas'))
assert not re.search('SetWindowsHookEx|VirtualAlloc|VirtualProtect|WriteProcessMemory|CallWindowProc|MouseScroll|WH_MOUSE_LL',code,re.I)
assert 'MoveFileExW(StrPtr(stage), StrPtr(destination), 8)' in code
assert 'msoAutomationSecurityForceDisable' in code and 'If restore Then Application.AutomationSecurity = prior' in code
assert 'vbDefaultButton2 Or vbExclamation' in code and 'Require ws Is lastOutput' in code
with tempfile.TemporaryDirectory() as directory:
    p=P(directory)/'synthetic.xlsx'
    for xml in ('<f>1</f>','<definedName/>','<Relationship TargetMode="External"/>'):
        with zipfile.ZipFile(p,'w') as z:z.writestr('xl/workbook.xml',xml)
        reject(lambda:rc.standalone_parts(p))
    with zipfile.ZipFile(p,'w') as z:z.writestr('xl/vbaProject.bin','inert')
    reject(lambda:rc.standalone_parts(p))
    runner.report(P(directory),state)
    assert len(list(csv.DictReader((P(directory)/'I17-manual.csv').open(encoding='utf-8-sig'))))==48
    assert len(list(csv.DictReader((P(directory)/'NativeUI.csv').open(encoding='utf-8-sig'))))==13
    assert read(P(directory)/'Summary.json')['counts']['NOT RUN']==438
print('Static no-hook/no-RWX scan, export guard checks, negative standalone fixtures, 13 UI rows and 48 manual records OK')
print('VBA declaration inventory',check_modules(P.cwd()),'Windows execution NOT RUN. Physical wheel BLOCKED.')
with tempfile.TemporaryDirectory() as folder:
    state=copy.deepcopy(state)
    state.update(run_id='synthetic',plan=list(rows),mode='delta')
    state['seal']=delta.seal(state)
    case=state['rows']['B10-functional']
    case.update(status='BLOCKED',actual=dict(assisted_ready=True,mapped=case['route'],replies=['OK']))
    runner.report(P(folder),state)
    path=P(folder)/'CaseReview.csv'
    items=list(csv.DictReader(path.open(encoding='utf-8-sig')))
    item=next(x for x in items if x['Case']=='B10-functional')
    item.update(decision='PASS',observed='synthetic unit test only',reviewer='unit',evidence='test.png')
    def review():
        with path.open('w',newline='',encoding='utf-8-sig') as stream:
            writer=csv.DictWriter(stream,fieldnames=items[0].keys());writer.writeheader();writer.writerows(items)
        return delta.observations(state,path)
    reject(review)
    (P(folder)/'test.png').write_bytes(b'inert test')
    assert review()['raw']['B10-functional']=='BLOCKED' and len(review()['decisions'])==1
    item['run']='stale';reject(review)
    item['run']='synthetic';item['actual']=case['status']='FAIL';reject(review)
    print('Independent review ledger retains raw statuses and rejects missing evidence, stale run and failed case override')

# Contract tests for the rendered Help probe. No native font observations on this host.
import build
from unittest.mock import Mock
assets=dict(build.payloads())
registry=json.loads(assets['Catalog'])
guide=json.loads(assets['HelpA13'])
assert [k for k,v in registry.items() if 'a13' in v['Search'].lower()]==['A13']
assert len({guide['quickUse'][lang] for lang in ('en','vi','zh-Hans')})==3
assert guide['example']['mode']=='input-result'
assert any(cell[1]=='0.75' for _,row in guide['example']['after'][0]['grid'] for cell in row)
assert len([k for k in registry if k.startswith('E')])==23
assert list(registry)[3]=='A04' and list(registry)[-1]=='I20'
assert 'I20' not in registry['I20']['Title'][0]
source=P('src/vba/Acceptance.bas').read_text('ascii')
probe=source.split('Public Sub SmokeExpect(')[1].split('Public Function CheckedMetric')[0]
assert 'CBool(box.Font.Bold)' in probe and 'If box Is Nothing Then' in probe
assert 'SmokeExpect issues, checkName, captionText, box.Caption' in probe
assert 'SmokeExpect issues, checkName, strong, weight' in probe
assert 'SmokeFinder 0, failures' in probe and 'SmokeFinder 1, failures' in probe
assert 'SavePreference' not in probe and 'finder.CheckViewport issues' in probe
assert 'If Not testLayout Then' in ui and 'testLayout = True' in ui
assert 'finder.PreviewContains("0.75")' in probe and 'If Len(failures) Then' in probe
for name,expected in [('QuickEN','quick("en"), False'),('QuickENLocal','quick(locale), False'),
                      ('TitleEN','registry("A13")("Title")(1), True'),('BeforePanel','labels("PreviewInput"), True')]:
    pane='DemoPane' if name=='BeforePanel' else 'Details'
    assert f'SmokeLabel issues, snapshot, finder.{pane}, "{name}", {expected}' in probe
# A multiline failure must reach the log intact and stop the build before AnalysisSmoke.
failure='FAIL\nHelp VN\nQuickEN.Font.Bold expected=[False] actual=[True]\nHelp ZH\nTitleEN expected=[present] actual=[missing]'
stub=SimpleNamespace(Hwnd=1,Version='mock',Build='test',Run=Mock(side_effect=['OK',failure]))
with patch.object(build,'status') as log:
    try:build.run_checks(stub,None,None,'fixture',(True,',','.'))
    except ValueError as exc:assert failure in str(exc)
    else:raise AssertionError('FormSmoke failure accepted')
    assert all(t in str(log.call_args_list) for t in ('source=', 'Excel=mock', 'DPI='))
assert stub.Run.call_count==2 and stub.UseSystemSeparators and stub.DecimalSeparator==','
print('A13 EN/VN/ZH asset and label contracts, mock FormSmoke failure propagation and separator restoration OK')

# A13 final-state regression: every body role is regular in both language pairs.
label=ui.split('Private Function AddText(')[1].split('End Function')[0]
assert 'targetWeight = IIf(strong, 700, 400)' in label
assert 'Set face = New stdole.StdFont' in label and 'face.Weight = targetWeight' in label
assert label.index('.Caption = value') < label.index('Set .Font = face') < label.index('.AutoSize = True')
assert label.rindex('.AutoSize = False') < label.index('.Font.Weight = targetWeight') < label.index('.Height = Application.Max')
for role,key in [('purpose','PurposeEN'),('input','InputEN'),('output','OutputEN')]:
    assert f'PairLines y, content("{role}"), "{key}"' in ui
    for lang in ('vi','zh-Hans'):
        assert guide[role][lang] and guide[role][lang]!=guide[role]['en']
    for suffix,lang in [('', '"en"'),('Local','locale')]:
        assert f'SmokeLabel issues, snapshot, finder.Details, "{key}{suffix}", guide("{role}")({lang}), False' in probe
print('Dynamic label font ownership, role weights, sizing order and A13 body probes verified structurally')

# Inspection exports a live chart, but no defined names (including Excel's Print_Area).
reports=P('src/vba/Reports.bas').read_text('ascii')
inspection=P('src/vba/Acceptance.bas').read_text('ascii').split('Public Function InspectionSmoke(')[1].split('End Function')[0]
assert 'Render answerData, report, "", standaloneXlsx:=True' in inspection
assert 'SaveGenerated report, destination, 1' in inspection
assert 'ChartPages result, book, standaloneXlsx:=standaloneXlsx' in reports
assert reports.count('Optional ByVal standaloneXlsx As Boolean = False')==2
assert [line.strip() for line in reports.splitlines() if '.PrintArea =' in line]==[
    'If Not standaloneXlsx Then .PrintArea = gallery.Range("A1:L" & (rowNo - 1)).Offset(0, lane - 1).Address']
storage=P('src/vba/Storage.bas').read_text('ascii').split('Public Sub SaveGenerated(')[1].split('End Sub')[0]
guard='Require book.Names.Count = 0'
assert storage.index(guard)<storage.index('book.SaveAs')<storage.index('Workbooks.Open')<storage.rindex(guard)<storage.index('PublishStage')
assert '.Delete' not in storage
with tempfile.TemporaryDirectory() as folder:
    report=P(folder)/'inspection.xlsx'
    def make_report(entry):
        with zipfile.ZipFile(report,'w') as z:
            z.writestr('xl/workbook.xml','<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><definedNames>'+entry+'</definedNames></workbook>')
            z.writestr('xl/charts/chart1.xml','<chart><f>Histogram!$D$2:$D$5</f></chart>')
    make_report('')
    build.check_report_names(report)
    for name in ('_xlnm.Print_Area','_xlnm.Print_Titles','Unexpected'):
        make_report(f'<definedName name="{name}" localSheetId="0" hidden="1">Charts!$A$1:$L$25</definedName>')
        reject(lambda:build.check_report_names(report))
print('Inspection XLSX: print-area isolation, both name guards and workbook XML rejection fixtures OK')
