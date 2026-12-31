"""Run synthetic bridge cases from the project root. Keep evidence outside source packages."""
import json
import math
import statistics
import subprocess
import sys
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

from openpyxl import load_workbook

BRIDGE = """
const fs=require('fs'),vm=require('vm'),ctx=vm.createContext({});
vm.runInContext(fs.readdirSync('src/engine').sort().map(n=>fs.readFileSync('src/engine/'+n,'utf8')).join('\\n'),ctx);
const q=JSON.parse(fs.readFileSync(0,'utf8'));
const result=ctx.bridge(JSON.stringify(q));
if(result.startsWith('!')) throw Error(result);
const sheets=Object.fromEntries(ctx.reports.map(s=>[s.name,s.rows.slice(1)]));
if(q.linked){
 const settings=JSON.stringify({mode:q.mode,options:q.options});
 JSON.parse(result).sheets.forEach(({name,width,count,charts},sheet)=>{
  if(!charts.length)return;
  const grid=ctx.bridge(JSON.stringify({op:'grid',settings,a:q.a,name,width,height:count,sheet}));
  if(grid.startsWith('!'))throw Error(grid);
  sheets[name]=JSON.parse(grid).rows.slice(1);
 });
}
console.log(JSON.stringify(sheets));
"""


def analysis_cases():
    import numpy as np
    from scipy.stats import f

    for seed in (1, 7, 42, 121, 999):
        rng = np.random.default_rng(seed)
        for chart, n in [('I-MR',1), ('Xbar-R',2), ('Xbar-S',12)]:
            x = rng.normal(100, 2, (100 if n==1 else 25, n))
            rows = [['Sequence','Batch','Measurement']]
            for i, group in enumerate(x):
                rows.extend([len(rows), i+1, v] for v in group)
            if n == 1:
                sigma = abs(np.diff(x[:,0])).mean()*math.sqrt(math.pi)/2
            elif n == 2:
                sigma = np.ptp(x,axis=1).mean()*math.sqrt(math.pi)/2
            else:
                c4 = math.sqrt(2/(n-1))*math.gamma(n/2)/math.gamma((n-1)/2)
                sigma = x.std(axis=1,ddof=1).mean()/c4
            center = x.mean()
            d = 3*sigma/math.sqrt(n)
            expected = dict(method=[chart], values=x.mean(axis=1).tolist(),
                            centers=[center]*len(x), limits=[[center-d,center+d]]*len(x))
            options = dict(order='Sequence',subgroup='Batch' if n>1 else '')
            yield f'{chart}-{seed}', dict(mode='spc',a=dict(rows=rows),options=options), expected

        for interaction in (0, 3):
            p,o,t = 10,3,3
            x = (rng.normal(size=(p,o,t)) + np.arange(p)[:,None,None]*2 +
                 np.arange(o)[None,:,None] + interaction*rng.normal(size=(p,o,1)))
            rows = [['Part','Operator','Trial','Measurement']]
            rows.extend([i+1,j+1,k+1,x[i,j,k]] for i,j,k in np.ndindex(x.shape))
            part, op, cell = x.mean((1,2)), x.mean((0,2)), x.mean(2)
            mp = o*t*part.var(ddof=1)
            mo = p*t*op.var(ddof=1)
            df, de = (p-1)*(o-1), p*o*(t-1)
            mi = t*np.square(cell-part[:,None]-op+x.mean()).sum()/df
            me = np.square(x-cell[:,:,None]).sum()/de
            prob = f.sf(mi/me,df,de)
            if prob > .05:
                mi = me = (mi*df+me*de)/(df+de)
            var = [me,max(0,(mo-mi)/(p*t)),max(0,(mi-me)/t),max(0,(mp-mi)/(o*t))]
            grr = math.sqrt(sum(var[:3]))
            expected = dict(variance=var,probability=prob,ndc=math.floor(1.41*math.sqrt(var[3])/grr),
                            study=100*grr/math.sqrt(sum(var)), tolerance=600*grr/40)
            yield f'gage-{interaction}-{seed}', dict(mode='gage',a=dict(rows=rows),options=dict(tolerance='40')), expected

        for weighted in (False, True):
            rows = [['Category','Count']]
            totals = {}
            for i in range(40):
                name = 'C'+str(i%13)
                count = int(rng.integers(1,10))
                totals[name] = totals.get(name,0)+(count if weighted else 1)
                rows.append([name,count])
            pairs = sorted(totals.items(),key=lambda item:-item[1])
            pairs = pairs[:9]+[('Other',sum(v for _,v in pairs[9:]))]
            cumulative = np.cumsum([v for _,v in pairs])/sum(totals.values())
            expected = dict(bars=[list(pair) for pair in pairs], cumulative=cumulative.tolist(),
                            vital=[True]+(cumulative[:-1]<.8).tolist())
            yield f'pareto-{weighted}-{seed}', dict(mode='pareto',a=dict(rows=rows),
                                                  options=dict(count='Count' if weighted else '')), expected


def full_cases():
    yield from analysis_cases()
    for mode in ('spc', 'dashboard'):
        for dtype, fixed, rate in [('defectives','np','p'), ('defects','c','u')]:
            for size in (10, 20, 30):
                kind = fixed if size == 10 else rate
                last = 20 if size == 30 else size
                rows = [['Count','Size','Stage'], [1,10,'A'], [3,10,'A'], [2,size,'B'], [4,last,'B']]
                options = dict(type=dtype, measure='Count', rowOrder='yes', stage='Stage')
                scales = [1]*4 if size == 10 else [r[1] for r in rows[1:]]
                expected = dict(method=[kind]*2, values=[r[0]/n for r,n in zip(rows[1:], scales)],
                                centers=[2,2,3,3] if size == 10 else [0.2]*2+[6/(size+last)]*2)
                expected['limits'] = []
                for center, row in zip(expected['centers'], rows[1:]):
                    n = row[1]
                    variance = {'np': center*(1-center/n), 'c': center,
                                'p': center*(1-center)/n, 'u': center/n}[kind]
                    width = 3*math.sqrt(variance)
                    expected['limits'].append([max(0,center-width), center+width])
                yield f'{mode}-{dtype}-{size}', dict(mode=mode,a=dict(rows=rows),options=options), expected

    for file, sheet, low, high in [('Analysis-Test','SPC',50,150), ('Capability-125','Capability',96,104),
                                    ('Capability-125','Capability',99,101)]:
        with Path(f'tests/{file}.xlsx').open('rb') as stream:
            rows = [r[:2] for r in load_workbook(stream, data_only=True)[sheet].values]
        x = [r[1] for r in rows[1:]]
        mean = statistics.mean(x)
        within = statistics.mean(abs(a-b) for a,b in zip(x,x[1:])) * math.sqrt(math.pi)/2
        margin = min(high-mean, mean-low)/3
        options = dict(order='Sequence',lsl=str(low),usl=str(high),target='100')
        for tables in (False, True):
            expected = dict(cpk=margin/within, ppk=margin/statistics.stdev(x), total=None if tables else len(x))
            if len(x)==30 and not tables:
                expected['bins'] = [8,19,2,0,0,1]
            yield f'{file}-{low}-tables-{tables}', dict(mode='capability',a=dict(rows=rows),
                                                       options=options,tablesOnly=tables), expected


def cases():
    for name, query, expected in full_cases():
        yield name, query, expected
        if query['mode'] in ('dashboard','gage','pareto','capability') and not query.get('tablesOnly'):
            yield 'quick-'+name, dict(query,quick=True), expected
            yield 'linked-'+name, dict(query,quick=True,linked=True), expected


def observe(query):
    proc = subprocess.run(['node','-e',BRIDGE],input=json.dumps(dict(op='run',**query)),
                          capture_output=True,text=True,timeout=30)
    if proc.returncode:
        raise ValueError(proc.stderr)
    sheets = json.loads(proc.stdout)
    if query['mode'] == 'gage':
        v = sheets['Variation']
        return dict(variance=[r[1] for r in v[:4]],probability=sheets['ANOVA'][2][5],
                    ndc=v[6][1],study=v[4][4],tolerance=v[4][5])
    if query['mode'] == 'pareto':
        rows = sheets['Pareto']
        if query.get('linked'):
            for r in rows:
                if r[4]:
                    r[0] = r[0].removeprefix('* ')
        return dict(bars=[r[:2] for r in rows],cumulative=[r[2] for r in rows],vital=[bool(r[4]) for r in rows])
    if query['mode'] != 'capability':
        return dict(method=[r[10] for r in sheets['Dashboard']], values=[r[5] for r in sheets['Control']],
                    centers=[r[6] for r in sheets['Control']], limits=[r[7:9] for r in sheets['Control']])
    cap = sheets['Capability'][0]
    fit = next((v for k,v in sheets.items() if k.startswith('Fit ')), None)
    if query.get('linked'):
        k = 1 + math.ceil(math.log2(len(query['a']['rows'])-1))
        pad = math.ceil(k/2)+1
        bins = [r[1] for r in fit[pad:pad+k]]
        return dict(cpk=fit[0][13], ppk=fit[1][13], total=sum(bins), bins=bins)
    bins = [r[3] for r in fit if r[3] is not None] if fit else []
    return dict(cpk=cap[5], ppk=cap[9], total=sum(bins) if fit else None, bins=bins)


def matches(actual, expected):
    if isinstance(expected, list):
        return len(actual)==len(expected) and all(matches(a,b) for a,b in zip(actual,expected))
    if isinstance(expected, float):
        return math.isclose(actual,expected,abs_tol=1e-8,rel_tol=0)
    return actual==expected


def main(path):
    results = {}
    path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(path,'x',ZIP_DEFLATED) as archive:
        for name, query, expected in cases():
            try:
                actual = observe(query)
                ok = all(matches(actual[k], v) for k,v in expected.items())
            except (ValueError, KeyError, TypeError, IndexError, subprocess.TimeoutExpired) as error:
                actual, ok = dict(error=str(error)), False
            results[name] = ok
            archive.writestr(name+'.json',json.dumps(dict(query=query,expected=expected,actual=actual,passed=ok),indent=2))
        engine = {p.name:sha256(p.read_bytes()).hexdigest() for p in Path('src/engine').glob('*.js')}
        archive.writestr('summary.json', json.dumps(dict(results=results,engine=engine,excel='PENDING'),indent=2))
    with ZipFile(path) as archive:
        if archive.testzip() or json.loads(archive.read('summary.json'))['results'] != results:
            raise ValueError('Invalid evidence archive')
    print(path, sum(results.values()), '/', len(results), 'passed')
    return int(not all(results.values()))


if __name__ == '__main__':
    sys.exit(main(Path(sys.argv[1] if len(sys.argv)>1 else 'dist/features.zip')))
