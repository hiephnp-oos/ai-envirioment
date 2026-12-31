"""Developer tool: write tests/volume_cases.json (large datasets and expected values).

Expected values are computed here with numpy/scipy, independently of src/engine.
The Windows runner reads only the JSON and needs neither package.
"""
import json, math, random
from collections import Counter
from datetime import date, timedelta
from pathlib import Path
import numpy as np
from scipy import stats as st

ROOT = Path(__file__).resolve().parents[1]
N = 125
CASES, NOT_DATA = {}, {}


def rng(key):
    return random.Random('EngTools-volume-' + key)


def plain(v):
    if isinstance(v, np.generic):
        return v.item()
    if isinstance(v, (list, tuple)):
        return [plain(x) for x in v]
    if isinstance(v, dict):
        return {k: plain(x) for k, x in v.items()}
    return v


def add(key, data, checks=(), **extra):
    case = dict(data=data, checks=list(checks), samples=extra.pop('samples', len(data) - 1))
    case.update(extra)
    CASES[key] = plain(case)


def body(rows, panel=0, r0=0, c0=0):
    """Compare a block of result rows. Row 0 is the first row under the header."""
    return [['body', panel + c0 + j, r0 + i, v] for i, row in enumerate(rows) for j, v in enumerate(row)]


def feature(key, data, rows, params='', other=None, panel=0, extra=(), **kw):
    kw.setdefault('engine', 'feature')
    add(key, data, body(rows, panel) + list(extra), params=params, other=other, **kw)


def normals(key, n=N, mean=10.0, sd=0.5, digits=3, salt=''):
    r = rng(key + salt)
    return [round(r.gauss(mean, sd), digits) for _ in range(n)]


def col(values, name='A'):
    return [[name]] + [[v] for v in values]


def table(names, *columns):
    return [list(names)] + [list(row) for row in zip(*columns)]


def ids(prefix, n=N):
    return [f'{prefix}{i:04d}' for i in range(1, n + 1)]


def shuffled(rows, seed):
    copy = list(rows)
    for i in range(len(copy) - 1, 0, -1):
        seed = seed * 16807 % 2147483647
        j = (i + 1) * seed // 2147483647
        copy[i], copy[j] = copy[j], copy[i]
    return copy


def anderson(x):
    z = np.sort((np.asarray(x) - np.mean(x)) / np.std(x, ddof=1))
    n = len(z)
    i = np.arange(1, n + 1)
    a2 = -n - np.sum((2 * i - 1) * (st.norm.logcdf(z) + st.norm.logsf(z[::-1]))) / n
    s = a2 * (1 + .75 / n + 2.25 / n ** 2)
    if s < .2:
        p = 1 - math.exp(-13.436 + 101.14 * s - 223.73 * s * s)
    elif s < .34:
        p = 1 - math.exp(-8.318 + 42.796 * s - 59.938 * s * s)
    elif s < .6:
        p = math.exp(.9177 - 4.279 * s - 1.38 * s * s)
    else:
        p = math.exp(1.2937 - 5.709 * s + .0186 * s * s)
    return float(a2), float(p)


def levenshtein(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        prev, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            prev, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, prev + (x != y))
    return row[-1]


def data_tools():
    r = rng('A')
    keys = ids('ID')
    wanted = keys[::3]
    feature('A02', col(keys), [[k] for k in wanted], other=col(wanted), extra=[['body', 0, len(wanted), None]])
    feature('A03', col(keys), [[k] for k in keys if k not in set(wanted)], params='different', other=col(wanted))
    dup = [f'{r.randrange(40):03d}' for _ in range(N)]
    seen, rows = set(), []
    for v in dup:
        rows.append([v, 'Duplicate' if v in seen else 'First'])
        seen.add(v)
    feature('A04', col(dup), rows)
    dirty = [f'  a{i}\u00a0\u00a0 b  c ' for i in range(N)]
    feature('A05', col(dirty), [[f'a{i} b c'] for i in range(N)])
    text = [f'P{i:03d}::L{i % 7}' for i in range(N)]
    feature('A06', col(text), [t.split(':') for t in text], params=':')
    nums = [round(r.uniform(1, 999), 2) for _ in range(N)]
    feature('A07', col([f'{v:.2f}'.replace('.', ',') for v in nums], 'Value'), [[v] for v in nums], params=',')
    days = [date(2024, 1, 1) + timedelta(days=i * 3) for i in range(N)]
    feature('A08', col([d.strftime('%d/%m/%Y') for d in days]), [[d.isoformat()] for d in days], params='DMY')
    groups = [f'G{i // 5:02d}' for i in range(N)]
    values = [None if i % 5 in (1, 3) else i for i in range(N)]
    last, filled = {}, []
    for g, v in zip(groups, values):
        if v is not None:
            last[g] = v
        filled.append([g, v if v is not None else last.get(g)])
    feature('A09', table('AB', groups, values), filled)
    words = [f'AA-{i}-AA' for i in range(N)]
    feature('A12', col(words), [[w.replace('A', 'B')] for w in words], params='A|B')
    short = [f'AB{i:04d}' for i in range(N)]
    pairs = sorted(([i + 2, j + 2, 1 - levenshtein(short[i].lower(), short[j].lower()) / 6]
                    for i in range(N) for j in range(i + 1, N)), key=lambda p: (-p[2], p[0], p[1]))
    feature('A13', col(short), pairs[:200], extra=[['body', 0, len(pairs) - 1, pairs[-1][0]], ['body', 0, len(pairs), None]])
    population = list(range(1, 501))
    sample = shuffled([[v, i + 2] for i, v in enumerate(population)], 121)[:100]
    feature('A14', col(population), sample, params='100|121', extra=[['body', 0, 100, None]], samples=500)
    order = r.sample(range(1, 1000), N)
    feature('A15', col(order), [[v] for v in sorted(order, reverse=True)], params='desc')
    left = [r.randint(10, 500) for _ in range(N)]
    right = [v + r.choice([0, 0, 1, 2]) for v in left]
    feature('B05', table('AB', keys, left), [[k, a, b, abs(a - b) <= 1] for k, a, b in zip(keys, left, right)],
            params='1|0', other=table('AB', keys, right))
    feature('B16', table('AB', keys, left), [[k, v] for k, v in zip(keys, left)], params='ID|Measure')


def describe(name, x):
    x = np.asarray(x, float)
    n, m, s = len(x), x.mean(), x.std(ddof=1)
    low, high = st.t.interval(.95, n - 1, loc=m, scale=s / math.sqrt(n))
    q1, med, q3 = np.percentile(x, [25, 50, 75])
    return [name, n, m, med, s, x.min(), x.max(), x.max() - x.min(), q1, q3, low, high]


def explore_tools():
    for key in ('D01', 'D03', 'D13'):
        x = normals(key)
        feature(key, col(x), [describe('A', x)])
    mixed = [None if i % 10 == 3 else 'word' if i % 25 == 7 else 0 if i % 4 == 0 else i for i in range(N)]
    for i in (5, 55, 105):
        mixed[i] = None
    errors = {f'A{i + 2}': '=NA()' for i in (5, 55, 105)}
    rest = [v for i, v in enumerate(mixed) if i not in (5, 55, 105)]
    numbers = [v for v in rest if isinstance(v, int)]
    blank = sum(v is None for v in rest)
    feature('D02', col(mixed), [['A', N, len(numbers), blank, 3, len(rest) - blank - len(numbers),
                                 len({json.dumps(v) for v in rest if v is not None})]], formulas=errors)
    x = normals('D04')
    k = 1 + math.ceil(math.log2(N))
    counts, edges = np.histogram(x, bins=k, range=(min(x), max(x)))
    feature('D04', col(x), [[(edges[i] + edges[i + 1]) / 2, counts[i], edges[i], edges[i + 1]] for i in range(k)],
            extra=[['body', 1, k, None]])
    for key in ('D05', 'D09'):
        x = normals(key)
        x[10], x[90] = 30.0, -5.0
        q1, med, q3 = np.percentile(x, [25, 50, 75])
        fence = 1.5 * (q3 - q1)
        rows = [['All', i + 2, v, q1, med, q3, bool(v < q1 - fence or v > q3 + fence)] for i, v in enumerate(x)]
        if key == 'D09':
            rows = [row + ['IQR flags'] for row in rows]
        add(key, col(x), [c for c in body(rows) if c[1] in (2, 3, 4, 5, 6)], params='', engine='feature')
    dots = [rng('D06' + str(i)).randint(1, 9) for i in range(N)]
    stack, rows = Counter(), []
    for i, v in enumerate(dots):
        stack[v] += 1
        rows.append([v, stack[v], i + 2])
    feature('D06', col(dots), rows)
    x = normals('D07')
    y = [round(2 * a + e, 3) for a, e in zip(x, normals('D07', mean=0, sd=.2, salt='e'))]
    xy = table('AB', x, y)
    for i in (4, 40):
        xy[i + 1][1] = None
    kept = [row for row in xy[1:] if row[1] is not None]
    feature('D07', xy, kept, samples=N)
    z = normals('D08', salt='z')
    columns = dict(A=x, B=y, C=z)
    feature('D08', table('ABC', x, y, z), [[a, b, N, np.corrcoef(columns[a], columns[b])[0, 1]] for a, b in (('A', 'B'), ('A', 'C'), ('B', 'C'))])
    x = normals('D10')
    feature('D10', col(x), [[*anderson(x), N]])
    x = normals('D11')
    feature('D11', col(x), [[st.norm.ppf((i + .5) / N), v] for i, v in enumerate(sorted(x))])
    x = [round(math.exp(v), 4) for v in normals('D12', mean=2, sd=.25, digits=6)]
    logs = np.log(x)
    feature('D12', col(x), [['Normal', np.mean(x), np.std(x), anderson(x)[1]],
                            ['Lognormal', logs.mean(), logs.std(), anderson(logs)[1]]])
    x = normals('D14')
    med = float(np.median(x))
    feature('D14', col(x), [[i + 2, v, med, v == med] for i, v in enumerate(x)])
    y = normals('D15')
    parts = [f'P{i % 5}' for i in range(N)]
    times = [f'T{i // 25}' for i in range(N)]
    rows = []
    for t in range(5):
        for p in range(5):
            group = [v for v, a, b in zip(y, parts, times) if a == f'P{p}' and b == f'T{t}']
            rows.append([float(np.mean(group)), max(group) - min(group), len(group)])
    add('D15', table('ABC', y, parts, times), body(rows, c0=1), params='', engine='feature')


def chart_studies():
    x = normals('E11', mean=0, sd=1)
    z, rows = 0.0, []
    for i, v in enumerate(x, 1):
        z = .2 * v + .8 * z
        w = 3 * math.sqrt(.2 / 1.8 * (1 - .8 ** (2 * i)))
        rows.append([i, z, -w, w, bool(abs(z) > w)])
    feature('E11', col(x), rows, params='0|1|0.2|3')
    x = normals('E12', mean=.3, sd=1)
    hi = lo = 0.0
    rows = []
    for i, v in enumerate(x, 1):
        hi = max(0, hi + v - .5)
        lo = min(0, lo + v + .5)
        rows.append([i, hi, lo, 5, -5, bool(hi > 5 or lo < -5)])
    feature('E12', col(x), rows, params='0|1|0.5|5')
    names = 'ABC'
    data = [normals('E14', mean=10 + j * .4, sd=.5 + j * .1, salt=str(j)) for j in range(3)]
    for key in ('E14', 'E20'):
        rows = []
        for name, x in zip(names, data):
            mr = float(np.mean(np.abs(np.diff(x))))
            within = mr * math.sqrt(math.pi) / 2
            m, s = float(np.mean(x)), float(np.std(x, ddof=1))
            rows.append([name, N, m, s, mr, within, min(13 - m, m - 7) / (3 * within), min(13 - m, m - 7) / (3 * s),
                         sum(v < 7 or v > 13 for v in x), 'Cpk/Ppk'])
        if key == 'E20':
            rows.sort(key=lambda row: row[6])
        feature(key, table(names, *data), rows, params='7:13|7:13|7:13')
    x = [round(math.exp(2 + .2 * st.norm.ppf((i + .5) / 150)), 10) for i in range(150)]
    logs = np.log(x)
    m, s = logs.mean(), logs.std()
    low, mid, high = (math.exp(m + s * st.norm.ppf(p)) for p in (.00135, .5, .99865))
    add('E17', col(x), body([[m, s]]) + body([[low, mid, high, (mid - 3) / (mid - low), (20 - mid) / (high - mid),
        1e6 * sum(v < 3 or v > 20 for v in x) / len(x)]], c0=3), params='3:20', engine='feature')


def msa_data(key, parts=10, operators=3, trials=5):
    r = rng(key)
    rows = [['Part', 'Operator', 'Trial', 'Measurement']]
    for p in range(1, parts + 1):
        for o in range(1, operators + 1):
            for t in range(1, trials + 1):
                rows.append([p, o, t, round(10 + p * .8 + o * .15 + r.gauss(0, .2), 3)])
    return rows


def crossed(rows):
    """Balanced crossed ANOVA, AIAG pooling rule at alpha 0.05."""
    data = rows[1:]
    parts, ops = sorted({r[0] for r in data}), sorted({r[1] for r in data})
    p, o, t = len(parts), len(ops), len(data) // (len(parts) * len(ops))
    cube = np.array([[[r[3] for r in data if r[0] == a and r[1] == b] for b in ops] for a in parts], float)
    mean = cube.mean()
    ssp = o * t * np.sum((cube.mean((1, 2)) - mean) ** 2)
    sso = p * t * np.sum((cube.mean((0, 2)) - mean) ** 2)
    ssi = max(0, t * np.sum((cube.mean(2) - mean) ** 2) - ssp - sso)
    sse = np.sum((cube - cube.mean(2, keepdims=True)) ** 2)
    msp, mso, msi = ssp / (p - 1), sso / (o - 1), ssi / ((p - 1) * (o - 1))
    mse = sse / (p * o * (t - 1))
    pooled = st.f.sf(msi / mse, (p - 1) * (o - 1), p * o * (t - 1)) > .05
    if pooled:
        mse = msi = (ssi + sse) / ((p - 1) * (o - 1) + p * o * (t - 1))
    ev, av = mse, max(0, (mso - msi) / (p * t))
    inter, pv = max(0, (msi - mse) / t), max(0, (msp - msi) / (o * t))
    grr = ev + av + inter
    ndc = math.floor(1.41 * math.sqrt(pv / grr))
    return [ev, av, inter, pv, grr, grr + pv, ndc]


def msa_tools():
    for key in ('F03', 'F16'):
        rows = msa_data(key)
        checks = [['at', i, 1, v] for i, v in enumerate(crossed(rows), 2)]
        add(key, rows, checks, params='', samples=150)
    d2 = {3: 1.693, 5: 2.326}
    rows = msa_data('F04')
    data = rows[1:]
    cells = {}
    for p, o, t, v in data:
        cells.setdefault((o, p), []).append(v)
    ev = np.mean([max(c) - min(c) for c in cells.values()]) / d2[5]
    means = [np.mean([r[3] for r in data if r[1] == o]) for o in (1, 2, 3)]
    av2 = ((max(means) - min(means)) / d2[3]) ** 2 - ev * ev / 50
    feature('F04', rows, [[ev, math.sqrt(max(0, av2)), av2, math.sqrt(ev * ev + max(0, av2))]], samples=150, tolerance=1e-3)
    nested = [[p if o == 1 else p + 100 * o, o, t, v] for p, o, t, v in data]
    rows = [rows[0]] + nested
    by_op = {o: [r for r in nested if r[1] == o] for o in (1, 2, 3)}
    grand = np.mean([r[3] for r in nested])
    residual = within = between = 0
    for group in by_op.values():
        om = np.mean([r[3] for r in group])
        between += 10 * 5 * (om - grand) ** 2
        for part in sorted({r[0] for r in group}):
            c = [r[3] for r in group if r[0] == part]
            within += 5 * (np.mean(c) - om) ** 2
            residual += 4 * np.var(c, ddof=1)
    mse, msp, mso = residual / (3 * 10 * 4), within / (3 * 9), between / 2
    feature('F12', rows, [[mse, (msp - mse) / 5, (mso - msp) / 50, msp, mso]], samples=150)
    r = rng('F05')
    ratings = [['Part', 'Operator', 'Trial', 'Assessed', 'Reference']]
    for p in range(1, 51):
        ref = int(p % 3 != 0)
        for o in 'ABC':
            for t in (1, 2):
                ratings.append([p, o, t, ref if r.random() > .08 else 1 - ref, ref])
    rows = []
    for o in 'ABC':
        mine = [x for x in ratings[1:] if x[1] == o]
        parts = [[x for x in mine if x[0] == p] for p in range(1, 51)]
        bad = sum(x[4] == 0 for x in mine)
        good = len(mine) - bad
        fa = sum(x[4] == 0 and x[3] for x in mine)
        fr = sum(x[4] == 1 and not x[3] for x in mine)
        rows.append([o, 50, sum(len({x[3] for x in g}) == 1 for g in parts), sum(all(x[3] == x[4] for x in g) for g in parts),
                     fa, bad, fr, good, fa / bad, fr / good])
    for key in ('F05', 'F06'):
        feature(key, ratings, rows, samples=300)
    a = [rng('F07' + str(i)).randint(1, 3) for i in range(N)]
    b = [v if i % 7 else v % 3 + 1 for i, v in enumerate(a)]
    po = np.mean([x == y for x, y in zip(a, b)])
    pe = sum(a.count(k) * b.count(k) for k in (1, 2, 3)) / N ** 2
    feature('F07', table('AB', a, b), [[po, pe, (po - pe) / (1 - pe)]])
    order = list(range(1, N + 1))
    feature('F02', col(order), [[v, i + 2] for v, i in ((r[0], r[1]) for r in shuffled([[v, v - 1] for v in order], 42))], params='42')
    for key in ('F08', 'F11'):
        x = normals(key, mean=10.03, sd=.05, digits=4)
        m, s = np.mean(x), np.std(x, ddof=1)
        if key == 'F08':
            low, high = st.t.interval(.95, N - 1, loc=m, scale=s / math.sqrt(N))
            feature(key, col(x), [[m - 10, s, N, low - 10, high - 10]], params='10')
        else:
            feature(key, col(x), [[m - 10, .2 / (6 * s), (.1 - abs(m - 10)) / (3 * s), .2, 6]], params='10|1')
    ref = [round(2 + i * .1, 3) for i in range(N)]
    meas = [round(v * 1.02 + .1 + e, 4) for v, e in zip(ref, normals('F09', mean=0, sd=.05, digits=4))]
    fit = st.linregress(ref, np.subtract(meas, ref))
    feature('F09', table('AB', ref, meas), [[fit.slope, fit.intercept]])
    keys = list(range(1, N + 1))
    a = normals('F13', mean=50, sd=5)
    b = [round(v + .2 + e, 3) for v, e in zip(a, normals('F13', mean=0, sd=.4, salt='e'))]
    delta = np.subtract(b, a)
    bias, s = delta.mean(), delta.std(ddof=1)
    for key in ('F13', 'F14'):
        feature(key, table('ABC', keys, a, b), [[bias, s, bias - 1.96 * s, bias + 1.96 * s]])
    sxx, syy = np.var(a, ddof=1), np.var(b, ddof=1)
    sxy = np.cov(a, b)[0, 1]
    slope = (syy - sxx + math.sqrt((syy - sxx) ** 2 + 4 * sxy * sxy)) / (2 * sxy)
    feature('F15', table('ABC', keys, a, b), [[slope, np.mean(b) - slope * np.mean(a)]], params='1')


def inference_tools():
    x = normals('G02')
    t = st.ttest_1samp(x, 9.9)
    ci = t.confidence_interval()
    feature('G02', col(x), [[np.mean(x) - 9.9, t.statistic, N - 1, t.pvalue, ci.low - 9.9, ci.high - 9.9]], params='9.9')
    x, y = normals('G03'), normals('G03', mean=10.2, sd=.7, salt='y')
    t = st.ttest_ind(x, y, equal_var=False)
    ci = t.confidence_interval()
    welch = [np.mean(x) - np.mean(y), t.statistic, t.df, t.pvalue, ci.low, ci.high]
    feature('G03', table('AB', x, y), [welch])
    for key in ('G04', 'H06', 'G01'):
        x = normals('G04')
        y = [round(v + e, 3) for v, e in zip(x, normals('G04', mean=.1, sd=.3, salt='e'))]
        t = st.ttest_rel(y, x)
        ci = t.confidence_interval()
        paired = [np.mean(np.subtract(y, x)), t.statistic, N - 1, t.pvalue, ci.low, ci.high, N]
        if key == 'G01':
            add(key, table('AB', x, y), body([paired]), params='paired')
        else:
            feature(key, table('AB', x, y), [paired])
    z = st.norm.ppf(.975)

    def wilson(k, n):
        d, p = 1 + z * z / n, k / n
        b = (p + z * z / (2 * n)) / d
        w = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
        return b - w, b + w

    exact = st.binomtest(48, 150, .25)
    feature('G05', table('AB', [48], [150]), [[48 / 150, exact.pvalue, *wilson(48, 150)]], params='0.25', samples=150)
    k, m, l, n2 = 30, 130, 52, 140
    pooled, d = (k + l) / (m + n2), k / m - l / n2
    se = math.sqrt(pooled * (1 - pooled) * (1 / m + 1 / n2))
    feature('G06', table('AB', [k, l], [m, n2]), [[d, d / se, 2 * st.norm.cdf(-abs(d / se))]], samples=m + n2)
    matrix = [[42, 23], [31, 45]]
    chi = st.chi2_contingency(matrix, correction=False)
    feature('G07', table('AB', [42, 31], [23, 45]), [[chi.statistic, chi.pvalue, chi.expected_freq.min()]], samples=141)
    fisher = st.fisher_exact(matrix).pvalue
    feature('G08', table('AB', [42, 31], [23, 45]), [[chi.statistic, fisher, chi.expected_freq.min()]], samples=141)
    x, y = normals('G09'), normals('G09', sd=.65, salt='y')
    f = np.var(x, ddof=1) / np.var(y, ddof=1)
    feature('G09', table('AB', x, y), [[f, N - 1, N - 1, 2 * min(st.f.sf(f, N - 1, N - 1), st.f.cdf(f, N - 1, N - 1))]])
    level = ['ABC'[i % 3] for i in range(126)]
    y = [round(v + {'A': 0, 'B': .2, 'C': .5}[g], 3) for v, g in zip(normals('G10', n=126), level)]
    groups = [[v for v, g in zip(y, level) if g == k] for k in 'ABC']
    between = sum(len(g) * (np.mean(g) - np.mean(y)) ** 2 for g in groups)
    total = np.sum((np.array(y) - np.mean(y)) ** 2)
    one = st.f_oneway(*groups)
    feature('G10', table('AB', y, level), [['A', between, 2, one.statistic, one.pvalue], ['Residual', total - between, 123], ['Total', total, 125]])
    A = [i % 3 for i in range(126)]
    B = [(i // 3) % 3 for i in range(126)]
    y = [round(v + a * .3 + b * .2, 3) for v, a, b in zip(normals('G11', n=126), A, B)]
    cube = np.array([[[v for v, a, b in zip(y, A, B) if a == i and b == j] for j in range(3)] for i in range(3)])
    mean, r = cube.mean(), cube.shape[2]
    ssa = 3 * r * np.sum((cube.mean((1, 2)) - mean) ** 2)
    ssb = 3 * r * np.sum((cube.mean((0, 2)) - mean) ** 2)
    sse = np.sum((cube - cube.mean(2, keepdims=True)) ** 2)
    total = np.sum((cube - mean) ** 2)
    ssab, df = total - ssa - ssb - sse, 126 - 9
    line = lambda name, ss, d: [name, ss, d, ss / d / (sse / df), st.f.sf(ss / d / (sse / df), d, df)]
    feature('G11', table('ABC', y, A, B), [line('A', ssa, 2), line('B', ssb, 2), line('Interaction', ssab, 4), ['Residual', sse, df], ['Total', total, 125]])
    x, y = normals('G12'), normals('G12', mean=10.3, salt='y')
    u = st.mannwhitneyu(x, y, use_continuity=True, method='asymptotic')
    feature('G12', table('AB', x, y), [[u.statistic, u.pvalue]])
    x = normals('G13', sd=2)
    y = [round(3 + 1.5 * a + e, 3) for a, e in zip(x, normals('G13', mean=0, sd=.8, salt='e'))]
    fit = st.linregress(x, y)
    feature('G13', table('AB', x, y), [[fit.slope, fit.intercept, fit.rvalue, N, fit.rvalue ** 2]])
    a, b = normals('G14', sd=2), normals('G14', mean=5, sd=1, salt='b')
    y = [round(1 + 2 * p + 3 * q + e, 3) for p, q, e in zip(a, b, normals('G14', mean=0, sd=.5, salt='e'))]
    coef = np.linalg.lstsq(np.column_stack([np.ones(N), a, b]), y, rcond=None)[0]
    feature('G14', table('ABC', a, b, y), [['Intercept', coef[0], 3], ['A', coef[1], 3], ['B', coef[2], 3]])
    feature('G16', col(list(range(N))), [], params='3|16|121', extra=[['design', 3, 16]], samples=128)


def quality_tools():
    r = rng('H')
    parent = [r.choice(['Press', 'Weld', 'Paint']) for _ in range(N)]
    child = [r.choice(['Crack', 'Dent', 'Scratch', 'Burr']) for _ in range(N)]
    count = [r.randint(1, 9) for _ in range(N)]

    def grouped(keys, values):
        totals = {}
        for k, v in zip(keys, values):
            totals[k] = totals.get(k, 0) + v
        return totals

    sub = grouped([c for p, c in zip(parent, child) if p == 'Press'], [n for p, n in zip(parent, count) if p == 'Press'])
    feature('H02', table('ABC', parent, child, count), [[k, v, v] for k, v in sorted(sub.items(), key=lambda kv: -kv[1])], params='Press')
    weight = {'Crack': 8, 'Dent': 3, 'Scratch': 1, 'Burr': 2}
    impact = grouped(child, [n * weight[c] for n, c in zip(count, child)])
    freq = grouped(child, count)
    total, run, rows = sum(impact.values()), 0, []
    for k, v in sorted(impact.items(), key=lambda kv: -kv[1]):
        run += v
        rows.append([k, v, freq[k], None, run / total])
    feature('H03', table('ABC', child, count, [weight[c] for c in child]), rows)
    exposure = [r.randint(50, 200) for _ in range(N)]
    exp = grouped(parent, exposure)
    bad = grouped(parent, count)
    feature('H05', table('ABC', parent, count, exposure),
            [[k, bad[k] / exp[k], bad[k], exp[k]] for k in sorted(exp, key=lambda k: -bad[k] / exp[k])])
    pair = [p + '|' + c for p, c in zip(parent, child)]
    cells, ex = grouped(pair, count), grouped(pair, exposure)
    ordered = sorted(cells, key=lambda k: -cells[k] / ex[k])
    add('H07', table('ABCD', parent, child, count, exposure),
        body([[cells[k] / ex[k], cells[k], ex[k]] for k in ordered], c0=1), params='', engine='feature')
    days = [(date(2025, 1, 1) + timedelta(days=i % 25)).isoformat() for i in range(N)]
    bad, exp = grouped(days, count), grouped(days, exposure)
    feature('H08', table('ABC', days, count, exposure), [[k, bad[k] / exp[k], bad[k], exp[k]] for k in sorted(exp)])
    plan = [['TRAIN v1'], [5000], [125], [3], [4], [125], [4]]
    feature('H10', table('ABCDEFG', *plan), [['TRAIN v1', 'Reject', 4, 125, 3, 4, 'units', 125, 5000]], samples=125)
    place = [r.choice('XYZW') for _ in range(N)]
    totals = Counter(place)
    feature('H11', col(place), [[k, v] for k, v in sorted(totals.items(), key=lambda kv: (-kv[1], place.index(kv[0])))])
    good = [int(r.random() > .2) for _ in range(N)]
    verify = [None if i % 20 == 0 else int(r.random() > .15) for i in range(N)]
    pairs = [(g, v) for g, v in zip(good, verify) if v is not None]
    feature('H12', table('ABC', list(range(1, N + 1)), good, verify),
            [[sum(g and not v for g, v in pairs), sum(not v for g, v in pairs), sum(not g and v for g, v in pairs),
              sum(v for g, v in pairs), N - len(pairs)]])


def spc_tools():
    seq = list(range(1, N + 1))
    base = normals('spc')
    plain_rows = table(['Sequence', 'Measurement'], seq, base)
    for key in ('E01', 'E07', 'E08'):
        add(key, plain_rows, [['at', 2, 5, base[0]], ['at', N + 1, 5, base[-1]], ['charts']])
    add('E10', table(['Sequence', 'Measurement', 'Stage'], seq, base, ['A' if i < 63 else 'B' for i in range(N)]),
        [['at', 2, 5, base[0]], ['charts']], params=json.dumps(dict(stage='Stage', order='Sequence')))
    add('E09', plain_rows, [['at', N + 2, 5, 42], ['charts']], setup='baseline', samples=N)
    add('E02', col(base, 'Measurement'), [['addr', 'B38', base[0]], ['addr', f'B{37 + N}', base[-1]],
        ['addr', 'F39', abs(base[1] - base[0])], ['formula', 'B38']])
    sub = [normals('E03', n=5, salt=str(i)) for i in range(N)]
    add('E03', [[f'X{i}' for i in range(1, 6)]] + sub, [['addr', 'B38', np.mean(sub[0])], ['addr', f'B{37 + N}', np.mean(sub[-1])],
        ['formula', 'B38']], samples=N * 5)
    add('F10', col(base, 'Measurement'), [['addr', 'B38', base[0]], ['addr', f'B{37 + N}', base[-1]],
        ['addr', 'G3', np.mean(base[:20])], ['formula', 'B38']])
    for size in (30, 100, 101):
        add(f'F10-{size}', col(base[:size], 'Measurement'), [['addr', 'B38', base[0]], ['addr', f'B{37 + size}', base[size - 1]],
            ['addr', 'G3', np.mean(base[:20])], ['formula', 'B38']], tool='F10')
    add('E04', table(['Sequence', 'Measurement', 'Batch'], range(N), [1 + i % 5 for i in range(N)], [i // 5 for i in range(N)]),
        [['at', 2, 5, 3], ['charts']], params=json.dumps(dict(chart='Xbar-S', subgroup='Batch', order='Sequence')))
    add('E05', table(['Sample', 'Defectives', 'Inspected'], seq, [45] * N, [50] * N), [['at', 2, 6, .9], ['at', 2, 8, 1], ['charts']],
        params=json.dumps(dict(order='Sample', type='defectives', chart='p', measure='Defectives', size='Inspected')))
    size = [1 + 2 * (i % 2) for i in range(N)]
    add('E06', table(['Sequence', 'Measurement', 'Size'], seq, [2 * s for s in size], size), [['at', 2, 6, 2], ['charts']],
        params=json.dumps(dict(order='Sequence', type='defects', chart='u')))
    for key in ('E13', 'E15', 'E16', 'E18', 'E19', 'E21', 'E22', 'E23'):
        x = normals(key, sd=1.6)
        x[7], x[70] = 17.5, 2.5
        if key == 'E16':
            data = table(['Sequence', 'Measurement', 'USL'], seq, x, [16] * N)
        else:
            data = table(['Sequence', 'Measurement', 'LSL', 'USL', 'Target'], seq, x, [4] * N, [16] * N, [10] * N)
        m, s = float(np.mean(x)), float(np.std(x, ddof=1))
        within = float(np.mean(np.abs(np.diff(x)))) * math.sqrt(math.pi) / 2
        checks = [['at', 10, 10, m], ['formula_at', 10, 10], ['at', 22, 10, sum(v > 16 or (key != 'E16' and v < 4) for v in x)], ['charts']]
        if key != 'E16':
            checks += [['at', 3, 0, min(m - 4, 16 - m) / (3 * within)], ['at', 3, 3, min(m - 4, 16 - m) / (3 * s)]]
        add(key, data, checks)
    cats = [f'Defect {c}' for c in 'ABCDEFGH']
    counts = [52, 31, 18, 11, 6, 4, 2, 1]
    labels = [c for c, n in zip(cats, counts) for _ in range(n)]
    rng('H01').shuffle(labels)
    total = len(labels)
    add('H01', col(labels, 'Category'), [['at', 2, 15, 52 / total], ['at', 3, 15, 83 / total], ['charts']])
    for key in ('H09', 'I12', 'I19'):
        x = normals(key)
        checks = [['addr', 'H2', np.mean(x)], ['formula', 'H2']]
        add(key, table(['Sequence', 'Measurement'], seq, x), checks, setup='refresh' if key == 'I19' else None)
    causes = [[['People', 'Machine', 'Material', 'Method', 'Measurement', 'Environment'][i % 6], f'Cause {i + 1}', 'Suspected', 'Check'] for i in range(60)]
    add('H04', [['6M', 'Cause', 'Status', 'Evidence or reason']] + causes, [['shapes']])


def workbook_tools():
    keys = ids('ID')
    values = [rng('B').randint(1, 999) + i for i in range(N)]
    base = table(['ID', 'Value'], keys, values)
    half = N // 2
    changed = [v + (1 if i % 10 == 0 else 0) for i, v in enumerate(values)]
    other = table(['ID', 'Value'], keys[5:] + ids('NEW', 5), changed[5:] + [1, 2, 3, 4, 5])
    total = sum(1 for i in range(5, N) if i % 10 == 0)
    add('B02', table(['ID', 'Value'], keys, values), [['at', 1, 3, 'ID'], ['combined', 250]],
        other=table(['ID', 'Value'], ids('L'), values), samples=250)
    split_keys = [f'K{i % 5}' for i in range(N)]
    split = table(['ID', 'Value'], split_keys, values)
    checks = []
    for j in range(5):
        mine = [v for k, v in zip(split_keys, values) if k == f'K{j}']
        checks += body([[f'K{j}', v] for v in mine], panel=4 * j) + [['body', 4 * j, len(mine), None]]
    add('B03', split, checks, engine='run:split')
    for key in ('B04', 'B12'):
        after = [v + (1 if i % 10 == 0 else 0) for i, v in enumerate(values)]
        after_table = table(['ID', 'Value'], keys, after)
        moved = [(k, a, b) for k, a, b in zip(keys, values, after) if a != b]
        checks = [c for i, (k, a, b) in enumerate(moved) for c in (['body', 2, i, a], ['body', 3, i, b])]
        add(key, base, checks + [['body', 2, len(moved), None]], other=after_table, engine='run:compare')
    lookup = table(['ID', 'Lot'], keys[::2], [f'L{i}' for i in range(len(keys[::2]))])
    lots = dict(lookup[1:])
    add('B06', base, body([[v, lots.get(k)] for k, v in base[1:]], c0=2), other=lookup, engine='run:merge')
    add('B07', base, [['rows', N]], other=None, engine='run:stack')
    add('B08', base, [['alias', 'QAA']], params='QA', setup='data_property')
    add('B09', base, [['reply', f'S{i:02d}'] for i in (1, 30, 60)], setup='sheets60', samples=60)
    add('B10', base, [['files', 'pdf', 2]], other=base, samples=2 * N)
    add('B11', base, [['csv']])
    add('B13', base, [['formulas_kept', 'C', 2, N + 1]], formulas={f'C{i}': f'=B{i}*2' for i in range(2, N + 2)}, headers={'C1': 'Twice'})
    add('B01', base, [['combined_files', 2 * N]], files={'one.csv': base, 'two.csv': table(['Value', 'ID'], values, ids('T'))}, samples=2 * N)
    add('B15', base, [['converted', N]], files={'one.csv': base}, setup='choose_folder')
    add('I13', base, [['files', 'xlsx', 1]], setup='data_property')
    add('I14', table(['Sequence', 'Measurement'], range(1, N + 1), normals('I14')), [['files', 'pdf', 1]])
    add('I09', base, [['reply', 'A!'], ['reply', f'{N + 1} x 2']])
    add('I10', base, [['reply', 'A!'], ['reply', f'{N + 1} x 2']])
    weekly = [['Part ID', 'Lot', 'Measurement', 'Machine', 'Supplier', 'Unit', 'Sequence']]
    weekly += [[f'{i:05d}', f'L{i % 2}', v, 'A', 'S0', 'uH', i] for i, v in enumerate(normals('I03', digits=6))]
    add('I03', [['Part ID', 'Lot', 'Measurement'], ['P1', 'X', 1], ['P2', 'X', 2]], [['rows_at_least', N]],
        params='{"steps":"folder|combine|preset"}', files={'one.csv': weekly}, setup='preset', samples=N)
    add('I04', [['Part ID', 'Lot', 'Measurement'], ['P1', 'X', 1], ['P2', 'X', 2]], [['rows_at_least', 2 * N]],
        params='{"steps":"folder|combine|preset"}', files={'one.csv': weekly, 'bad.csv': [['Bad', 'Bad'], [1, 2]], 'three.csv': weekly},
        setup='preset', samples=2 * N)


def audit_tools():
    a = list(range(1, N + 1))
    traps = (30, 60, 90)

    def sheet(formula='=A{0}+A{0}', overrides=()):
        formulas = {f'B{i}': formula.format(i) for i in range(2, N + 2)}
        formulas.update(overrides)
        return dict(data=table('XY', a, [None] * N), formulas=formulas)

    def hits(key, kwargs, expected, **extra):
        add(key, checks=[['hits', expected]] + extra.pop('more', []), **kwargs, **extra)

    at = [f'$B${i}' for i in traps]
    hits('C01', sheet(overrides={f'B{i}': f'=A{i}*A{i}' for i in traps}), at)
    constants = sheet()
    for i in traps:
        del constants['formulas'][f'B{i}']
        constants['data'][i - 1][1] = 7
    hits('C02', constants, at)
    missing = sheet()
    for i in traps:
        del missing['formulas'][f'B{i}']
    hits('C03', missing, at)
    every = [f'${c}${i}' for i in range(1, N + 2) for c in 'AB']
    hits('C04', sheet(), every)
    hits('C05', sheet(overrides={f'B{i}': '=NA()' for i in traps}), at)
    external = sheet(overrides={f'B{i}': "='[rates.xlsx]Rates'!$A$1" for i in traps})
    hits('C06', external, at, setup='dependency')
    hidden = sheet()
    add('C07', checks=[['hidden_hits', [f'${c}${i}' for i in traps for c in 'AB']]], hide_rows=list(traps), **hidden)
    hits('C08', sheet(overrides={f'B{i}': f'=A{i}*1.25' for i in traps}), at)
    add('C09', checks=[['frozen', 'B', 2, N + 1, [2 * v for v in a]]], **sheet())
    add('C10', checks=[['formulas_abs', 'B', 2, N + 1]], **sheet())
    add('C11', checks=[['at', 2, 1, '$A$2']], **sheet())
    report = sheet(overrides={'B60': '=NA()', 'B90': '=A90*1.25'})
    del report['formulas']['B30']
    add('C12', checks=[['contains_hits', ['$B$30', '$B$60', '$B$90']]], **report)
    add('A16', table('XY', a, [20 if i % 25 == 0 else 5 for i in a]),
        [['invalid', [f'$B${i + 1}' for i in a if i % 25 == 0]]], setup='validation')
    mixed = col(a, 'Test')
    errs = {f'A{i}': '=1/0' for i in (10, 50, 100)}
    add('A01', mixed, [['selection', ['$A$10', '$A$50', '$A$100']]], formulas=errs)
    odd = [i for i in range(2, N + 2) if i % 2 == 0]
    add('A11', mixed, [['selection_count', len(odd)]], hide_rows=[i for i in range(2, N + 2) if i % 2], select=f'A2:A{N + 1}')
    blocks = list(range(2, N + 1, 4))
    merged = [['ID', 'Amount']] + [[None, None] for _ in range(4 * len(blocks))]
    add('A10', merged, [['unmerged', [[i, f'M{i}'] for i in blocks]]], setup='merge', blocks=blocks, samples=len(merged) - 1)


def productivity_tools():
    keys = ids('P')
    qty = [1 + i % 9 for i in range(N)]
    price = [3 + i % 7 for i in range(N)]
    grid = table(['ID', 'Qty', 'Price'], keys, qty, price)

    def prod(key, data, checks, task, **extra):
        add(key, data, checks, engine='prod:' + task, **extra)

    prod('A17', grid, [['block', 1, 1, grid], ['bold', 'A1']], 'J01')
    prod('A18', col(ids('P', 100), 'ID')[1:], [['shape_count', 100]], 'skip', setup='images', samples=100, select='A1:A100')
    two = table(['A', 'B', 'C'], keys, qty, price)
    prod('A19', two, [['column', 'A', 1, [r[0] for r in two] + [r[2] for r in two]]], 'skip', select=f'A1:A{N + 1},C1:C{N + 1}')
    prod('A20', grid, [['block', 1, 1, [list(c) for c in zip(*grid)]]], 'J06')
    spaced = []
    for t, row in enumerate(grid):
        spaced.append(row)
        if t and t % 2 == 0:
            spaced.append([None] * 3)
    prod('A21', grid, [['block', 1, 1, spaced]], 'J07')
    prod('A22', col(keys)[1:], [['block', 1, 1, [[f'P-{i:03d}', k] for i, k in enumerate(keys, 1)]]], 'J11', samples=N)
    left = [f'L{i}' for i in range(25)]
    right = ['R1', 'R2', 'R3', 'R4', 'R5'] + [None] * 20
    product = [[x, y] for x in left for y in right[:5]]
    prod('A23', [list(r) for r in zip(left, right)], [['block', 1, 1, product]], 'J12', samples=125)
    prod('A24', grid, [['comments', 3 * (N + 1)]], 'skip')
    mm = [[round(25.4 * i, 1)] for i in range(1, N + 1)]
    prod('A25', mm, [['block', 1, 1, [[i] for i in range(1, N + 1)]]], 'J22', samples=N)
    starts = [date(2024, 1, 1) + timedelta(days=i) for i in range(N)]
    serial = lambda d: (d - date(1899, 12, 30)).days
    spans = [[serial(d), serial(d + timedelta(days=13))] for d in starts]
    prod('A26', spans, [['block', 1, 1, [[10]] * N]], 'J27', samples=N)
    options = dict(mode='integer', min=1, max=N, count=N, unique=True, sort='asc', seed=12345)
    prod('A27', [['seed'], ['seed']], [['block', 1, 1, [[i] for i in range(1, N + 1)]], ['no_formula']], 'skip',
         params='J29|' + json.dumps(options), samples=N)
    prod('B17', grid, [['page', f'$A$1:$C${N + 1}']], 'skip')
    prod('B18', grid, [['links', N + 1]], 'skip')
    prod('B19', grid, [['inventory', N]], 'skip', setup='many_files', samples=N)
    prod('C13', grid, [['broken_names', N]], 'skip', setup='names', samples=N)
    prod('C14', grid, [['product_column', 'D', 2, N + 1]], 'skip')
    prod('D16', grid, [['charts_sized', 2]], 'skip', setup='charts')


for builder in (data_tools, explore_tools, chart_studies, msa_tools, inference_tools, quality_tools, spc_tools,
                workbook_tools, audit_tools, productivity_tools):
    builder()

for keys, reason in (
        ('B14', 'Sheet navigation only, no dataset'), ('E', ''), ('F01', 'Design size comes from settings (90 runs)'),
        ('G15', 'Input is the sample-size parameters, no dataset'), ('I01 I02', 'Preset storage, no measured dataset'),
        ('I05 I06 I07 I08', 'Tool finder, favorites and shortcuts'), ('I11', 'Undo safety, covered by the functional case'),
        ('I15 I16 I17 I18 I20', 'Settings, log, help, language and history')):
    for key in keys.split():
        if reason:
            NOT_DATA[key] = reason

if __name__ == '__main__':
    (ROOT / 'tests/volume_cases.json').write_text(
        json.dumps(dict(cases=dict(sorted(CASES.items())), not_applicable=NOT_DATA), separators=(',', ':')), encoding='utf-8')
    print(len(CASES), 'cases,', len(NOT_DATA), 'not applicable')
