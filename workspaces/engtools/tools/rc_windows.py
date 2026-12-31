"""RC2 supplemental checks. Importing the runner never starts Excel."""
from contextlib import contextmanager
from pathlib import Path
from xml.etree import ElementTree as ET
import hashlib,json,re,zipfile,zlib
from excel_cases import check,digest,equal,fixture,Blocked,ROOT

def pdf_text(blob):
    # Only the simple literal-string subset emitted by Excel for these synthetic English inputs.
    chunks=[]
    for stream in re.findall(rb'stream\r?\n(.*?)\r?\nendstream',blob,re.S):
        try:data=zlib.decompressobj().decompress(stream,4_000_000)
        except zlib.error:continue
        for block in re.findall(rb'\bBT\b(.*?)\bET\b',data,re.S):
            chunks.extend(re.findall(rb'\(([^()]*)\)',block))
    return ''.join(b''.join(chunks).decode('latin1').split())

def pdf_contract(path,words,pages=None):
    data=path.read_bytes()
    n=len(re.findall(rb'/Type\s*/Page\b',data))
    text=pdf_text(data)
    check(data.startswith(b'%PDF-') and b'%%EOF' in data[-1024:] and n>=1,'PDF structure')
    if pages:check(n==pages,'PDF page count')
    if not text:raise Blocked('PDF text encoding needs independent preview')
    for word in words:check(''.join(word.split()) in text,'Missing PDF token '+word)
    return dict(pages=n,tokens=words,sha256=hashlib.sha256(data).hexdigest(),visual='NOT RUN')

def standalone_parts(path):
    with zipfile.ZipFile(path) as z:
        check(not z.testzip() and len(set(z.namelist()))==len(z.namelist()),'XLSX CRC/duplicates')
        for name in z.namelist():
            check(not any(t in name.lower() for t in ('externallink','connection','macrosheet','vba','activex','embedding','querytable')),'active or linked part')
            if not name.endswith(('.xml','.rels')):continue
            doc=ET.fromstring(z.read(name))
            for node in doc.iter():
                check(node.get('TargetMode','').lower()!='external' and node.tag.split('}')[-1] not in ('f','definedName'),'external, name or formula')
                check('macroenabled' not in node.get('ContentType','').lower(),'macro content')

@contextmanager
def fresh(addin=False):
    import win32process,win32com.client
    previous=set(win32process.EnumProcesses())
    app=win32com.client.DispatchEx('Excel.Application')
    pid=win32process.GetWindowThreadProcessId(app.Hwnd)[1]
    check(pid and pid not in previous and app.Workbooks.Count==0,'not a fresh owned instance')
    book=None
    try:
        app.Visible=True
        if addin:
            path=ROOT/'dist/EngTools.xlam'
            expected=json.loads((ROOT/'dist/BUILD.json').read_text('utf8'))['xlam_sha256']
            check(hashlib.sha256(path.read_bytes()).hexdigest()==expected,'secondary add-in identity')
            book=app.Workbooks.Open(str(path),0,True)
            check(book.IsAddin and Path(book.FullName).resolve()==path.resolve(),'secondary XLAM')
        yield app,pid
    finally:
        if book is not None:book.Close(False)
        if app.Workbooks.Count==0:app.Quit()

def reopen(path,expected):
    standalone_parts(path)
    with fresh() as (app,pid):
        def check_unloaded():
            # Installed is a persistent preference. IsOpen reflects this Excel process.
            check(not any(a.IsOpen for a in app.AddIns2 if 'engtools' in a.Name.lower()),'EngTools loaded')
            check(not any('engtools' in project.Name.lower() for project in app.VBE.VBProjects),'EngTools project loaded')
        check_unloaded()
        prior=app.AutomationSecurity
        doc=None
        try:
            app.AutomationSecurity=3
            doc=app.Workbooks.Open(str(path),0,True,AddToMru=False)
            check_unloaded()
            sh=doc.Worksheets(1)
            check(doc.ReadOnly and not doc.HasVBProject and not doc.LinkSources(1) and not doc.LinkSources(2) and not doc.Connections.Count,'reopen safety')
            check(sh.UsedRange.HasFormula is False and sh.Shapes.Count==expected['charts']>0,'snapshot charts/formulas')
            for address,value,fmt,bold in expected['cells']:
                c=sh.Range(address)
                check(equal(c.Value2,value) and c.NumberFormat==fmt and c.Font.Bold==bold,'snapshot mismatch '+address)
            check(all(pic.Width>100 and pic.Height>70 for pic in sh.Shapes),'empty picture')
            return dict(pid=pid,charts=sh.Shapes.Count,compared=expected['cells'],readability='NOT RUN')
        finally:
            if doc is not None:doc.Close(False)
            app.AutomationSecurity=prior

def persistence(k,root,token,route):
    path=root/{'I05':'Preferences/Favorites.txt','I01':'Presets/P_QA.json','I06':'Preferences/Recent.txt'}[k]
    before=path.read_bytes()
    with fresh(True) as (app,pid):
        wb=app.Workbooks.Add(-4167)
        try:
            sh=wb.Worksheets(1);sh.Name='A'
            wb.Names.Add('_ETValidation','=146438',False)
            image=digest(sh)
            reply=app.Run("'EngTools.xlam'!ValidationAction",k,route,'inspect' if k=='I06' else 'reload',token)
            check(reply=='OK' and wb.Sheets.Count==1 and digest(sh)==image and path.read_bytes()==before,'reload changed state or content '+str(reply))
            return dict(pid=pid,sha256=hashlib.sha256(before).hexdigest())
        finally:wb.Close(False)

def recent(wb,run,token,root,write):
    sh=wb.Worksheets('A')
    previous=digest(sh)
    # Separate production tests using the same isolated profile.
    aux=wb.Application.Workbooks.Add(-4167)
    try:
        aux.Names.Add('_ETValidation','=146438',False)
        source=aux.Worksheets(1);source.Name='A'
        region=write(source,fixture('D08')['rows'])
        initial=digest(source)
        for key in ('D01','D08','D01'):
            source.Activate();region.Select()
            check(run('ValidationAction',key,'feature','',token)=='OK','recent valid '+key)
        source.Activate();region.Select()
        aux.Protect(Structure=True)
        check(run('ValidationAction','D02','feature','',token).startswith('ERROR|'),'recent failure missing')
        check(digest(source)==initial,'recent input changed')
        prefs=(root/'Preferences/Recent.txt').read_text(encoding='utf-8-sig')
        check(prefs=='|D01|D08|A01|E13|','recency or invalid stored data')
        return prefs
    finally:
        aux.Close(False)
        sh.Activate()
        check(digest(sh)==previous,'recent changed source')

def fishbone(sh,run):
    import itertools
    sh.Activate()
    sh.Shapes.AddShape(1,5,150,45,18).Name='KeepQA'
    def geometry():
        shapes=[o for o in sh.Shapes if o.AlternativeText.startswith('EngTools.H04.')]
        boxes=[o for o in shapes if o.Type==17]
        check(len(shapes)==13 and len(boxes)==6 and len({o.AlternativeText for o in shapes})==1,'fishbone ownership')
        check(any('设备偏差' in o.TextFrame2.TextRange.Text and 'Độ lệch' in o.TextFrame2.TextRange.Text for o in boxes),'lost multilingual content')
        for o in boxes:
            text=o.TextFrame2.TextRange
            check(text.BoundHeight<=o.Height+1 and text.BoundWidth<=o.Width+1,'overflow')
        for a,b in itertools.combinations(boxes,2):
            check(a.Left+a.Width<=b.Left or b.Left+b.Width<=a.Left or a.Top+a.Height<=b.Top or b.Top+b.Height<=a.Top,'overlap')
        return [o.ID for o in shapes],[(o.Left,o.Top,o.Width,o.Height) for o in boxes]
    keep=sh.Shapes('KeepQA').ID
    before,boxes=geometry()
    run('ValidationRedraw')
    after,redrawn=geometry()
    check(keep==sh.Shapes('KeepQA').ID and set(before).isdisjoint(after) and boxes==redrawn,f'redraw ownership {before} {after} {boxes} {redrawn}')
    return dict(before=before,after=after,boxes=boxes,unrelated=keep)

def wizard(paired,welch):
    # scipy.stats.ttest_rel(B,A) and ttest_ind(A,B,equal_var=False), 95% CI.
    result={}
    for sh,method,values in [(paired,'Paired B - A',[4,5.65685424949238,4,.004812678330044224,2.036756838522443,5.963243161477557]),
            (welch,'Welch',[-4,-2.5298221281347035,100/17,.04546461897093044,-7.887741643736975,-.11225835626302505])]:
        cells=sh.Range('E2:J2').Value2[0]
        check(all(equal(v,w) for v,w in zip(cells,values,strict=True)),'SciPy '+method)
        note=sh.Range('E5').Value2
        check(note.startswith(method) and 'independent' in note and 'approximately normal' in note,'assumptions')
        result[method]=cells
    return result

def studies(app,run,token,folder,write):
    from excel_contracts import blocks
    result={}
    for i,(q,_,_) in enumerate(blocks('E15')):
        if i not in (0,3,4):continue
        wb=app.Workbooks.Add(-4167)
        try:
            wb.Names.Add('_ETValidation','=146438',False)
            s=wb.Worksheets(1);s.Name='A'
            region=write(s,q['a']['rows']);region.Select()
            before=digest(s)
            answer=run('ValidationAction','E15','capability',json.dumps(q['options']),token)
            check(digest(s)==before,'capability source mutation')
            if i==4:
                check(answer.startswith('ERROR|') and 'limit' in answer.lower() and wb.Sheets.Count==1,'invalid specs not refused')
                result['invalid']='rejected before output'
                continue
            check(answer=='OK','capability '+answer)
            report=wb.Worksheets('A_01')
            reason='Preliminary' if i==0 else 'Signals'
            warning=report.Range('E5')
            check(warning.HasFormula and warning.Value2.startswith('Verdict withheld: '+reason) and warning.Value2==report.Range('E31').Value2,'summary reason')
            check(warning.DisplayFormat.Interior.Color==255+246*256+222*65536 and not warning.EntireRow.Hidden,'warning style')
            path=folder/(reason+'.pdf')
            report.ExportAsFixedFormat(0,str(path))
            check(report.PageSetup.PrintArea=='$E$1:$P$33','study print area')
            result[reason]=pdf_contract(path,['Verdict withheld:',reason,'Study details'],1)
        finally:wb.Close(False)
    return result

def undo_round(app,run,token,write):
    """Never answer the destructive confirmation on behalf of a user."""
    results=[]
    original=(app.DecimalSeparator,app.ThousandsSeparator,app.UseSystemSeparators)
    try:
        for variant in ('referenced','unknown','unrelated','format','farConditional','sourceConditional','positive','locale'):
            if variant=='locale':
                app.UseSystemSeparators=False
                app.ThousandsSeparator=' '
                app.DecimalSeparator=',' if original[0]=='.' else '.'
            wb=app.Workbooks.Add(-4167)
            try:
                sh=wb.Worksheets(1);sh.Name='A'
                wb.Names.Add('_ETValidation','=146438',False)
                write(sh,fixture('I11')['rows']).Select()
                before=digest(sh)
                check(run('ValidationAction','B13','copyData','',token)=='OK','pristine B13')
                copy=wb.Worksheets('A_01')
                wb.Names('_ETValidation').Delete() # Never relax the production name allowlist.
                if variant=='referenced':sh.Range('C3').Formula="='A_01'!B2"
                if variant=='format':copy.Range('A2').IndentLevel=2
                if variant in ('farConditional','sourceConditional'):
                    tested=copy if variant=='farConditional' else sh
                    tested.Range('Z55').FormatConditions.Add(1,3,'=1')
                    check(tested.Range('Z55').FormatConditions.Count==1,'missing remote conditional format')
                if variant=='unknown':
                    for j in range(copy.CustomProperties.Count,0,-1):
                        if copy.CustomProperties.Item(j).Name=='EngTools1Run':copy.CustomProperties.Item(j).Delete()
                target=sh if variant=='unrelated' else copy
                target.Activate()
                if variant in ('positive','locale'):
                    check(run('ValidationUndoAttempt',copy,token)=='RETURNED','pristine undo refused')
                    if wb.Sheets.Count==2:raise Blocked('Owner did not confirm synthetic undo')
                    check(wb.Sheets.Count==1 and digest(sh)==before,'positive undo source')
                else:
                    image=digest(copy),digest(sh)
                    reason=run('ValidationUndoAttempt',target,token)
                    check(reason=='-2147220803|'+run('Tr','Unsafe undo'),'wrong refusal '+str(reason))
                    check(wb.Sheets.Count==2 and image==(digest(copy),digest(sh)),'undo changed workbook')
                if variant in ('farConditional','sourceConditional'):
                    check(tested.Range('Z55').FormatConditions.Count==1,'remote rule changed')
                results.append((variant,app.DecimalSeparator,wb.Sheets.Count))
            finally:wb.Close(False)
    finally:
        app.ThousandsSeparator=' '
        app.DecimalSeparator=original[0];app.ThousandsSeparator=original[1];app.UseSystemSeparators=original[2]
    return results

def offset_audit(app,run,token,details):
    from excel_cases import audit_lane
    for col,width in [(1,2),(4,3)]:
        wb=app.Workbooks.Add(-4167)
        try:
            wb.Names.Add('_ETValidation','=146438',False)
            s=wb.Worksheets(1);s.Name='A'
            zone=s.Range(s.Cells(4,col),s.Cells(7,col+width-1))
            zone.Value2=tuple(tuple(r[:width]) for r in [('X','Y','Flag'),(1,2,0),(2,4,0),(3,6,0)])
            for i in range(5,8):s.Cells(i,col+1).FormulaR1C1='=R[-1]C[-1]*2' if i==6 else '=RC[-1]*2'
            zone.Select()
            original=digest(s)
            check(run('ValidationAction','C01','audit','',token)=='OK','offset audit')
            out=wb.Worksheets('A_01')
            lane=audit_lane(out.Range(out.Cells(1,col),out.Cells(1,col+width+4)).Value2[0],col,width)
            check(out.Cells(2,lane).Value2==s.Cells(6,col+1).Address and out.Cells(3,lane).Value2 is None and digest(s)==original,'offset hit')
            details.setdefault('offsets',[]).append([col,width,lane])
        finally:wb.Close(False)


def check_training(wb,number):
    """Read actual copies independently of payload assembly and the VBA loader."""
    import math
    load=lambda name: json.loads((ROOT/'src'/(name+'.json')).read_text('utf8'))
    records,variants=load('TrainingExamples'),load('SupportingDatasets')
    from large_examples import large_cases, enlarge
    large=large_cases()
    seen={}
    for i in range(1,123):
        sh=wb.Worksheets('A_%02d'%((number-1)*122+i))
        key=sh.Range('A1').Comment.Text()[:3]
        check(key in records and key not in seen,'training identity '+key)
        rec=records[key]
        rows,other=rec['rows'],rec['other']
        if key=='E03':rows=variants['Xbar_R_wide_legacy']
        if key=='E08':rows,other=variants['SPC_phase_I_baseline'],variants['SPC_phase_II_new_readings']
        if key in large:
            rec=enlarge(key,rec,large)
            rows,other=rec['rows'],rec['other']
        setup=rec.get('native_setup',{})
        forms=setup.get('formulas',{})
        for col,block in ((1,rows),(len(rows[0])+3,other)):
            if not block:continue
            region=sh.Range(sh.Cells(1,col),sh.Cells(len(block),col+len(block[0])-1))
            values,formula=region.Value2,region.Formula
            for r,row in enumerate(block):
                for c,want in enumerate(row):
                    addr=chr(64+col+c)+str(r+1)
                    label=key+' '+addr
                    actual=values[r][c]
                    if addr in forms:
                        check(formula[r][c]==forms[addr],label+' formula')
                        if forms[addr] in ('=NA()','=1/0','=VALUE("NG")'):
                            check(actual=={'=NA()':-2146826246,'=1/0':-2146826281,'=VALUE("NG")':-2146826273}[forms[addr]],label+' Excel error')
                        continue
                    want=setup.get('literal_text',{}).get(addr,setup.get('values',{}).get(addr,want))
                    if addr in setup.get('clear',[]):want=None
                    if type(want) in (int,float):
                        check(type(actual) in (int,float) and math.isclose(actual,want,rel_tol=1e-12),label+' numeric')
                    else:check(type(actual)==type(want) and actual==want,label+' literal')
                    if forms and isinstance(formula[r][c],str) and formula[r][c].startswith('='):
                        check(not sh.Range(addr).HasFormula,label+' unexpected formula')
            if not forms:check(region.HasFormula is False,key+' active formula')
        for a in setup.get('merged_ranges',[]):check(sh.Range(a.split(':')[0]).MergeArea.Address.replace('$','')==a,key+' merge')
        for r in setup.get('hidden_rows',[]):check(sh.Rows(r).Hidden,key+' hidden')
        if 'validation' in setup:
            rule=sh.Range('B2:B33').Validation
            check((rule.Type,rule.Operator,str(rule.Formula1),str(rule.Formula2))==(1,1,'1','10'),'A16 validation')
        seen[key]=[len(rows)-1,len(rows[0]),len(other),len(forms)]
    check(set(seen)==set(records),'training IDs')
    return seen
