"""Run the large-dataset cases in Excel: Run-EngTools-Tests.cmd volume [ID ...]"""
import csv, json, math, os, shutil, sys, tempfile, time, traceback, uuid, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
XLAM = ROOT / 'dist' / 'EngTools.xlam'
from excel_worker import write_grid


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def close(got, want, tol):
    if isinstance(want, (int, float)) and not isinstance(want, bool):
        return isinstance(got, (int, float)) and math.isclose(got, want, rel_tol=tol, abs_tol=1e-8)
    if want is None:
        return got is None or got == ''
    return got == want


def grid_of(value):
    return value if isinstance(value, tuple) else ((value,),)


def column(sheet, col, first, count):
    return [r[0] for r in grid_of(sheet.Range(sheet.Cells(first, col), sheet.Cells(first + count - 1, col)).Value2)]


def address_column(sheet):
    last = sheet.UsedRange.Column + sheet.UsedRange.Columns.Count
    for j in range(1, last):
        if sheet.Cells(1, j).Value2 == 'Address' and sheet.Cells(1, j + 1).Value2 == 'Review':
            return j
    raise AssertionError('Audit header not found')


def audit_rows(sheet):
    j = address_column(sheet)
    last = sheet.UsedRange.Row + sheet.UsedRange.Rows.Count
    values = grid_of(sheet.Range(sheet.Cells(2, j), sheet.Cells(last, j + 1)).Value2)
    return [(a, str(b)) for a, b in values if a and str(a).startswith('$')]


def setup(app, case, wb, s, root, data):
    kind = case.get('setup')
    source = root / 'Input'
    if case.get('files') or kind in ('images', 'many_files', 'choose_folder'):
        source.mkdir()
    for name, rows in case.get('files', {}).items():
        with (source / name).open('w', encoding='utf-8-sig', newline='') as stream:
            csv.writer(stream).writerows(rows)
    if kind == 'images':
        for row in data:
            shutil.copyfile(ROOT / 'src/ribbon/v2/PNG32/A18.png', source / (row[0] + '.png'))
    if kind == 'many_files':
        for i in range(case['samples']):
            (source / f'f{i:04d}.csv').write_bytes(b'ID,Value\nX,2')
    if kind == 'preset':
        (root / 'Presets').mkdir()
        (root / 'Presets/P_Weekly.json').write_text(json.dumps(dict(version=1, mode='inspect', name='Weekly', options={})), encoding='utf-8')
    if kind == 'dependency':
        other = app.Workbooks.Add(-4167)
        other.Worksheets(1).Name = 'Rates'
        other.Worksheets(1).Range('A1').Value2 = 25
        other.SaveAs(str(root / 'rates.xlsx'), 51)
        return other
    return None


def prepare(app, run, case, wb, s, token):
    data, kind = case['data'], case.get('setup')
    area = write_grid(s, data)
    for address, value in case.get('headers', {}).items():
        s.Range(address).Value2 = value
    formulas = case.get('formulas', {})
    for address, formula in formulas.items():
        s.Range(address).NumberFormat = 'General'
        s.Range(address).Formula = formula
    width = len(data[0]) + (1 if case.get('headers') else 0)
    area = s.Range(s.Cells(1, 1), s.Cells(len(data), width))
    if kind == 'validation':
        target = s.Range(f'B2:B{len(data)}')
        target.NumberFormat = 'General'
        target.Validation.Add(1, 1, 1, 1, 10)
    if kind == 'merge':
        for i in case['blocks']:
            s.Cells(i, 1).Value2 = f'M{i}'
            s.Range(f'A{i}:B{i + 1}').Merge()
    for row in case.get('hide_rows', []):
        s.Rows(row).Hidden = True
    if kind in ('data_property', 'refresh'):
        for name, value in (('Data', area.Address), ('Run', 'Synthetic'), ('Mode', 'dashboard')):
            s.CustomProperties.Add('EngTools1' + name, value)
        if kind == 'refresh':
            s.CustomProperties.Add('EngTools1Schema', '8:Sequence11:Measurement')
    if kind == 'sheets60':
        for i in range(60, 0, -1):
            extra = wb.Worksheets.Add()
            extra.Name = f'S{i:02d}'
        s.Activate()
    if kind == 'names':
        for i in range(case['samples']):
            wb.Names.Add(f'Bad_{i:04d}', '=#REF!')
    if kind == 'charts':
        for top in (1, 200):
            s.ChartObjects().Add(300, top, 200, 120).Chart.SetSourceData(area)
    if case.get('other'):
        import pythoncom
        aux = wb.Worksheets.Add(pythoncom.Missing, s)
        aux.Name = 'Lookup'
        write_grid(aux, case['other'])
        s.Activate()
    if kind == 'baseline':
        area.Select()
        check(run('ValidationAction', 'E01', 'spc', '{"order":"Sequence","unit":"mm","freeze":"yes"}', token) == 'OK', 'baseline')
        s.Activate()
        s.Range(f'A2:B{len(data)}').ClearContents()
        area = write_grid(s, [['Sequence', 'Measurement'], [len(data), 42]])
    return area


def verify(app, key, case, wb, s, root, reply):
    data, tol = case['data'], case.get('tolerance', 1e-6)
    lane = len(data[0]) + 3
    name = 'A_02' if case.get('setup') == 'baseline' else 'A_01'
    cache = {}

    def target():
        if name not in cache:
            sheet = wb.Worksheets(name)
            used = sheet.UsedRange
            cache[name] = sheet
            cache['values'] = grid_of(sheet.Range(sheet.Cells(1, 1), sheet.Cells(used.Row + used.Rows.Count - 1,
                                                                             used.Column + used.Columns.Count - 1)).Value2)
        return cache[name]

    def value(row, col):
        target()
        values = cache['values']
        return values[row - 1][col - 1] if row <= len(values) and col <= len(values[0]) else None

    def same(label, got, want):
        check(close(got, want, tol), f'{label}: {got!r} != {want!r}')

    outputs = root / 'Output'
    for item in case['checks']:
        kind, args = item[0], item[1:]
        if kind == 'body':
            col, row, want = args
            same(f'result row {row} col {col}', value(row + 2, lane + col), want)
        elif kind == 'at':
            row, col, want = args
            same(f'R{row} lane+{col}', value(row, lane + col), want)
        elif kind == 'addr':
            same(args[0], target().Range(args[0]).Value2, args[1])
        elif kind == 'formula':
            check(target().Range(args[0]).HasFormula, 'no formula ' + args[0])
        elif kind == 'formula_at':
            check(target().Cells(args[0], lane + args[1]).HasFormula, 'no live formula')
        elif kind == 'charts':
            check(target().ChartObjects().Count > 0, 'missing chart')
        elif kind == 'shapes':
            check(target().Shapes.Count > 0, 'missing shapes')
        elif kind == 'rows':
            check(target().UsedRange.Rows.Count > args[0], 'result too short')
        elif kind == 'rows_at_least':
            check(target().UsedRange.Rows.Count > args[0], f'fewer than {args[0]} rows')
        elif kind == 'design':
            rows = [tuple(value(r, lane + c) for c in range(1, 4)) for r in range(2, 2 + 8 * args[1])]
            check(len(set(rows)) == 8 and all(rows.count(x) == args[1] for x in set(rows)), 'replication')
        elif kind == 'combined':
            records = grid_of(target().Range(f'H2:I{args[0] + 1}').Value2)
            want = sorted([tuple(r) for r in data[1:]] + [tuple(r) for r in case['other'][1:]], key=str)
            check(sorted([tuple(r) for r in records], key=str) == want, 'combined rows differ')
        elif kind == 'combined_files':
            header = list(target().Range('H1:I1').Value2[0])
            check(set(header) == {'ID', 'Value'}, 'combined schema')
            records = target().Range(f'H2:I{args[0] + 1}').Value2
            got = sorted((str(r[header.index('ID')]), int(float(r[header.index('Value')]))) for r in records)
            want = sorted([(a, b) for a, b in case['files']['one.csv'][1:]] + [(b, a) for a, b in case['files']['two.csv'][1:]])
            check(got == want, 'file alignment')
        elif kind == 'alias':
            props = target().CustomProperties
            found = {props.Item(i).Name: props.Item(i).Value for i in range(1, props.Count + 1)}
            same('alias', found.get('EngTools1Alias'), args[0])
        elif kind == 'reply':
            check(args[0] in str(reply), 'reply misses ' + args[0])
        elif kind == 'files':
            paths = list(outputs.glob('*.' + args[0]))
            check(len(paths) == args[1] and all(p.stat().st_size > 1000 for p in paths), f'{args[0]} files {len(paths)}')
        elif kind == 'csv':
            paths = list(outputs.glob('*.csv'))
            check(len(paths) == 1, 'csv count')
            with paths[0].open(encoding='utf-8-sig', newline='') as stream:
                rows = list(csv.reader(stream))
            check(len(rows) == len(data) and all(a[0] == b[0] and float(a[1]) == b[1] for a, b in zip(rows[1:], data[1:])), 'csv rows')
        elif kind == 'converted':
            paths = list(outputs.glob('*.xlsx'))
            check(len(paths) == 1, 'converted count')
            book = app.Workbooks.Open(str(paths[0]), 0, True)
            try:
                got = book.Worksheets(1).Range(f'A1:B{args[0] + 1}').Value2
                check([(a, str(b)) for a, b in got] == [(str(a), str(b)) for a, b in data], 'converted text')
            finally:
                book.Close(False)
        elif kind == 'formulas_kept':
            col, first, last = args
            got = [r[0] for r in target().Range(f'{col}{first}:{col}{last}').Formula]
            check(got == [case['formulas'][f'{col}{i}'] for i in range(first, last + 1)], 'formulas changed')
        elif kind == 'formulas_abs':
            col, first, last = args
            got = [r[0] for r in target().Range(f'{col}{first}:{col}{last}').Formula]
            check(got == [f'=$A${i}+$A${i}' for i in range(first, last + 1)], 'absolute references')
        elif kind == 'frozen':
            col, first, last, want = args
            zone = target().Range(f'{col}{first}:{col}{last}')
            check(zone.HasFormula is False and [r[0] for r in zone.Value2] == want, 'frozen values')
        elif kind == 'hits':
            got = [a for a, _ in audit_rows(target())]
            check(sorted(got) == sorted(args[0]), f'audit hits {len(got)}: {got[:8]}')
        elif kind == 'contains_hits':
            got = [a for a, _ in audit_rows(target())]
            check(set(args[0]) <= set(got), f'audit misses {set(args[0]) - set(got)}')
        elif kind == 'hidden_hits':
            got = [a for a, review in audit_rows(target()) if 'hidden row' in review]
            check(sorted(got) == sorted(args[0]), f'hidden rows {got[:8]}')
        elif kind == 'invalid':
            got = [a for a, review in audit_rows(target()) if review.startswith('Invalid')]
            check(sorted(got) == sorted(args[0]), f'invalid cells {got[:8]}')
        elif kind == 'selection':
            check([c.Address for c in app.Selection.Cells] == args[0], 'selection')
        elif kind == 'selection_count':
            check(app.Selection.Cells.Count == args[0], f'selected {app.Selection.Cells.Count}')
        elif kind == 'unmerged':
            for row, text in args[0]:
                zone = target().Range(f'A{row}:B{row + 1}')
                check(zone.MergeCells is False and zone.Value2 == ((text, text), (text, text)), f'unmerge row {row}')
        elif kind == 'block':
            row, col, want = args
            for i, line in enumerate(want):
                for j, expected in enumerate(line):
                    same(f'R{row + i}C{col + j}', value(row + i, col + j), expected)
        elif kind == 'column':
            letter, first, want = args
            got = [r[0] for r in target().Range(f'{letter}{first}:{letter}{first + len(want) - 1}').Value2]
            check(got == want, 'stacked values')
        elif kind == 'bold':
            check(target().Range(args[0]).Font.Bold, 'header not bold')
        elif kind == 'shape_count':
            check(target().Shapes.Count == args[0], f'images {target().Shapes.Count}')
        elif kind == 'comments':
            check(target().Comments.Count == args[0], f'notes {target().Comments.Count}')
        elif kind == 'no_formula':
            check(target().UsedRange.HasFormula is False, 'formula left')
        elif kind == 'page':
            setup_ = target().PageSetup
            check(setup_.Orientation == 2 and setup_.FitToPagesWide == 1 and setup_.PrintArea == args[0], 'page setup')
        elif kind == 'links':
            check(target().Hyperlinks.Count == args[0], f'links {target().Hyperlinks.Count}')
        elif kind == 'inventory':
            got = set(column(target(), 1, 1, args[0]))
            check(got == {f'f{i:04d}.csv' for i in range(args[0])}, 'inventory')
        elif kind == 'broken_names':
            rows = target().UsedRange.Value2
            found = sum(str(r[0]).startswith('Bad_') and r[2] == 'Broken' for r in rows)
            check(found == args[0], f'broken names {found}')
        elif kind == 'product_column':
            col, first, last = args
            zone = target().Range(f'{col}{first}:{col}{last}')
            check([r[0] for r in zone.Formula] == [f'=B{i}*C{i}' for i in range(first, last + 1)], 'product formulas')
            check([r[0] for r in zone.Value2] == [data[i - 1][1] * data[i - 1][2] for i in range(first, last + 1)], 'product values')
        elif kind == 'charts_sized':
            objects = [target().ChartObjects(i) for i in range(1, target().ChartObjects().Count + 1)]
            check(len(objects) == args[0] and all(abs(o.Width - 420) < 1 and abs(o.Height - 250) < 1 for o in objects), 'chart size')
        else:
            raise AssertionError('Unknown check ' + kind)


def one_case(app, addin, key, case):
    def run(macro, *args):
        return app.Run("'" + addin.Name + "'!" + macro, *args)

    token = uuid.uuid4().hex
    root = Path(os.environ['TEMP']) / ('ETQA_' + token)
    root.mkdir()
    (root / 'validation.marker').touch()
    try:
        tool = case.get('tool', key)
        route = run('ValidationRoute', tool)
        wb = app.Workbooks.Add(-4167)
        s = wb.Worksheets(1)
        s.Name = 'A'
        wb.Names.Add('_ETValidation', '=146438', False)
        dependency = setup(app, case, wb, s, root, case['data'])
        wb.Activate()
        area = prepare(app, run, case, wb, s, token)
        if dependency is not None:
            dependency.Close(False)
        app.Calculate()
        s.Activate()
        if case.get('other') and route in ('combineOpen', 'pdf'):
            s.Select(True)
            wb.Worksheets('Lookup').Select(False)
        area.Select()
        if case.get('select'):
            chosen = None
            for part in case['select'].split(','):
                chosen = s.Range(part) if chosen is None else app.Union(chosen, s.Range(part))
            chosen.Select()
        reply = run('ValidationAction', tool, route, str(case.get('params') or ''), token)
        check(not str(reply).startswith('ERROR|'), str(reply))
        app.Calculate()
        verify(app, key, case, wb, s, root, reply)
    finally:
        # Close every test workbook so one failure cannot cascade into the next case.
        for i in range(app.Workbooks.Count, 0, -1):
            app.Workbooks(i).Close(False)
        shutil.rmtree(root, ignore_errors=True)


def main(argv):
    import win32com.client
    suite = json.loads((ROOT / 'tests/volume_cases.json').read_text(encoding='utf-8'))
    wanted = [a.upper() for a in argv] or sorted(suite['cases'])
    unknown = [k for k in wanted if k not in suite['cases']]
    check(not unknown, 'No large dataset case for ' + ' '.join(unknown))
    check(XLAM.is_file(), 'Run Build-EngTools.cmd first')
    folder = ROOT / 'test-results' / ('Volume-' + time.strftime('%Y%m%d_%H%M%S'))
    folder.mkdir(parents=True)
    results = []
    app = None
    try:
        for number, key in enumerate(wanted, 1):
            case = suite['cases'][key]
            print(f'[{number}/{len(wanted)}] {key} n={case["samples"]} ', end='', flush=True)
            start = time.monotonic()
            status, error = 'PASS', ''
            try:
                if app is None:
                    app = win32com.client.DispatchEx('Excel.Application')
                    app.Visible = True
                    addin = app.Workbooks.Open(str(XLAM), 0, True)
                    check(addin.IsAddin, 'not an add-in')
                one_case(app, addin, key, case)
            except Exception as exc:
                status, error = 'FAIL', str(exc)[:500]
                (folder / (key + '.log')).write_text(traceback.format_exc(), encoding='utf-8')
                try:
                    app.Quit()
                except Exception:
                    pass
                app = None
            results.append(dict(Case=key, Samples=case['samples'], Status=status, Seconds=round(time.monotonic() - start, 2), Error=error))
            print(status, error[:120], flush=True)
    finally:
        if app is not None:
            app.Quit()
        rows = results + [dict(Case=k, Samples='', Status='N/A', Seconds='', Error=v) for k, v in sorted(suite['not_applicable'].items()) if not argv]
        with (folder / 'VolumeResults.csv').open('w', encoding='utf-8-sig', newline='') as stream:
            writer = csv.DictWriter(stream, ['Case', 'Samples', 'Status', 'Seconds', 'Error'])
            writer.writeheader()
            writer.writerows(rows)
        archive = folder.with_suffix('.zip')
        with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
            for path in folder.iterdir():
                z.write(path, path.name)
    failed = sum(r['Status'] == 'FAIL' for r in results)
    print(f'Volume: {len(results) - failed} PASS, {failed} FAIL of {len(results)}. Send {archive}')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
