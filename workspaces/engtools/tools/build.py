from help_preview import previews
from catalog import catalog, extra_examples
from large_examples import large_cases, enlarge
from vba_check import check_modules
import sys,tempfile,json,gc,hashlib,time
from contextlib import contextmanager
from threading import Timer
from progress import status, follow
from check_xlam import ROOT,need,check,embed,ZipFile,xml
out=ROOT/'dist'
def training_assets(registry):
    data = {}
    for name, sha in {'SupportingDatasets.json': '9508c6e3fd2b5941f4be7ecfd76a28b41f4bf895c2fc8e9a2e79538fa0c1c114', 'ToolMapping.json': '146a5a5c087551dff4bfc87ebd57423121b3ec52c3143801d0a0a4068220adbc', 'TrainingExamples.json': '6368a833d6790f4b2cfa597c2ec8d1c853efd4cebc3d6495f6d409fb22acee5b'}.items():
        raw = (ROOT/'src'/name).read_bytes()
        need(hashlib.sha256(raw).hexdigest()==sha, 'Training input mismatch '+name)
        data[name] = json.loads(raw)
    records, support, mapping = (data[k+'.json'] for k in ('TrainingExamples','SupportingDatasets','ToolMapping'))
    need(len(mapping)==len(registry)==163 and {m['id'] for m in mapping}==set(registry), 'Training mapping')
    need(len(records)==122 and set(records)=={k for k,t in registry.items() if t['Example']}, 'Training coverage')
    large = large_cases()
    for m in mapping:
        key = m['id']
        tool = registry[key]
        need((m['route'],m['original_loader_kind'])==(tool['Route'],tool['Example']), key)
        if key not in records: continue
        sample = records[key].copy()
        need(len(sample['rows'])-1==sample['data_rows']==m['data_rows'], key)
        note = [key+' | Synthetic training data']
        if key=='E03':
            sample['rows'] = support['Xbar_R_wide_legacy']
            note.append('Xbar-R | 25 subgroups of 5')
        elif key=='E08':
            sample['rows'] = support['SPC_phase_I_baseline']
            sample['other'] = support['SPC_phase_II_new_readings']
            note.append('Phase I: A1:C51 (50 readings). Phase II: F1:H76 (75 new readings). I-MR requires at least 100 readings in Phase I. These limits are preliminary, so Excel refuses to freeze them. Keep Phase II separate. No frozen report is available for E09.')
        if key=='H10': note.append('Unapproved plan. Never use for lot disposition.')
        if key in large:
            sample = enlarge(key, sample, large)
            note = [key+' | Synthetic training data', 'Large dataset: %d rows' % len(sample['rows'])]
        if sample['params']: note.append('Parameters: '+str(sample['params']))
        if key!='E03' or key in large:
            note.extend(f'{k} = {v}' for k,v in sample.get('options',{}).items())
        sample['guide'] = '\n'.join(note)
        sample['height'] = len(sample['rows'])
        yield 'Training'+key,json.dumps(sample,ensure_ascii=False,separators=(',',':'))

def payloads():
    engine='\n'.join(p.read_text('utf8') for p in sorted((ROOT/'src/engine').glob('*.js')))
    yield 'Engine',engine
    yield 'Catalog',json.dumps(catalog(),ensure_ascii=False)
    examples=json.loads((ROOT/'src/examples.json').read_text('utf8'))
    examples.update(extra_examples())
    yield 'Examples',json.dumps(examples,ensure_ascii=False)

    yield from training_assets(catalog())
    yield 'Tips',(ROOT/'src/ribbon/v2/RibbonTooltips.json').read_text('utf8')
    yield from previews()

def validate_payloads(items):
    content = dict(items)
    need({'Engine','Catalog','Examples'} <= content.keys(), 'Missing add-in assets')
    registry = json.loads(content['Catalog'])
    tips=json.loads(content.get('Tips','{}'))
    need(len(tips.get('controlToKey',{}))==377,'Missing native tips')
    training = dict(training_assets(registry))
    need(all(content.get(k)==v for k,v in training.items()), 'Training assets')
    need(set(content)==set(training) | {'Tips','Engine','Catalog','Examples'} | {'Help'+key for key in registry}, 'Help asset mismatch')
    examples = json.loads(content['Examples'])
    need(len(registry)==163 and all(t['Route'] for t in registry.values()), 'Invalid tool catalog')
    need(set(examples) == {k for k,t in registry.items() if t['Example']=='table'}, 'Example coverage')
    need(all(k in examples for k,t in registry.items() if t['Route']=='feature'),'Missing calculation example')
    need('function bridge(' in content['Engine'], 'Missing engine bridge')


# RPC_E_CALL_REJECTED and RPC_E_SERVERCALL_RETRYLATER. Never replay Open, Run or SaveAs.
BUSY_CODES = {0x80010001, 0x8001010A}


def excel_read(label, read, timeout=45):
    start = time.monotonic()
    retries = 0
    while True:
        try:
            result = read()
        except Exception as exc:
            code = getattr(exc, 'hresult', None)
            if not isinstance(code, int) or (code & 0xffffffff) not in BUSY_CODES:
                raise
            remaining = timeout - (time.monotonic() - start)
            if remaining <= 0:
                status(f'Excel still busy during {label} after {time.monotonic() - start:.1f}s. Check the dedicated Excel window for a dialog.')
                raise
            if not retries:
                status(f'Excel busy during {label}. Waiting up to {timeout}s. Check Alt+Tab for an Excel dialog.')
            retries += 1
            time.sleep(min(remaining, 0.25 * min(retries, 4)))
        else:
            if retries:
                status(f'Excel resumed during {label} after {retries} retries.')
            return result


@contextmanager
def cleanup(label, action):
    """Keep the first failure visible. Cleanup failures alone must still fail the build."""
    try:
        yield
    except BaseException:
        try:
            action()
        except Exception as exc:
            status(f'Additional cleanup failure ({label}): {exc}')
        raise
    else:
        action()


def finish_excel(app, interactive):
    count = excel_read('workbook count before exit', lambda: app.Workbooks.Count, 5)
    if interactive and count:
        status("Excel has an open workbook. Leaving the session open for manual review.")
        app.Visible = True
        return
    with cleanup('quit owned Excel', app.Quit):
        for i in range(count, 0, -1):
            app.Workbooks(i).Close(False)


@contextmanager
def excel(*, interactive=False):
    import win32process,win32com.client
    old=set(win32process.EnumProcesses())
    app=win32com.client.DispatchEx('Excel.Application')
    pid=win32process.GetWindowThreadProcessId(app.Hwnd)[1]
    need(pid and pid not in old,'Cannot prove Excel ownership')
    need(app.Workbooks.Count==0,'Unexpected workbooks in new instance')
    print('Owned Excel',pid,app.Version,app.Build)
    with cleanup('owned Excel session', lambda: finish_excel(app, interactive)):
        yield app

def lines(s):return s.replace('\r','').replace('\n','\r\n')
def install_code(component,path):
    code=component.CodeModule
    if code.CountOfLines:code.DeleteLines(1,code.CountOfLines)
    code.AddFromString(lines(path.read_text("ascii")))
    need(code.CountOfLines>0,path.name)

def selection_coordinates(pane):
    """Support both typed pywin32 outputs and explicit ByRef parameters."""
    try:
        point = pane.GetSelection()
        if isinstance(point, (tuple, list)) and len(point) == 4 and point[0] > 0:
            return point
    except Exception as exc:
        status(f'GetSelection tuple unavailable ({type(exc).__name__})')
    import pythoncom
    from win32com.client import VARIANT
    refs = [VARIANT(pythoncom.VT_BYREF | pythoncom.VT_I4, 0) for _ in range(4)]
    point = pane.GetSelection(*refs)
    if isinstance(point, (tuple, list)) and len(point) == 4 and point[0] > 0:
        return point
    need(refs[0].value > 0, 'VBE returned no selected line')
    return tuple(arg.value for arg in refs)


def report_compile_selection(editor, project):
    pane = editor.ActiveCodePane
    module = pane.CodeModule
    if module.Parent.Collection.Parent._oleobj_ != project._oleobj_:
        status('Active pane belongs to another project. No selection read.')
        return
    name = module.Parent.Name
    status('Active VBA component: ' + name)
    try:
        row, col, end_row, end_col = selection_coordinates(pane)
    except Exception as exc:
        status(f'VBE selection unavailable ({type(exc).__name__}, HRESULT {getattr(exc, "hresult", None)})')
        status(f'VBE viewport starts at line {pane.TopLine} (not necessarily the error line)')
        return
    status(f'VBE selection {name}:{row}:{col} to {end_row}:{end_col}')
    # Only project source, no data from workbooks or the user's other projects.
    status(f'VBA source: {module.Lines(row, 1).strip()[:240]}')


def compile_project(project):
    """Run the VBE compile command only against the generated project."""
    try:
        editor = project.VBE
        command = editor.CommandBars.FindControl(1, 578)
        if command is None or editor.ActiveVBProject._oleobj_ != project._oleobj_:
            status('VBE compile unavailable or another project active. EngineSmoke required.')
            return
        if not command.Enabled:
            status('VBE compile disabled. EngineSmoke required.')
            return
    except Exception as exc:
        status(f'VBE compile unavailable ({exc}). EngineSmoke required.')
        return
    status('Compiling generated VBA project. If prompted, note the VBA message and dismiss it.')
    try:
        command.Execute()
        need(editor.ActiveVBProject._oleobj_ == project._oleobj_, 'VBE project changed during compile')
        need(not command.Enabled, 'VBE Compile still enabled. Check the VBA dialog and highlighted code.')
    except Exception:
        try:
            report_compile_selection(editor, project)
        except Exception as exc:
            status(f'VBE diagnostics unavailable ({type(exc).__name__}, HRESULT {getattr(exc, "hresult", None)})')
        raise
    status('VBE compile completed')


def create(app,path):
    book=app.Workbooks.Add(-4167)
    with cleanup('generated workbook', lambda: book.Close(False)):
        populate(book,path)


def populate(book,path):
    try:project=book.VBProject;components=project.VBComponents;print('Project accessible',components.Count)
    except Exception as ex:raise RuntimeError('Build requires permitted Trust access to the VBA project object model. Use an authorized build PC.') from ex
    project.References.AddFromGuid('{420B2830-E718-11CF-893D-00A0C9054228}',1,0)
    need(not any(project.References(i).IsBroken for i in range(1,project.References.Count+1)),'Broken VBA reference')
    vendor=ROOT/'vendor/VBA-JSON/JsonConverter.bas'
    original=vendor.read_bytes()
    need(hashlib.sha256(original).hexdigest()=='1c240aa3c7ef536c25bf44061b02b0fadeb39bfb449f67c419822650e23f6169','Vendor source hash')
    stage=path.parent/vendor.name
    stage.write_bytes(lines(vendor.read_bytes().decode('latin1')).encode('latin1'))
    components.Import(str(stage))
    for p in sorted((ROOT/'src/vba').glob('*.bas')):
        mod=components.Add(1);mod.Name=p.stem;install_code(mod,p)
    for p in sorted((ROOT/'src/forms').glob('*.json')):
        spec=json.loads(p.read_text());form=components.Add(3);form.Name=p.stem
        for key in ['Width','Height']:form.Properties(key).Value=spec[key]
        designer=form.Designer
        for typ,name,x,y,w,h in spec['controls']:
            c=designer.Controls.Add('Forms.'+typ+'.1',name,True)
            c.Left=x;c.Top=y;c.Width=w;c.Height=h
            if typ != 'ScrollBar':c.Font.Name='Segoe UI'
            if name=='OptionsBox':c.MultiLine=True;c.EnterKeyBehavior=True;c.ScrollBars=3;c.WordWrap=False
        install_code(form,p.with_suffix('.vba'))
    strings=json.loads((ROOT/'src/i18n/strings.json').read_text('utf8'))
    strings.update(json.loads((ROOT/'src/ribbon/v2/labels.json').read_text('utf8')))
    for key in catalog():
        strings.setdefault(key,strings['go'+key])
    for name,rows in [('_Strings',[(k,*[v[t] for t in ('en','vi','zh-Hans')]) for k,v in strings.items()]),('_Assets',[(k,s[i:i+12000]) for k,s in payloads() for i in range(0,len(s),12000)])]:
        sheet=book.Worksheets.Add();sheet.Name=name
        area=sheet.Range('A1:'+('D' if len(rows[0])==4 else 'B')+str(len(rows)));area.NumberFormat='@';area.Value2=tuple(rows)
        need(all((x or '')==y for a,b in zip(area.Value2,rows) for x,y in zip(a,b)),name+' roundtrip')
        # Worksheet UDFs must not depend on Excel's CurrentRegion command.
        sheet.Range('F1').Value2=len(rows)
        need(sheet.Range('F1').Value2==len(rows),'asset row count')
        sheet.Visible=2
    compile_project(project)
    book.IsAddin=True;book.SaveAs(str(path),55)
def check_report_names(target):
    # Inspect workbook metadata only. Chart series have legitimate range references.
    with ZipFile(target) as archive:
        workbook=xml(archive,'xl/workbook.xml')
        names=workbook.findall('.//{*}definedName')
        need(not names,f'Inspection XLSX defined names expected=0 actual={len(names)}')

def inspection(app,book,target):
    status('Opening the five-row test workbook')
    src=app.Workbooks.Open(str(ROOT/'tests/fixtures/n5.xlsx'),UpdateLinks=0,ReadOnly=True,AddToMru=False)
    try:
        status('Writing synthetic text identifiers')
        probes=('00123','=1+2','+2','-5','@example')
        cells=src.Worksheets(1).Range("A2:A6")
        cells.NumberFormat='@'
        cells.Value2=tuple((v,) for v in probes)
        trace = target.with_suffix('.steps')
        with trace.open('xb') as f:
            f.write(b'begin-inspection\n')
        status('Running InspectionSmoke. Check the Excel window if a dialog appears.')
        with follow(trace):
            result=app.Run("'"+book.Name+"'!InspectionSmoke",src.Name,str(target))
        need(result=='OK','VBA inspection '+str(result))
    finally:
        status('Closing sample input')
        src.Close(False)
    check_report_names(target)
    status('Reopening the saved report for validation')
    security=app.AutomationSecurity
    try:
        app.AutomationSecurity=3
        output=app.Workbooks.Open(str(target),UpdateLinks=0,ReadOnly=True,AddToMru=False)
    finally:app.AutomationSecurity=security
    try:
        n,mean,sd,lo,hi=output.Worksheets("Results").Range("B2:F2").Value2[0]
        need((n,mean,lo,hi)==(5,10,8,12) and abs(sd-2.5**.5)<1e-9,'summary')
        hist=output.Worksheets("Histogram")
        need([v[0] for v in hist.Range("D2:D5").Value2]==[1,1,1,2] and output.Worksheets("Charts").ChartObjects().Count==1,'histogram')
        for j,text in enumerate(probes,2):
            c=output.Worksheets("Original").Cells(j,2)
            need(c.Value2==text and not c.HasFormula,'text safety row '+str(j))
        need(not output.LinkSources(1),'external links')
        status('Excel n=5 report, chart, text and reopen passed')
    finally:output.Close(False)
def smoke(app,path):
    status('Opening the candidate in the dedicated Excel test window. Leave it open.')
    previous = excel_read('window visibility', lambda: app.Visible)

    def restore_window():
        if not excel_read('workbook count after smoke', lambda: app.Workbooks.Count, 5):
            app.Visible = previous

    with cleanup('window visibility', restore_window):
        app.Visible = True
        smoke_visible(app, path)


@contextmanager
def watch_startup(label, delay=45):
    # A synchronous COM call can outlast excel_read's retry budget.
    # The timer only writes progress. Never issue another Excel call here.
    status('Starting ' + label)
    alarm = Timer(delay, status, args=(f'Still waiting for {label} after {delay}s. Check Alt+Tab for an Excel dialog.',))
    alarm.daemon = True
    alarm.start()
    try:
        yield
    finally:
        alarm.cancel()
        alarm.join()
    status('Completed ' + label)


def smoke_visible(app,path):
    with watch_startup('Workbooks.Open'):
        book=app.Workbooks.Open(str(path),UpdateLinks=0,ReadOnly=True,AddToMru=False)
    with cleanup('candidate', lambda: book.Close(False)):
        with watch_startup('candidate IsAddin'):
            need(excel_read('candidate IsAddin', lambda: book.IsAddin), 'candidate is not an add-in')
        need(excel_read('strings sheet', lambda: book.Worksheets('_Strings').Visible) == 2, 'strings sheet visibility')
        old = excel_read('Excel separators', lambda: (app.UseSystemSeparators, app.DecimalSeparator, app.ThousandsSeparator))
        name = excel_read('candidate name', lambda: book.Name)
        run_checks(app, book, path, name, old)


def run_checks(app, book, path, name, old):
    def restore_separators():
        try:
            app.ThousandsSeparator=' '
            app.DecimalSeparator=old[1]
            app.ThousandsSeparator=old[2]
        finally:
            app.UseSystemSeparators=old[0]

    with cleanup('Excel separators', restore_separators):
        for d,t in [('.',','),(',','.')]:
            app.UseSystemSeparators=False;app.ThousandsSeparator=' ';app.DecimalSeparator=d;app.ThousandsSeparator=t
            status('Checking VBA and engine, decimal mark '+d)
            try:
                answer=app.Run("'"+name+"'!EngineSmoke")
            except Exception as exc:
                info = getattr(exc, 'excepinfo', None)
                code = info[5] if info and len(info) > 5 else None
                detail = f'0x{code & 0xffffffff:08X}' if isinstance(code, int) else str(exc)
                status(f'EngineSmoke invocation failed ({detail}) before linked chart tests')
                raise
            need(answer=='OK','VBA / Chakra smoke '+d+' '+str(answer))
            from rc_verify import form_context
            status(form_context(app)+' decimal='+d+' Settings, RunForm and Help VN/ZH')
            answer=app.Run("'"+name+"'!FormSmoke")
            need(answer=='OK','Settings / form smoke '+d+' '+str(answer))
            status("Checking I-MR, dashboard, Capability tables, 6 fit series, linked data edits, Pareto, GRR and live Xbar-R")
            suffix='dot' if d=='.' else 'comma'
            trace=path.parent/('analysis-'+suffix+'.steps')
            trace.touch(exist_ok=False)
            with follow(trace):
                answer=app.Run("'"+name+"'!AnalysisSmoke",suffix)
            need(answer=='OK','Analysis charts '+d+' '+str(answer))
            status("Engine smoke passed, creating sample Excel report")
            inspection(app,book,path.parent/('dot.xlsx' if d=='.' else 'comma.xlsx'))

def main():
    from rc_verify import verify_kit,verify_saved
    status('Verified kit files '+str(verify_kit()))
    metadata = ROOT / "BUILD.json"
    if metadata.is_file():
        status("EngTools source " + json.loads(metadata.read_text("utf8"))["source"][:12])
    validate_payloads(payloads())
    files,entries = check_modules(ROOT)
    status(f'VBA declaration check passed: {files} files, {entries} public procedures')
    if sys.platform!='win32' or sys.maxsize<2**32:raise SystemExit('Requires Windows x64 and Excel desktop')
    import ctypes
    need(ctypes.sizeof(ctypes.c_void_p)==8,"Use 64-bit Python")
    js=ctypes.WinDLL('chakra.dll',winmode=0x800)
    for export in ['JsCreateRuntime','JsGetCurrentContext','JsSetCurrentContext','JsAddRef','JsRelease','JsRunScript','JsGetPropertyIdFromName','JsSetProperty','JsPointerToString','JsStringToPointer']:
        need(getattr(js,export,None),'Missing Windows Chakra JSRT export '+export)
    out.mkdir(exist_ok=True);dest=out/'EngTools.xlam'
    need(not dest.exists() and not out.is_symlink() and out.resolve().parent==ROOT,'Archive existing dist/EngTools.xlam first or check dist path')
    scratch = tempfile.TemporaryDirectory(dir=out)
    with cleanup('build scratch folder', scratch.cleanup):
        work=out.__class__(scratch.name).resolve();need(work.parent==out and not list(work.iterdir()),'scratch')
        raw=work/'raw.xlam';candidate=work/dest.name
        status('Starting dedicated Excel instance to build VBA and forms')
        with excel(interactive=True) as app:create(app,raw)
        status('Embedding and checking the Ribbon')
        del app;gc.collect();embed(raw,candidate)
        with excel(interactive=True) as app:
            smoke(app,candidate)
            saved=app.Workbooks.Open(str(candidate),UpdateLinks=0,ReadOnly=True,AddToMru=False)
            with cleanup('saved project',lambda:saved.Close(False)):
                correspondence=verify_saved(saved,payloads())
            del saved
        del app;gc.collect();check(candidate)
        candidate.rename(dest)
    identity=json.loads(metadata.read_text('utf8')) if metadata.exists() else {'source':'local'}
    identity.update(correspondence=correspondence,xlam_sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),excel='BUILD SMOKE PASSED',regression='NOT RUN')
    (out/'BUILD.json').write_text(json.dumps(identity,indent=2),encoding='utf8')
    status('BUILD PASSED - dist/EngTools.xlam')
    print(dest,hashlib.sha256(dest.read_bytes()).hexdigest())
if __name__=='__main__':main()
