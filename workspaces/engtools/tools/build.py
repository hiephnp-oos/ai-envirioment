import sys,tempfile,base64,json,gc,hashlib
from contextlib import contextmanager
from progress import status, follow
from check_xlam import ROOT,need,check,embed
out=ROOT/'dist'
def payloads():
    engine='\n'.join(p.read_text('utf8') for p in sorted((ROOT/'src/engine').glob('*.js')))
    yield 'Engine',engine
    for p in sorted((ROOT/'templates').glob('*.xlsx')):
        yield p.stem,base64.b64encode(p.read_bytes()).decode()
@contextmanager
def excel(*, interactive=False):
    import win32process,win32com.client
    old=set(win32process.EnumProcesses())
    app=win32com.client.DispatchEx('Excel.Application')
    pid=win32process.GetWindowThreadProcessId(app.Hwnd)[1]
    need(pid and pid not in old,'Cannot prove Excel ownership')
    need(app.Workbooks.Count==0,'Unexpected workbooks in new instance')
    print('Owned Excel',pid,app.Version,app.Build)
    try:yield app
    finally:
        if interactive and app.Workbooks.Count:
            # A user may have opened a personal workbook while the UI was visible.
            app.Visible=True
            status("Excel has an open workbook. Leaving the session open for manual review.")
        else:
            try:
                for i in range(app.Workbooks.Count,0,-1):
                    app.Workbooks(i).Close(False)
            finally:app.Quit()
def lines(s):return s.replace('\r','').replace('\n','\r\n')
def install_code(component,path):
    code=component.CodeModule
    if code.CountOfLines:code.DeleteLines(1,code.CountOfLines)
    code.AddFromString(lines(path.read_text("ascii")))
    need(code.CountOfLines>0,path.name)
def create(app,path):
    book=app.Workbooks.Add(-4167)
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
            c.Left=x;c.Top=y;c.Width=w;c.Height=h;c.Font.Name='Segoe UI'
            if name=='OptionsBox':c.MultiLine=True;c.EnterKeyBehavior=True;c.ScrollBars=3;c.WordWrap=False
        install_code(form,p.with_suffix('.vba'))
    strings=json.loads((ROOT/'src/i18n/strings.json').read_text('utf8'))
    for name,rows in [('_Strings',[(k,*[v[t] for t in ('en','vi','zh-Hans')]) for k,v in strings.items()]),('_Assets',[(k,s[i:i+12000]) for k,s in payloads() for i in range(0,len(s),12000)])]:
        sheet=book.Worksheets.Add();sheet.Name=name
        area=sheet.Range('A1:'+('D' if len(rows[0])==4 else 'B')+str(len(rows)));area.NumberFormat='@';area.Value2=tuple(rows)
        need(all((x or '')==y for a,b in zip(area.Value2,rows) for x,y in zip(a,b)),name+' roundtrip')
        sheet.Visible=2
    book.IsAddin=True;book.SaveAs(str(path),55);book.Close(False)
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
    status('Reopening the saved report for validation')
    output=app.Workbooks.Open(str(target),UpdateLinks=0,ReadOnly=True,AddToMru=False)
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
    previous = app.Visible
    try:
        app.Visible = True
        smoke_visible(app,path)
    finally:
        if not app.Workbooks.Count:app.Visible = previous

def smoke_visible(app,path):
    book=app.Workbooks.Open(str(path),UpdateLinks=0,ReadOnly=True,AddToMru=False)
    need(book.IsAddin and book.Worksheets('_Strings').Visible==2,'reopen')
    old=(app.UseSystemSeparators,app.DecimalSeparator,app.ThousandsSeparator)
    try:
        for d,t in [('.',','),(',','.')]:
            app.UseSystemSeparators=False;app.ThousandsSeparator=' ';app.DecimalSeparator=d;app.ThousandsSeparator=t
            status('Checking VBA and engine, decimal mark '+d)
            answer=app.Run("'"+book.Name+"'!EngineSmoke")
            need(answer=='OK','VBA / Chakra smoke '+d+' '+str(answer))
            status("Checking Settings fields and RunForm text round trip")
            answer=app.Run("'"+book.Name+"'!FormSmoke")
            need(answer=='OK','Settings / form smoke '+d+' '+str(answer))
            status("Checking I-MR, dashboard, Capability tables, 6 fit series and live Xbar-R")
            suffix='dot' if d=='.' else 'comma'
            trace=path.parent/('analysis-'+suffix+'.steps')
            trace.touch(exist_ok=False)
            with follow(trace):
                answer=app.Run("'"+book.Name+"'!AnalysisSmoke",suffix)
            need(answer=='OK','Analysis charts '+d+' '+str(answer))
            status("Engine smoke passed, creating sample Excel report")
            inspection(app,book,path.parent/('dot.xlsx' if d=='.' else 'comma.xlsx'))
    finally:
        try:
            app.ThousandsSeparator=' ';app.DecimalSeparator=old[1];app.ThousandsSeparator=old[2]
        finally:app.UseSystemSeparators=old[0];book.Close(False)
def main():
    if sys.platform!='win32' or sys.maxsize<2**32:raise SystemExit('Requires Windows x64 and Excel desktop')
    import ctypes
    need(ctypes.sizeof(ctypes.c_void_p)==8,"Use 64-bit Python")
    js=ctypes.WinDLL('chakra.dll',winmode=0x800)
    for export in ['JsCreateRuntime','JsGetCurrentContext','JsSetCurrentContext','JsAddRef','JsRelease','JsRunScript','JsGetPropertyIdFromName','JsSetProperty','JsPointerToString','JsStringToPointer']:
        need(getattr(js,export,None),'Missing Windows Chakra JSRT export '+export)
    out.mkdir(exist_ok=True);dest=out/'EngTools.xlam'
    need(not dest.exists() and not out.is_symlink() and out.resolve().parent==ROOT,'Archive existing dist/EngTools.xlam first or check dist path')
    with tempfile.TemporaryDirectory(dir=out) as temp:
        work=out.__class__(temp).resolve();need(work.parent==out and not list(work.iterdir()),'scratch')
        raw=work/'raw.xlam';candidate=work/dest.name
        status('Starting dedicated Excel instance to build VBA and forms')
        with excel() as app:create(app,raw)
        status('Embedding and checking the Ribbon')
        del app;gc.collect();embed(raw,candidate)
        with excel(interactive=True) as app:smoke(app,candidate)
        del app;gc.collect();check(candidate)
        candidate.rename(dest)
    status('BUILD PASSED - dist/EngTools.xlam')
    print(dest,hashlib.sha256(dest.read_bytes()).hexdigest())
if __name__=='__main__':main()
