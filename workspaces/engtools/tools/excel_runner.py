"""Offline supervisor. Results are specific to one source revision and one XLAM digest."""
import tempfile, uuid, re
import argparse, csv, datetime, hashlib, json, locale, os, platform, queue, shutil
import subprocess, sys, threading, time, zipfile
from pathlib import Path
from check_xlam import ROOT, check as inspect_xlam
from excel_cases import BENCH, COMPLETE, check, fixture
from catalog import catalog
import delta

XLAM=ROOT/'dist/EngTools.xlam'
BASE=ROOT/'dist/Validation'
STATUSES=('PASS','FAIL','BLOCKED','NOT RUN')
MODES=('full','failed','resume','group','qa','smoke','delta')

def read(path):
    return json.loads(path.read_text('utf8'))

def save(path,data):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=1,default=str),encoding='utf8')
    tmp.replace(path)

def table(path,fields,items):
    with path.open('w',newline='',encoding='utf-8-sig') as f:
        out=csv.DictWriter(f,fields,extrasaction='ignore',lineterminator='\n')
        out.writeheader()
        for row in items:
            values={k:json.dumps(v,ensure_ascii=False,default=str) if isinstance(v,(dict,list)) else v for k,v in row.items()}
            out.writerow({k:("'"+v if isinstance(v,str) and v.startswith(('=','+','-','@')) else v) for k,v in values.items()})

def inventory(with_contracts=True):
    tools=catalog()
    with (ROOT/'tests/seeds.csv').open(encoding='utf-8-sig') as stream:seeds=list(csv.DictReader(stream))
    check(len(seeds)==489 and {x['Case'] for x in seeds}=={k+'-'+a for k in tools for a in ('functional','guard','repeat')},'seed coverage')
    rows={}
    for seed in seeds:
        k=seed['ID']
        cid=seed['Case']
        check(cid.startswith(k+'-') and seed['Expected'],'invalid seed')
        rows[cid]=dict(case=cid,id=k,route=tools[k]['Route'],kind=cid.split('-')[1],expected=seed['Expected'],actual={},status='NOT RUN',seconds=None,error='')
    if not with_contracts:return rows
    with (ROOT/'docs/validation/Acceptance90.csv').open(encoding='utf-8-sig') as stream:
        for item in csv.DictReader(stream):
            rows[item['case']]['expected']+=' '+item['steps']
    return rows

def targets(mode,rows,group='',previous=None):
    if mode=='group':check(group in tuple('ABCDEFGHI'),'Choose A through I')
    if mode in ('failed','resume'):check(previous is not None,'No compatible previous checkpoint')
    return [k for k,r in rows.items() if mode=='full' or
            mode=='group' and k[0]==group or mode=='failed' and previous[k]['status'] in ('FAIL','BLOCKED')
            or mode=='resume' and previous[k]['status']=='NOT RUN']

def qa_targets(rows):
    # Historical results select cases only. Start each new run with zero passes.
    baseline=read(ROOT/'tests/qa/WindowsA4.json')['cases']
    check(set(baseline)==set(rows),'QA baseline mismatch')
    affected={cid.split('-')[0] for cid,status in baseline.items() if status in ('FAIL','BLOCKED')}
    return [cid for cid,r in rows.items() if r['id'] in affected]

def compatible(last,rows,build,resume):
    if not isinstance(last,dict) or not isinstance(last.get('build'),dict) or not isinstance(last['build'].get('source'),str) or not last['build']['source']:
        return False
    if not isinstance(last.get('rows'),dict) or set(last['rows'])!=set(rows) or not isinstance(last.get('benchmarks'),dict):
        return False
    cases={**last['rows'],**last['benchmarks']}
    if not all(isinstance(v,dict) and v.get('status') in STATUSES for v in cases.values()):return False
    plan=last.get('plan')
    if not isinstance(plan,list) or not plan or not all(isinstance(k,str) and k in cases for k in plan):return False
    if resume:
        if len(plan)!=len(set(plan)):return False
        if build.get('xlam_sha256') and last.get('seal')!=delta.seal(last):return False
        if any(v['status']!='NOT RUN' for c,v in cases.items() if c not in plan):return False
        if any(rows[c][f]!=last['rows'][c].get(f) for c in rows for f in ('case','route','expected','kind','id')):return False
        if not all(v.get('case')==cid and all(field in v for field in ('id','route','kind','expected','actual','error')) and isinstance(v['actual'],dict)
                   for cid,v in cases.items()):return False
        return last.get('mode') in MODES and isinstance(last.get('environment'),dict) and isinstance(last['environment'].get('sessions'),list) and last['build']==build and any(cases[c]['status']=='NOT RUN' for c in plan)
    return any(v['status'] in ('FAIL','BLOCKED') for v in cases.values())

def report(folder,state):
    rows=state['rows']
    counts={s:sum(v['status']==s for v in rows.values()) for s in STATUSES}
    coverage=[]
    for k,item in catalog().items():
        rec={a:rows[k+'-'+a]['status'] for a in ('functional','guard','repeat')}
        status=next((s for s in ('FAIL','BLOCKED','NOT RUN') if s in rec.values()),'PASS')
        coverage.append(dict(id=k,tool=item['Title'][0],route=item['Route'],status=status,**rec))
    table(folder/'Coverage.csv',['id','tool','route','functional','guard','repeat','status'],coverage)
    table(folder/'TestResults.csv',['case','id','kind','expected','actual','status','seconds','error'],rows.values())
    summary=dict(build=state['build'],baseline=state.get('baseline_source'),mode=state['mode'],counts=counts,tools=len(coverage),
                 verified_tools=sum(v['status']=='PASS' for v in coverage),
                 mapped_tools=len({v['id'] for v in rows.values() if v['actual'].get('mapped')==v['route']}),
                 attempted=489-counts['NOT RUN'],benchmarks=state['benchmarks'],
                 full_regression=state['mode']=='full' and not counts['NOT RUN'],
                 release_approved=False,review='Independent review and Windows UI/DPI validation required')
    from statistics import median
    summary['median_seconds']={}
    for category in BENCH:
        batch=[state['benchmarks'].get(f'Benchmark-{category}-{i}') for i in range(4)]
        if all(b and b['status']=='PASS' for b in batch):
            summary['median_seconds'][category]=median(b['actual']['action_seconds'][0] for b in batch[1:])
    summary['benchmark_counts']={s:sum(b['status']==s for b in state['benchmarks'].values()) for s in STATUSES}
    sessions=state['environment'].get('sessions',[])
    summary['chakra_observed']=bool(sessions) and all(s.get('chakra',{}).get('status')=='OBSERVED' for s in sessions)
    summary['eligible_for_review']=summary['full_regression'] and counts['PASS']==489 and len(summary['median_seconds'])==4
    planned=state.get('plan',[])
    summary.update(planned=len(planned),remaining=[cid for cid in planned if (rows.get(cid) or state['benchmarks'][cid])['status']=='NOT RUN'],
                   wheel='BLOCKED',security='HOLD',release_approved=False)
    save(folder/'Security.json',dict(build=state['build'],status='HOLD',sessions=[s.get('chakra',{}) for s in sessions],
        observations={cid:rows[cid]['status'] for cid in ('B01-functional','B10-functional','B15-functional','I11-repeat','I13-repeat','I13-functional','I14-functional')},
        pending=['Defender','installer and removal','offline observation','publisher policy','advisory disposition','physical wheel']))
    save(folder/'Selection.json',dict(selection=state.get('selection',{}),candidate=state['build'],plan=planned,remaining=summary['remaining']))
    save(folder/'Summary.json',summary)
    if state['build'].get('xlam_sha256'):
        with (ROOT/'docs/validation/Assisted-A4.csv').open(encoding='utf-8-sig') as stream:
            items=list(csv.DictReader(stream))
        for item in items:
            item.update(manual_status='NOT RUN',observed='',evidence_path='',reviewer='',xlam_sha256=state['build']['xlam_sha256'])
        table(folder/'Assisted-RC.csv',list(items[0]),items)
        with (delta.BASE/'design/NativeUIAcceptance.csv').open(encoding='utf-8-sig') as f:
            observations=list(csv.DictReader(f))
        for item in observations:
            item.update(status='BLOCKED' if item['ID'] in ('UI-07','UI-08') else 'NOT RUN',
                        xlam_sha256=state['build']['xlam_sha256'],dpi='',client='',trace='',screenshot='',reviewer='')
        for item in observations:
            if item['ID'] in ('UI-03','UI-05') and sessions:
                item['status']='PASS' if all(s.get('forms')=='OK' for s in sessions) else 'BLOCKED'
                item['trace']='Environment.json / FormSmoke CheckViewport'
            if item['ID']=='UI-10':
                checks=[v['actual'] for v in rows.values() if v['kind']=='functional']
                item['trace']='TestResults.csv / ValidationRoute and ValidationBounds'
                if len(checks)==163 and all(c.get('mapped') and 'compact|' in c.get('bounds','') for c in checks) and sessions and all(s.get('tooltip_controls')==377 and s.get('forms')=='OK' for s in sessions):
                    item['status']='PASS'
        table(folder/'NativeUI.csv',list(observations[0]),observations)
        with (delta.BASE/'design/RC2/CaseTriage.csv').open(encoding='utf-8-sig') as stream:
            triage=list(csv.DictReader(stream))
        for item in triage:
            cid=item['Case']
            item.update(run=state.get('run_id',''),candidate=state['build']['source'],xlam_sha256=state['build']['xlam_sha256'],
                        actual=rows[cid]['status'],observed='',reviewer='',evidence='',decision='NOT RUN')
        table(folder/'CaseReview.csv',list(triage[0]),triage)
        manual=[dict(id=k,route=t['Route'],language=l,seed=rows[k+'-functional']['expected'],xlam_sha256=state['build']['xlam_sha256'],observed='',evidence='',reviewer='',status='NOT RUN') for k,t in catalog().items() if not t['Example'] for l in ('VN','ZH')]
        check(len(manual)==82 and {i['id'] for i in manual}==set(delta.SEED['manual_input_tools']),'Manual loader inventory')
        for item in manual:
            observed=rows['I17-functional']['actual'].get('workflows',{})
            repeat=rows['I17-repeat']['actual'].get('workflows',{})
            key=item['id']+'-'+item['language']
            item.update(functional=observed.get(key,'NOT RUN'),repeat=repeat.get(key,'NOT RUN'))
        table(folder/'I17-manual.csv',list(manual[0]),manual)
    save(folder/'Environment.json',state['environment'])
    save(folder/'BUILD.json',state['build'])
    return summary

def output_folder():
    configured=os.environ.get('ENGTOOLS_RESULTS_DIR')
    if configured:
        dest=Path(configured)
        if dest.is_dir():return dest
        return BASE
    for parent in ROOT.parents:
        if parent.name.casefold()=='1. engtools add-in' and parent.parent.name.casefold()=='6. codex':
            dest=parent/'From Codex'
            if dest.is_dir() and not dest.is_symlink() and dest.resolve().parent==parent.resolve():return dest
    return BASE

def publish(local,remote):
    # A Drive reader must never see a half-written .zip. Do not reopen it on Drive.
    if remote.exists():raise FileExistsError(f'Existing result preserved: {remote}')
    pending=remote.with_name('.'+remote.name+'.'+uuid.uuid4().hex+'.part')
    try:
        with local.open('rb') as src,pending.open('xb') as out:
            shutil.copyfileobj(src,out)
            out.flush()
            check(out.tell()==local.stat().st_size,'Short write during publication')
        if os.name=='nt':pending.rename(remote)  # Windows rename refuses a collision
        else:os.link(pending,remote)
    finally:
        pending.unlink(missing_ok=True)

def package(folder,state,recovery=False):
    local_root=Path(os.environ.get('LOCALAPPDATA') or tempfile.gettempdir())/'EngTools'/'Validation'
    local_root.mkdir(parents=True,exist_ok=True)
    stage=Path(tempfile.mkdtemp(prefix='run-',dir=local_root))
    name='EngTools-TestResults_'+state['build']['source'][:12]+'_'+folder.name+'.zip'
    check(Path(name).name==name and '/' not in name and '\\' not in name,'Invalid result name')
    archive=stage/(name+'.part')
    try:
        summary=report(stage,state)
        reports=sorted(stage.iterdir())
        with zipfile.ZipFile(archive,'x',zipfile.ZIP_DEFLATED) as z:
            for f in reports:z.write(f,f.name)
            for f in sorted((folder/'Failures').rglob('*')):
                if f.is_file() and not f.is_symlink() and f.resolve().is_relative_to(folder.resolve()):
                    z.write(f,f.relative_to(folder))
        with zipfile.ZipFile(archive) as z:
            bad=z.testzip()
            check(bad is None,f'CRC failure in {bad}')
            check(json.loads(z.read('Summary.json'))['counts']==summary['counts'],'Summary mismatch')
            check(json.loads(z.read('BUILD.json'))==state['build'],'Build mismatch')
        archive=archive.rename(stage/name)
    except (OSError,ValueError,KeyError,AssertionError,zipfile.BadZipFile) as exc:
        raise ValueError(f'Local evidence packaging failed at {archive} ({type(exc).__name__}: {exc}). Checkpoint {folder/"checkpoint.json"}. Retry with --package-only --from-run "{folder}"') from exc
    with archive.open('rb') as stream:digest=hashlib.file_digest(stream,'sha256').hexdigest()
    print('Validated local ZIP',archive,'SHA-256',digest,flush=True)
    if not recovery:
        try:
            for f in reports:shutil.copyfile(f,folder/f.name)
        except OSError as exc:print('Report sync failed',type(exc).__name__,exc)
    dest=archive
    try:
        remote=output_folder()/name
        publish(archive,remote)
        dest=remote
    except (OSError,AssertionError) as exc:
        print('Publication failed',type(exc).__name__,exc,'using validated local ZIP',archive,flush=True)
    print('Results',dest,flush=True)
    print(summary['counts'])
    return summary

def package_checkpoint(folder):
    check(folder is not None,'Use --package-only --from-run "folder containing checkpoint.json"')
    state=read(folder/'checkpoint.json')
    check(isinstance(state,dict) and not state.get('active'),'Interrupted checkpoint. Resume the matching build first.')
    rows,bench,plan=state['rows'],state['benchmarks'],state['plan']
    check(isinstance(rows,dict) and set(rows)==set(inventory(False)) and isinstance(bench,dict),'Checkpoint inventory mismatch')
    expected={f'Benchmark-{name}-{i}' for name in BENCH for i in range(4)}
    check(set(bench)<=expected and state['mode'] in MODES,'Invalid benchmark or mode')
    cases={**rows,**bench}
    check(isinstance(plan,list) and plan and len(set(plan))==len(plan) and set(plan)<=cases.keys(),'Invalid checkpoint plan')
    if state['mode']=='full':
        check(set(plan)==set(cases) and set(bench)==expected,'Incomplete full regression plan')
    for cid,row in cases.items():
        check(row['case']==cid and row['status'] in STATUSES and isinstance(row['actual'],dict),'Invalid record '+cid)
        check((cid in plan)==(row['status']!='NOT RUN'),'Incomplete checkpoint at '+cid+'. Resume first.')
        if row['status']=='PASS':
            check(row['actual'].get('accepted')==cid and row['actual'].get('action_seconds'),'Missing PASS evidence '+cid)
    check(all(re.fullmatch('[a-fA-F0-9]+',state['build'][k]) for k in ('source','xlam_sha256'))
          and len(state['build']['xlam_sha256'])==64,'Invalid checkpoint build identity')
    return package(folder,state,recovery=True)


class Worker:
    def __init__(self):
        self.p=subprocess.Popen([sys.executable,'-B','-X','utf8','-u',str(ROOT/'tools/excel_worker.py'),str(XLAM)],
            stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf8',errors='replace')
        self.lines=queue.Queue()
        def listen():
            for line in self.p.stdout:self.lines.put(line)
            self.lines.put(None)
        threading.Thread(target=listen,daemon=True).start()

    def receive(self,seconds):
        until=time.monotonic()+seconds
        notes=[]
        while True:
            try:line=self.lines.get(timeout=max(0,until-time.monotonic()))
            except queue.Empty:raise TimeoutError('Excel COM timed out. Check the dedicated Excel process.')
            if line is None:raise RuntimeError('Excel worker stopped '+''.join(notes[-10:]))
            try:return json.loads(line)
            except ValueError:notes.append(line)

    def send(self,request):
        self.p.stdin.write(json.dumps(request)+'\n')
        self.p.stdin.flush()

    def close(self):
        try:
            self.send({'stop':True})
            self.p.wait(timeout=4)
        except (OSError,subprocess.TimeoutExpired):
            self.p.kill()
            self.p.wait()
        self.p.stdout.close()
        self.p.stdin.close()

def environment():
    import ctypes
    memory=ctypes.c_ulonglong()
    ctypes.windll.kernel32.GetPhysicallyInstalledSystemMemory(ctypes.byref(memory))
    return dict(windows=platform.platform(),cpu=platform.processor(),logical_cpu=os.cpu_count(),
                ram_kib=memory.value,locale=locale.getlocale(),python=sys.version,sessions=[])

def run(args,folder,state,plan):
    worker=None
    failures=0
    try:
        for no,cid in enumerate(plan,1):
            r=state['rows'].get(cid) or state['benchmarks'][cid]
            dest=folder/'Failures'/cid
            print(f'[{no}/{len(plan)}] {cid}',flush=True)
            if cid=='I11-repeat':print('Assisted: two confirmations on disposable A_01 only. Check the workbook before choosing Yes.',flush=True)
            state['active']=cid
            save(folder/'checkpoint.json',state)
            start=time.monotonic()
            startup=worker is None
            restart=False
            try:
                if worker is None:
                    worker=Worker()
                    session=worker.receive(args.timeout)
                    check(session.get('ready'),'worker startup')
                    state['environment']['sessions'].append(session)
                startup=False
                failures=0
                worker.send(dict(r,folder=str(dest.resolve())))
                result=worker.receive(max(1200,args.timeout) if r['id']=='I17' else max(300,args.timeout) if r['kind']=='benchmark' or r['id'] in ('I11','I13','E15') else args.timeout)
                if cid=='I13-repeat' and result.get('status')=='PASS':
                    # No retry masking a failure. Require two independent blocks of three.
                    first=result['actual']
                    check(first.get('accepted')==cid and len(first['focus'])==len(first['replies'])==3,'initial I13 evidence')
                    worker.close();worker=None
                    worker=Worker()
                    fresh=worker.receive(args.timeout)
                    check(fresh.get('ready') and fresh['pid']!=state['environment']['sessions'][-1]['pid'],'fresh instance')
                    state['environment']['sessions'].append(fresh)
                    worker.send(dict(r,folder=str((dest/'second').resolve())))
                    result=worker.receive(max(300,args.timeout))
                    result['actual']['first_session']=first
                    if result.get('status')=='PASS':check(len(result['actual']['focus'])==len(result['actual']['replies'])==3,'second I13 evidence')
                check(result.get('status') in STATUSES[:3],'worker protocol')
                actual=result['actual']
                if result['status']=='PASS':
                    check(actual.get('mapped')==r['route'] and actual.get('accepted')==cid and actual.get('replies') and actual.get('action_seconds'),'missing case evidence')
                    check(r['kind']!='functional' or r['id'] in COMPLETE,'unverified functional contract')
                    if r['route']=='productivity' and r['kind']!='guard':
                        proofs=actual.get('output_contract',[])
                        check(len(proofs)==(2 if r['kind']=='repeat' else 1) and all(t['id']==r['id'] and t['verified'] and t['sheet']==f'A_{ix:02}' and t['source'] and t['output'] for ix,t in enumerate(proofs,1)),'missing productivity output proof')
                r.update(status=result['status'],actual=actual,error=result['error'])
                restart=bool(actual.get('restart'))
            except KeyboardInterrupt:
                r.update(seconds=round(time.monotonic()-start,4),error='Interrupted before result')
                save(folder/'checkpoint.json',state)
                raise
            except Exception as exc:
                r.update(status='FAIL' if isinstance(exc,TimeoutError) or state['environment']['sessions'] else 'BLOCKED',error=str(exc))
                restart=True
                if startup:failures+=1
            r['seconds']=round(time.monotonic()-start,4)
            if r['status']!='PASS':
                dest.mkdir(exist_ok=True,parents=True)
                save(dest/'case.json',r)
                if not (dest/'input.json').exists():save(dest/'input.json',fixture(r['id'],r['kind']=='benchmark'))
                (dest/'execution.log').write_text(cid+' '+r['status']+' '+r['error'],encoding='utf8')
            print(r['status'],r['error'][:150],flush=True)
            state['active']=None
            save(folder/'checkpoint.json',state)
            if worker and (restart or no%50==0 or r['status']=='FAIL'):
                worker.close()
                worker=None
            if failures>=3:
                print('Three consecutive Excel startup failures. Resume after checking Excel.')
                break
    finally:
        if worker:worker.close()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',nargs='?',choices=MODES)
    parser.add_argument('group',nargs='?',default='')
    parser.add_argument('--cases',default='')
    parser.add_argument('--timeout',type=int,default=120)
    parser.add_argument('--from-run',type=Path)
    parser.add_argument('--qa-delta',action='store_true')
    parser.add_argument('--package-only',action='store_true')
    parser.add_argument('--review',type=Path)
    args=parser.parse_args()
    if args.review:
        check(args.from_run and not args.mode and not args.package_only and not args.qa_delta,'Specify --from-run and --review only')
        state=read(args.from_run/'checkpoint.json')
        check(not state.get('active') and state['build']==read(ROOT/'dist/BUILD.json') and state['build']['xlam_sha256']==hashlib.sha256(XLAM.read_bytes()).hexdigest(),'Review identity')
        check(re.fullmatch(r'[0-9]{8}_[0-9]{6}_[0-9]{6}',state['run_id']) and state['run_id']==args.from_run.name,'Run folder mismatch')
        reviewed=delta.observations(state,args.review)
        out=args.review.parent/('Independent-'+state['run_id']+'.json')
        with out.open('x',encoding='utf8') as stream:json.dump(reviewed,stream,indent=1,ensure_ascii=False)
        print('Independent decisions',out,'Outstanding',len(reviewed['outstanding']),'HOLD')
        return 0
    if args.package_only:
        check(not args.mode and not args.qa_delta,'Use --package-only without a test mode')
        package_checkpoint(args.from_run)
        return 0
    check(sys.platform=='win32' and args.timeout>=5,'Windows Excel and a timeout of at least 5 seconds required')
    if not args.mode:
        print('1 Full Regression\n2 Retest Failed Cases\n3 Resume Interrupted Test\n4 Test Selected Group\n5 QA Delta Retest\n6 Smoke\n7 Delta with smoke')
        choice=input('Mode [1]: ').strip() or '1'
        check(choice in ('1','2','3','4','5','6','7'),'Invalid mode')
        args.mode=MODES[int(choice)-1]
    if args.mode=='qa':check(not args.from_run,'QA Delta uses the packaged baseline. Use failed --from-run for a specific checkpoint.')
    if args.mode=='group' and not args.group:args.group=input('Group A-I: ')
    check(XLAM.is_file() and (ROOT/'dist/BUILD.json').is_file(),'Run Build-EngTools.cmd first')
    build=read(ROOT/'dist/BUILD.json')
    check(build['source']==read(ROOT/'BUILD.json')['source'] and build['xlam_sha256']==hashlib.sha256(XLAM.read_bytes()).hexdigest(),'Build identity mismatch')
    from rc_verify import verify_kit
    verify_kit()
    check(build.get('correspondence',{}).get('strings'),'Missing saved strings comparison')
    check(build.get('correspondence',{}).get('modules'),'Missing saved VBA comparison')
    inspect_xlam(XLAM)
    with zipfile.ZipFile(XLAM) as z:
        check(z.read('customUI/customUI14.xml')==(ROOT/'src/ribbon/customUI14.xml').read_bytes(),'Ribbon revision mismatch')
    BASE.mkdir(exist_ok=True)
    rows=inventory()
    previous=None
    if args.qa_delta:
        check(args.mode=='failed' and not args.from_run,'Use failed --qa-delta without --from-run')
        args.mode='qa'
    if args.mode in ('failed','resume'):
        paths=[args.from_run/'checkpoint.json'] if args.from_run else sorted(BASE.glob('*/checkpoint.json'),reverse=True)
        for p in paths:
            try:last=read(p)
            except (OSError,ValueError):continue
            if compatible(last,rows,build,args.mode=='resume'):
                previous=last['rows']
                break
        check(previous is not None,'No compatible checkpoint. Resume requires an interrupted run on the same XLAM. Choose 5 for the packaged Windows baseline or 1 for a fresh full run.')
    selection={}
    if args.mode in ('delta','smoke'):
        selection=delta.selection(rows,args.mode,build['source'])
        plan=list(selection['ids'])
    elif args.cases:plan=[c for c in args.cases.split(',') if c in rows]
    else:plan=qa_targets(rows) if args.mode=="qa" else targets(args.mode,rows,args.group.upper(),previous)
    state=dict(rows=rows,mode=args.mode,build=build,environment=environment(),benchmarks={},plan=plan)
    state['selection']=selection
    if args.mode=='failed':
        plan[:]=list(dict.fromkeys(plan+['I13-repeat']))
    if args.mode=='resume':
        state=last
        plan=[c for c in last['plan'] if (last['rows'].get(c) or last['benchmarks'][c])['status']=='NOT RUN']
    elif args.mode in ('full','failed','qa','delta'):
        for name,k in BENCH.items():
            if args.mode=='delta' and name not in selection['benchmarks']:continue
            if args.mode=='failed' and not any(cid.startswith('Benchmark-'+name+'-') and rec['status'] in ('FAIL','BLOCKED') for cid,rec in last['benchmarks'].items()):
                continue
            for i in range(4):
                cid='Benchmark-'+name+'-'+str(i)
                state['benchmarks'][cid]=dict(case=cid,id=k,route=rows[k+'-functional']['route'],kind='benchmark',status='NOT RUN',actual={},error='',expected='Warm-up' if not i else 'Timed production action')
                plan.append(cid)
    check(plan,'No matching cases to run')
    baseline=read(ROOT/'tests/qa/WindowsA4.json')['source'] if args.mode=='qa' else last['build']['source'] if previous else 'fresh'
    if selection:baseline=selection['baseline']['source']
    if args.mode=='resume':baseline=state.get('baseline_source',baseline)
    state['seal']=delta.seal(state)
    print('Source',build['source'],'XLAM',build['xlam_sha256'],'baseline',baseline,selection.get('baseline',{}))
    for cid in plan:print(cid,selection.get('reasons',{}).get(cid,args.mode if not cid.startswith('Benchmark') else 'benchmark impact'))
    print('Revision',build['source'][:12],'| Baseline',baseline[:12],'| Planned',len(plan),'including',sum(c.startswith('Benchmark-') for c in plan),'benchmarks',flush=True)
    state.setdefault('baseline_source',baseline)
    folder=BASE/datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    folder.mkdir()
    state['run_id']=folder.name
    # Keep working copies outside the immutable kit and out of the automated verdict.
    report(folder,state)
    (folder/'Failures').mkdir()
    if args.mode=='resume' and (p.parent/'Failures').is_dir():shutil.copytree(p.parent/'Failures',folder/'Failures',dirs_exist_ok=True)
    print('Checkpoint',folder)
    try:run(args,folder,state,plan)
    except KeyboardInterrupt:print('Interrupted. Use resume.')
    finally:summary=package(folder,state)
    volume=0
    if state['mode']=='full':
        import subprocess
        volume=subprocess.call([sys.executable,'-B','-X','utf8','-u',str(ROOT/'tools/volume_runner.py')])
    return 0 if not volume and all((state['rows'].get(c) or state['benchmarks'][c])['status']=='PASS' for c in state['plan']) else 1

if __name__=='__main__':
    try:sys.exit(main())
    except (AssertionError,OSError,ValueError,KeyError,TypeError,EOFError,zipfile.BadZipFile) as exc:
        print('Unable to start or finish testing.',exc)
        sys.exit(2)
