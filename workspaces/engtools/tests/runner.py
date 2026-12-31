"""Test the supervisor with synthetic stdout. No simulated result is release evidence."""
import contextlib,csv,io,json,os,queue,sys,tempfile,zipfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0,'tools')
import excel_runner as r
import excel_worker
from export_oracles import export
from excel_cases import fixture,COMPLETE
assert json.loads(export())==json.loads(Path('tests/oracles.json').read_text('utf8'))
rows=r.inventory()
assert len(rows)==438
baseline=r.read(Path('tests/qa/WindowsBaseline.json'))
meta=r.read(Path('tests/qa/QA-Metadata.json'))
from collections import Counter
assert Counter(baseline['cases'].values())==Counter(meta['counts'])
assert Counter(baseline['benchmarks'].values())==Counter(meta['benchmark_counts'])
target=set(r.qa_targets(rows))
latest=r.read(Path('tests/qa/Windows90.json'))
assert Counter(latest['cases'].values())=={'PASS':381,'FAIL':5,'BLOCKED':52}
assert Counter(latest['benchmarks'].values())=={'PASS':12,'FAIL':4}
with Path('docs/validation/Acceptance90.csv').open(encoding='utf-8-sig') as stream:
    checks=list(csv.DictReader(stream))
assert len(checks)==52 and {v['case'] for v in checks}=={k for k,v in latest['cases'].items() if v=='BLOCKED'}
assert all(v['steps'] in rows[v['case']]['expected'] and v['current']=='NOT RUN' for v in checks)
full=r.read(Path('tests/qa/WindowsA4.json'))
assert Counter(full['cases'].values())=={'PASS':396,'FAIL':1,'BLOCKED':41}
assert Counter(full['benchmarks'].values())=={'PASS':16}
assert len(target)==123 and r.MODES[4]=='qa'
baseline90=latest['cases']
assert not r.compatible({},rows,{},True)
assert not r.compatible({'rows':rows,'benchmarks':{},'build':{'source':'old'},'plan':list(rows)},rows,{'source':'new'},True)
assert all(c in target for c,s in full['cases'].items() if s!='PASS')
with Path('docs/validation/DeltaRetest.csv').open(encoding='utf-8-sig') as stream:
    ledger=list(csv.DictReader(stream))
assert len(ledger)==438 and {v['case'] for v in ledger if v['targeted']=='True'}==target
assert all(v['prior_106ff5742f75']==baseline['cases'][v['case']] and v['prior_90b15aad5794']==baseline90[v['case']] and v['prior_a426d5609082']==full['cases'][v['case']] and v['excel']=='NOT RUN' for v in ledger)
resume_state=dict(rows=rows,benchmarks={},mode='qa',environment={'sessions':[]},plan=list(target),build={'source':'new'})
assert r.compatible(resume_state,rows,{'source':'new'},True)
assert not r.compatible(resume_state,rows,{'source':'old'},True)
assert not r.compatible(dict(resume_state,plan=['unknown']),rows,{'source':'new'},True)
assert all(row['status']=='NOT RUN' for row in rows.values())
assert all(fixture(k) for k in r.catalog())
assert set.union(*(set(r.targets('group',rows,g)) for g in 'ABCDEFGHI'))==set(rows)
assert len(r.targets('full',rows))==438
assert set(['B01', 'B05', 'B07', 'B09', 'B15', 'B16', 'C07', 'C09', 'C12', 'D13', 'E14', 'E18', 'E19', 'E20', 'E21', 'E22', 'F10', 'G12', 'H11', 'I02', 'I03', 'I04', 'I19'])<=COMPLETE
assert len(COMPLETE)==140 and {'G01','I01','I05','I06'}<=COMPLETE and COMPLETE<=r.catalog().keys()
commands=Path('src/vba/Commands.bas').read_text()
routes=commands.split('Select Case expectedRoute')[1].split('Case Else')[0]
assert all('"'+v['Route']+'"' in routes for v in r.catalog().values())
for item,exception in [(None,RuntimeError),('note',TimeoutError)]:
    receiver=object.__new__(r.Worker)
    receiver.lines=queue.Queue()
    receiver.lines.put(item)
    try:receiver.receive(.01)
    except exception:pass
    else:raise AssertionError('accepted missing worker response')
class Fake:
    def __init__(self):self.case=None
    def close(self):pass
    def send(self,job):self.case=job
    def receive(self,limit):
        if not self.case:return dict(ready=True)
        cid=self.case['case']
        if cid=='A01-guard':raise TimeoutError('simulated timeout')
        if cid=='A01-repeat':raise RuntimeError('simulated crash')
        if cid=='A03-functional':return dict(status='PASS',actual={},error='')
        if cid=='A03-guard':raise KeyboardInterrupt()
        return dict(status='PASS',actual=dict(mapped=self.case['route'],accepted=cid,replies=['OK'],action_seconds=[.1]),error='')
with tempfile.TemporaryDirectory() as td,contextlib.redirect_stdout(io.StringIO()):
    root=Path(td)
    target=root/'sync'
    target.mkdir()
    folder=root/'20260101_010203'
    folder.mkdir()
    plan=['A01-guard','A01-repeat','A01-functional','A03-functional','A03-guard']
    state=dict(mode='group',environment=dict(sessions=[]),rows=rows,benchmarks={},build={'source':'simulated'},plan=plan)
    with patch.object(r,'BASE',root),patch.object(r,'Worker',Fake),patch.dict(os.environ,ENGTOOLS_RESULTS_DIR=str(target),LOCALAPPDATA=str(root/'local')):
        try:r.run(SimpleNamespace(timeout=10),folder,state,plan)
        except KeyboardInterrupt:pass
        else:raise AssertionError('no interruption')
        prior=r.read(folder/'checkpoint.json')['rows']
        assert len(state['environment']['sessions'])==4
        assert prior['A01-functional']['status']=='PASS'
        assert set(r.targets('failed',rows,previous=prior))=={plan[0],plan[1],plan[3]}
        assert set(plan)&set(r.targets('resume',rows,previous=prior))=={plan[-1]}
        assert all(prior[k]['seconds'] is not None for k in plan)
        summary=r.package(folder,state)
        assert not summary['eligible_for_review'] and summary['counts']=={'PASS':1,'FAIL':3,'BLOCKED':0,'NOT RUN':434}
        with zipfile.ZipFile(next(target.glob('*.zip'))) as z:
            assert not z.testzip() and {'Summary.json','Environment.json','BUILD.json','Failures/A01-guard/execution.log'}<=set(z.namelist())
            for filename,count in [('Coverage.csv',146),('TestResults.csv',438)]:
                assert len(list(csv.DictReader(io.StringIO(z.read(filename).decode('utf-8-sig')))))==count
print('Runner simulation passed for timeout, restart, false PASS, checkpoint, five modes and evidence export')

partial=r.read(Path('tests/qa/Windows7c.json'))
assert Counter(partial['cases'].values())=={'PASS':15,'FAIL':3,'NOT RUN':420}
assert all(k in r.qa_targets(rows) for k in ('B13-functional','B13-guard','B13-repeat','I11-repeat'))
assert {'A09','A11','A12'}<=COMPLETE
assert 'paste' not in r.catalog()['A11']['Guide'][0].lower()
assert 'destinations' not in rows['A11-functional']['expected']
class Restartable(Fake):
    def receive(self,limit):
        if self.case and self.case['id']=='A06':
            return dict(status='FAIL',actual={'phase':'Help rendering and route','action_started':False,'restart':True},error='Help rendering')
        return super().receive(limit)
with tempfile.TemporaryDirectory() as td,contextlib.redirect_stdout(io.StringIO()):
    folder=Path(td)
    plan=['A06-functional','A06-guard','A06-repeat','A07-functional']
    state=dict(mode='full',environment=dict(sessions=[]),rows=r.inventory(),benchmarks={},build={'source':'simulated'},plan=plan)
    with patch.object(r,'Worker',Restartable):
        r.run(SimpleNamespace(timeout=10),folder,state,plan)
    assert [state['rows'][cid]['status'] for cid in plan]==['FAIL']*3+['PASS']
    assert len(state['environment']['sessions'])==4
    with patch.dict(os.environ,TEMP=td):
        def broken(macro,*args):
            assert macro=='ValidationRoute'
            raise RuntimeError('invalid Help width')
        app=SimpleNamespace(UseSystemSeparators=True,DecimalSeparator='.',ThousandsSeparator=',')
        info=excel_worker.execute(app,broken,state['rows'][plan[0]],folder)
        assert info['status']=='FAIL' and not info['actual']['action_started'] and 'Help rendering' in info['error']
print('Three recoverable Help failures preserved, next case executed')

# Isolate Windows evidence without Excel or an installed XLAM. A missing or
# incomplete checkpoint must never be turned into a completed package.
with tempfile.TemporaryDirectory() as td,contextlib.redirect_stdout(io.StringIO()):
    root=Path(td)
    case='B13-functional'
    original=r.inventory()
    original[case].update(status='FAIL',error='formula retention',seconds=2)
    state=dict(rows=original,benchmarks={},environment={},build={'source':'a426d5609082','xlam_sha256':'1'*64},
               mode='group',plan=[case],active=None)
    remote=root/'sync'
    folder=remote/'20261218_211736_341980'
    folder.mkdir(parents=True)
    checkpoint=folder/'checkpoint.json'
    r.save(checkpoint,state)
    saved=checkpoint.read_bytes()
    local=root/'local'
    real_zip=zipfile.ZipFile
    def local_only(path,*args,**kw):
        assert Path(path).is_relative_to(local)
        return real_zip(path,*args,**kw)
    with patch.dict(os.environ,LOCALAPPDATA=str(local),ENGTOOLS_RESULTS_DIR=str(remote)),patch.object(r.zipfile,'ZipFile',local_only):
        with patch.object(r,'Worker',side_effect=AssertionError('Excel started')),patch.object(sys,'argv',['runner','--package-only','--from-run',str(folder)]):
            assert r.main()==0
        synced=next(remote.glob('*.zip'))
        contents=synced.read_bytes()
        assert contents==next(local.rglob('*.zip')).read_bytes()
        with real_zip(io.BytesIO(contents)) as archive:
            assert archive.testzip() is None and json.loads(archive.read('Summary.json'))['counts']['FAIL']==1
        # Keep an existing ZIP, even if the caller thinks it is invalid.
        synced.write_bytes(b'previous')
        r.package_checkpoint(folder)
        assert synced.read_bytes()==b'previous' and checkpoint.read_bytes()==saved
        synced.unlink()
        copier=r.shutil.copyfileobj
        def offline(src,dest,*args):
            if str(getattr(dest,'name','')).endswith('.part'):raise OSError('Drive offline')
            return copier(src,dest,*args)
        with patch.object(r.shutil,'copyfileobj',offline):
            r.package_checkpoint(folder)
        assert not synced.exists() and not list(remote.glob('*.part'))
        assert len(list(local.rglob('*.zip')))==3
        with patch.object(real_zip,'testzip',return_value='Summary.json'):
            try:r.package_checkpoint(folder)
            except ValueError as error:assert '--package-only' in str(error)
            else:raise AssertionError('Bad archive published')
        assert not synced.exists()
        original[case]['status']='NOT RUN'
        r.save(checkpoint,state)
        try:r.package_checkpoint(folder)
        except AssertionError as error:assert 'Resume' in str(error)
        else:raise AssertionError('Incomplete checkpoint accepted')
print('Local CRC before publication, recovery without Excel, collision and sync failures passed')
