"""Plan only. A historical status is never a candidate result."""
import hashlib,json,re
from pathlib import Path
from excel_cases import BENCH,ROOT
BASE=ROOT/'docs/rc2'
SEED=json.loads((BASE/'design/RC2/DeltaSeeds.json').read_text())
PRODUCTIVITY_IDS=('A17','A18','A19','A20','A21','A22','A23','A24','A25','A26','A27','B17','B18','B19','C13','C14','D16')
assert len(SEED['manual_input_tools'])==24 and not set(PRODUCTIVITY_IDS).intersection(SEED['manual_input_tools'])
SEED['manual_input_tools']=[*SEED['manual_input_tools'],*PRODUCTIVITY_IDS]
GROUPS={'src/vba/SheetAudit.bas':'AC','src/vba/LiveSPC.bas':'EFHI'}
SHARED={'Commands','Working','Reports','Runtime','Linked','Storage','InputData','Acceptance'}
def manifest(path):
    items={}
    for line in path.read_text('utf8').splitlines():
        sha,key=line.split('  ',1)
        if not re.fullmatch('[a-f0-9]{64}',sha) or key in items:raise ValueError('Invalid manifest')
        items[key]=sha
    return items

def revision(items):
    index=''.join(items[k]+'  '+k+'\n' for k in sorted(items,key=lambda k:tuple(k.split("/")))
        if k.split('/')[0] in ('src','tools','vendor','tests','runtime','templates') or k.endswith('.cmd'))
    return hashlib.sha256(index.encode()).hexdigest()

def reviewed(rows):
    history=json.loads((BASE/'History.json').read_text())
    if set(history)!={'qa','full'} or any(set(run)!=set(rows) or set(run.values())-{'PASS','FAIL','BLOCKED','NOT RUN'} for run in history.values()):
        raise ValueError('History scope')
    pending={cid for run in history.values() for cid,v in run.items() if v in ('FAIL','BLOCKED')}
    if pending!=set(SEED['unresolved_cases']):raise ValueError('Prior case mismatch')
    return history,pending

def plan_for(rows,mode,changed,history,pending):
    selected={}
    def add(cid,why):
        if cid in rows:selected.setdefault(cid,set()).add(why)
    for k in SEED['minimum_smoke_tools']:
        add(k+'-functional','smoke')
        add(k+'-guard','smoke safety')
    for k in 'B01 B10 B15 I11 I14'.split():add(k+'-guard','critical guard')
    reasons={};bench=set()
    if mode=='delta':
        groups=set()
        for cid in pending:
            for kind in SEED['case_kinds']:add(cid.split('-')[0]+'-'+kind,'prior unresolved')
        if changed is None or not history:
            groups.update('ABCDEFGHI');bench.update(BENCH)
            reasons['fallback']='missing or inconsistent reviewed evidence'
        for path in sorted(changed or []):
            if path in GROUPS:
                scope=GROUPS[path];groups.update(scope)
                bench.update(k for k,v in BENCH.items() if v[0] in scope)
                reasons[path]='groups '+scope
            elif path.startswith('tests/benchmark/') and Path(path).stem in BENCH:
                name=Path(path).stem;bench.add(name)
                for kind in SEED['case_kinds']:add(BENCH[name]+'-'+kind,'benchmark fixture')
                reasons[path]='benchmark '+name
            elif path in ('README.md','CHANGE_REPORT.md','BUILD.json','docs/rc/Diff.csv') or path.startswith('docs/rc2/'):
                reasons[path]='identity, authored specification or historical evidence only'
            elif path.startswith('src/forms/ToolFinder.') or path.startswith('src/ribbon/'):
                groups.update('ABCDEFGHI')
                reasons[path]='shared UI and routing, all groups'
            else:
                groups.update('ABCDEFGHI');bench.update(BENCH)
                reasons[path]='shared execution' if Path(path).stem in SHARED else 'unbounded dependency or contract'
        for cid,r in rows.items():
            if cid[0] in groups:add(cid,'dependency expansion')
            if r['id'] in SEED['manual_input_tools']:add(cid,'I17 workflow dependency')
    ids=[k for k in rows if k in selected]
    return dict(ids=ids,benchmarks=sorted(bench),reasons={k:sorted(selected[k]) for k in ids},
        excluded={k:'outside smoke' if mode=='smoke' else 'no affected dependency' for k in rows if k not in selected},
        changes=reasons,baseline=SEED['baseline'],history=history)

def selection(rows,mode,source):
    history={};pending=set(SEED['unresolved_cases']);changed=None
    try:
        history,pending=reviewed(rows)
        before=manifest(BASE/'prior.sha256');now=manifest(ROOT/'SHA256SUMS.txt')
        if revision(before)==SEED['baseline']['source'] and revision(now)==source:
            changed={k for k in before.keys()|now.keys() if before.get(k)!=now.get(k)}
    except (OSError,ValueError,KeyError,TypeError,AttributeError):
        changed=None
    return plan_for(rows,mode,changed,history,pending)

def seal(state):
    identity=[state['mode'],state['build'],state['plan']]
    return hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()

def observations(state,review):
    """Validate external reviewer decisions. Never edit or replace raw test results."""
    import csv
    if not state.get('run_id') or state.get('seal')!=seal(state):raise ValueError('Unknown run or changed plan')
    with review.open(encoding='utf-8-sig') as f:items=list(csv.DictReader(f))
    if len(items)!=15 or {item['Case'] for item in items}!=set(SEED['unresolved_cases']):raise ValueError('Review scope')
    accepted={}
    for item in items:
        cid=item['Case']
        row=state['rows'][cid]
        if (item['run'],item['candidate'],item['xlam_sha256'],item['actual'])!=(state['run_id'],state['build']['source'],state['build']['xlam_sha256'],row['status']):
            raise ValueError('Stale review '+cid)
        if item['decision']!='PASS' or row['status']=='PASS':continue
        actual=row['actual']
        if cid not in state['plan'] or row['status']!='BLOCKED' or not actual.get('assisted_ready') or not actual.get('replies') or actual.get('mapped')!=row['route']:
            raise ValueError('Automated result cannot be overridden '+cid)
        if cid=='I13-functional' and not actual.get('fresh'):raise ValueError('No fresh reopen')
        if cid.startswith('I17-') and len(actual.get('workflows',{}))!=82:raise ValueError('Missing workflow observations')
        if not item['reviewer'].strip() or not item['observed'].strip():raise ValueError('Reviewer and observations required')
        name=item['evidence']
        if not re.fullmatch(r'[a-zA-Z0-9_.-]+\.(png|pdf|zip|jpg)',name,re.I):raise ValueError('Expected local evidence filename')
        target=review.parent/name
        if target.is_symlink() or target.resolve().parent!=review.parent.resolve() or not target.is_file() or not target.stat().st_size:raise ValueError('Evidence unavailable')
        with target.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
        accepted[cid]=dict(reviewer=item['reviewer'],observed=item['observed'],evidence=name,sha256=sha)
    return dict(run=state['run_id'],build=state['build'],mode=state['mode'],decisions=accepted,
                raw={c:r['status'] for c,r in state['rows'].items()},release_approved=False,
                outstanding=[c for c,r in state['rows'].items() if r['status']!='PASS' and c not in accepted])
