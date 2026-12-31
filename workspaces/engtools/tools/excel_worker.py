"""Excel COM runs only in this child. The supervisor never waits on a COM read."""
import csv, ctypes, json, os, sys, time, traceback, uuid, shutil
from pathlib import Path
import rc_windows as rc
from rc_verify import form_context
from excel_contracts import boundaries
from excel_cases import properties, BENCH, COMPLETE, audit_input, check, digest, verify, fixture, Blocked

def emit(**payload):
    print(json.dumps(payload,ensure_ascii=True,default=str),flush=True)

def write_grid(s,rows):
    height,width=len(rows),len(rows[0])
    zone=s.Range(s.Cells(1,1),s.Cells(height,width))
    for j in range(width):
        col=[r[j] for r in rows[1:]]
        if any(isinstance(v,str) for v in col) and all(isinstance(v,str) or v is None for v in col):
            zone.Columns(j+1).NumberFormat='@'
        elif any(isinstance(v,str) for v in col):
            for i,v in enumerate(col,2):
                if isinstance(v,str):s.Cells(i,j+1).NumberFormat='@'
    zone.Value2=tuple(map(tuple,rows))
    check(zone.HasFormula is False,'fixture interpreted as formula')
    check(zone.Value2==tuple(map(tuple,rows)),'Excel changed fixture values or types')
    return zone

def evidence(path,name,value):
    path.mkdir(exist_ok=True,parents=True)
    (path/name).write_text(json.dumps(value,ensure_ascii=False,default=str,indent=1),encoding='utf8')

def execute(app,run,job,folder):
    k,kind=job['id'],job['kind']
    details={'checks':[],'phase':'Help rendering and route','action_started':False}
    wb=None
    f=None
    status='FAIL'
    reason=''
    separators=app.UseSystemSeparators,app.DecimalSeparator,app.ThousandsSeparator
    token=uuid.uuid4().hex
    root=Path(os.environ['TEMP'])/('ETQA_'+token)
    root.mkdir()
    (root/'validation.marker').touch()
    try:
        if 'locale' in job:
            check(run('ValidationManual',k,job['locale'])==k,'manual route selection')
        route=run('ValidationRoute',k)
        details['mapped']=route
        if kind=='functional':
            details['bounds']=run('ValidationBounds',k)
            check(k+'|VN|' in details['bounds'] and k+'|ZH|' in details['bounds'],'native bounds')
        check(route==job['route'],'finder route mismatch '+str(route))
        if k=='I07':
            check(run('ValidationSearch','Cpk','E13') and run('ValidationSearch','GRR','F03'),'aliases')
        if k=='I18':
            forms=run('FormSmoke')
            if forms!='OK':check(False,form_context(app)+' '+str(forms))
        details['help_languages']=['en/vi','en/zh-Hans']
        details['phase']='fixture setup'
        if route=='productivity':
            from productivity_cases import exercise
            wb=app.Workbooks.Add(-4167)
            s=wb.Worksheets(1);s.Name='A';wb.Names.Add('_ETValidation','=146438',False)
            details['phase']='productivity production action'
            exercise(app,run,job,root,token,wb,s,details,write_grid)
            details['accepted']=job['case']
            status='PASS'
            return dict(status='PASS',error='',actual=details)
        f=fixture(k,kind=='benchmark')
        if not f:raise Blocked('Finder verified. Production action requires an additional interactive fixture and oracle.')
        wb=app.Workbooks.Add(-4167)
        s=wb.Worksheets(1)
        s.Name='A'
        wb.Names.Add('_ETValidation','=146438',False)
        if k=='B11':
            f['rows'].extend([[prefix+'123',i] for i,prefix in enumerate('=+-@')])
            f['rows'][1][0]='Đỗ, "QA"\n中文'
        if k=='I19':f=fixture('H09')
        linked=k in ('I13','I14') and kind=='functional'
        if linked:f=fixture('E15')
        if kind=='functional' and k=='A09':
            f=dict(rows=[['Lot','Value'],['A',4],['A',0],['A',None],['B',None],['B',7],['B',None],['B',None]],
                   cells=[[i,1,v] for i,v in enumerate([4,0,0,None,7,7,''])])
        if kind=='functional' and k=='A12':
            f=dict(rows=[['Left','Right'],['AA','A'],['A','AB']],params='A|B',
                   cells=[[0,0,'BB'],[0,1,'B'],[1,0,'A'],[1,1,'BB']])
        area=write_grid(s,f['rows'])
        if k in ('B01','B15','I03','I04'):
            src=root/'Input'
            src.mkdir()
            if k.startswith('I'):
                (root/'Presets').mkdir()
                evidence(root/'Presets','P_Weekly.json',dict(version=1,mode='inspect',name='Weekly',options={}))
                shutil.copyfile(Path(__file__).resolve().parents[1]/'tests/fixtures/weekly0.csv',src/'one.csv')
                if k=='I04':
                    (src/'bad.csv').write_text('Bad,Bad\n1,2',encoding='utf8')
                    shutil.copyfile(src/'one.csv',src/'three.csv')
            else:
                (src/'one.csv').write_text('ID,Value\nX,2\nY,3',encoding='utf-8-sig')
                if k=='B01':(src/'two.csv').write_text('Value,ID\n4,Z\n1,a',encoding='utf-8-sig')
        if linked:
            area.Select()
            check(run('ValidationAction','E15','capability','',token)=='OK','linked report creation')
            s=wb.Worksheets('A_01')
            area=s.Range('A1:E101')
            s.Calculate()
            check(s.ChartObjects().Count and s.Range('R10').HasFormula and abs(s.Range('R10').Value2-10)<1e-12,'calculated fixture')
            check(s.Range('H5').Value2.startswith('Verdict withheld:'),'fixture warning')
            details['snapshot']=dict(charts=s.ChartObjects().Count,cells=[[a,s.Range(a).Value2,s.Range(a).NumberFormat,s.Range(a).Font.Bold] for a in ('H1','H5','R10','H31','B2')])
            if k=='I14':
                s.PageSetup.PrintArea='$H$1:$S$33'
                s.PageSetup.Zoom=False
                s.PageSetup.FitToPagesWide=1
                s.PageSetup.FitToPagesTall=1
        if k in ('B08','I13','I19') and not linked:
            s.CustomProperties.Add('EngTools1Data',area.Address)
            s.CustomProperties.Add('EngTools1Run','Synthetic')
            s.CustomProperties.Add('EngTools1Mode','dashboard')
            if k=='I19':s.CustomProperties.Add('EngTools1Schema','8:Sequence11:Measurement')
        if k=='I20':
            s.CustomProperties.Add('EngTools1Run','Synthetic')
            if kind=='functional':
                gone=wb.Worksheets.Add()
                gone.Name='Temporary'
                gone.CustomProperties.Add('EngTools1Run','Disposable')
                s.Activate()
                check('Temporary' in run('ValidationAction',k,route,'',token),'history setup')
                (root/'Presets').mkdir(exist_ok=True)
                (root/'Presets/keep.txt').write_bytes(b'preserve')
                alerts=app.DisplayAlerts
                try:
                    app.DisplayAlerts=False
                    gone.Delete()
                finally:app.DisplayAlerts=alerts
        if k=='I01' and kind=='functional':
            (root/'Presets').mkdir(exist_ok=True)
            (root/'Presets/keep.txt').write_bytes(b'prior preset')
        if k=='I15':
            check(run('ValidationAction','I01','save','',token)=='OK','preset setup')
            prior_preset=(root/'Presets/P_QA.json').read_bytes()
            f['params']='{"version":999,"mode":"settings","name":"QA","options":{}}'
        if k=='I08' and kind=='guard':
            (root/'Preferences').mkdir()
            (root/'Preferences/KeyQ.txt').write_text('E13')
        if k=='E09':
            s.Activate()
            area.Select()
            details['baseline_selection']=app.Selection.Address
            details['baseline_reply']=run('ValidationAction','E01','spc','{"order":"Sequence","unit":"mm","freeze":"yes"}',token)
            check(details['baseline_reply']=='OK','baseline '+str(details['baseline_reply']))
            frozen=wb.Worksheets('A_01')
            details['frozen']=properties(frozen)
            tags=dict(details['frozen'])
            for tag in ('History','Baseline'):
                check(frozen.Range(tags['EngTools1'+tag]).Value2==tuple(map(tuple,f['rows'])),'bad frozen '+tag)
            s.Activate()
            s.Range('A2:B101').ClearContents()
            area=write_grid(s,[['Sequence','Measurement'],[101,42]])
        if kind=='functional' and k in ('A09','A12'):
            anchor=s.Range('B8' if k=='A09' else 'A3')
            anchor.NumberFormat='General'
            anchor.Formula='=""' if k=='A09' else '="A"'
            check(anchor.HasFormula,'formula fixture stored as text')
            if k=='A12':s.Range('C2').Value2='SENTINEL A'
        if kind=='functional' and k=='B13':
            s.Range('A2').NumberFormat='General'
            s.Range('A2').Value2=5
            s.Range('B2').Formula='=A2*2'
            s.Range('B2').NumberFormat='0.000'
            s.Range('B2').FormatConditions.Add(1,5,'=0')
            s.Names.Add('QAAmount',"=A!$B$2")
            s.PageSetup.PrintArea='$A$1:$B$3'
        if k=='I18':s.Range('D2').Formula='=1/2'
        if k=='I11':
            check(run('ValidationAction','B13','copyData','',token)=='OK','undo setup')
            wb.Worksheets('A_01').Range('B2').Value2=5678
            s.Activate()
        audit_input(k,s)
        if kind=='functional' and k=='C01':
            s.Range('B5').Formula='=SUM(B2:B4)'
            s.Range('C2').Formula2='=SEQUENCE(3)'
            s.Calculate()
            check(s.Range('C4').Value2==3,'spill not available')
            area=s.Range('A1:C5')
        if kind=='functional' and k=='H04':
            s.Range('B2').Value2='Độ lệch máy 设备偏差 — '*9
            s.Shapes.AddShape(1,10,80,50,25).Name='Unrelated'
        if k=='C06':
            dependency=app.Workbooks.Add(-4167)
            try:
                dep=dependency.Worksheets(1)
                dep.Name='Rates'
                dep.Range('A1').Value2=25
                dependency.SaveAs(str(root/'rates.xlsx'),51)
                s.Range('B2').Formula="='[rates.xlsx]Rates'!$A$1"
            finally:
                dependency.Close(False)
            s.Activate()
            check('rates.xlsx' in s.Range('B2').Formula.lower() and s.Range('B2').Value2==25,'closed dependency setup')
        import pythoncom
        if f.get('other'):
            aux=wb.Worksheets.Add(pythoncom.Missing,s)
            aux.Name='Lookup'
            write_grid(aux,f['other'])
            if k=='B12' and kind=='functional':
                s.Range('B2').Formula='=2-1'
                aux.Range('B3').Formula='=3-2'
        if kind=='functional' and k in ('B09','C07'):
            if k=='B09':aux.Name="O'Brien"
            else:
                s.Columns(1).Hidden=True
                s.Range('A1:B4').AutoFilter(1,'<>1')
                s.Rows(3).Hidden=True
                s.Range('B3').ClearContents()
                check(s.FilterMode and s.Range('A2').Value2==1 and s.Range('A3').Value2==2 and
                      s.Rows(2).Hidden and s.Rows(3).Hidden and not s.Rows(4).Hidden,'C07 fixture precondition')
            for name,state in [('HiddenQA',0),('PrivateQA',2)]:
                extra=wb.Worksheets.Add()
                extra.Name=name
                extra.Visible=state
            s.Activate()
        if kind=='functional' and k=='C09':s.Range('B2:B4').NumberFormat='$0.00'
        if kind=='functional' and k=='C12':
            s.Range('B2:B4').ClearContents()
            s.Range('B3').Formula='=1/0'
        if k=='B14':
            hidden=wb.Worksheets.Add(pythoncom.Missing,s)
            hidden.Name='Protected'
            hidden.Range('A1').Value2='untouched'
            hidden.Protect()
            hidden.Visible=2
            s.Protect()
        if (kind=='guard' or k=='I10') and k not in ('E09','I11'):
            prior=wb.Worksheets.Add(pythoncom.Missing,s)
            prior.Name='A_01'
            prior.Range('A1').Value2='preserve'
            if kind=='guard':wb.Protect(pythoncom.Missing,True)
        if k=='E09' and kind=='guard':wb.Protect(pythoncom.Missing,True)
        app.Calculate()
        original={sh.Name:digest(sh) for sh in wb.Worksheets}
        details.update(initial=original,shape=[len(f['rows']),len(f['rows'][0])])
        if k in ('B10','I14','I13') and kind!='guard':
            sentinel=root/'Output'
            sentinel.mkdir(exist_ok=True)
            suffix='.xlsx' if k=='I13' else '.pdf'
            stem=s.Name if k=='I13' else Path(wb.Name).stem+'_'+s.Name
            sentinel=sentinel/(stem+suffix)
            sentinel.write_bytes(b'preserve sentinel')
            details['sentinel']=sentinel.name
            snapshot_hashes={}
        if k in ('B10','I14') and kind!='guard':
            def pages():
                return [(t.Name,t.PageSetup.PrintArea,t.PageSetup.Orientation,t.PageSetup.Zoom,t.PageSetup.FitToPagesWide,t.PageSetup.FitToPagesTall) for t in wb.Worksheets]
            page_snapshot=pages()
            pdf_hashes={}
        for number in range(1,4 if k=='I13' and kind=='repeat' else 3 if kind=='repeat' else 2):
            if number==2:
                mark=',' if separators[1]=='.' else '.'
                app.UseSystemSeparators=False
                app.ThousandsSeparator=' '
                app.DecimalSeparator=mark
                details['second_decimal']=app.DecimalSeparator
                check(details['second_decimal']==mark,'decimal change')
            if number==3 and k=='I13':
                app.ThousandsSeparator=' '
                app.DecimalSeparator=separators[1]
                app.ThousandsSeparator=separators[2]
                app.UseSystemSeparators=separators[0]
            if number==2 and k=='A07':
                # Exercise a genuine change on the first copy, never write to A.
                prior=wb.Worksheets('A_01')
                prior.Range('B2').NumberFormat='@'
                prior.Range('B2').Value2='2,5'
                original['A_01']=digest(prior)
                f=dict(f,cells=[[0,0,'001'],[0,1,2.5]])
            if number==2 and k in ('A06','A07','D01','D07','D10','G04','H02','H12'):
                s=wb.Worksheets('A_01')
                area=s.Range(area.Address)
                details['repeat_source']=s.Name
            s.Select(True)
            if k in ('B02','B10'):
                wb.Worksheets('Lookup').Select(False)
                details['tab_order']=[sh.Name for sh in wb.Worksheets]
                if k=='B02' and number==2:wb.Worksheets('A_01').Select(False)
                details['selected_order']=[sh.Name for sh in wb.Windows(1).SelectedSheets]
                if k=='B02':
                    order=[name for name in details['tab_order'] if name in details['selected_order'] and name in ('A','Lookup')]
                    check(sorted(order)==['A','Lookup'],'missing eligible source')
                    details.setdefault('source_orders',[]).append(order)
                    f=dict(f,source_order=order)
                check(wb.ActiveSheet.Name=='A' and wb.Windows(1).SelectedSheets.Count==(3 if k=='B02' and number==2 else 2),'sheet grouping')
            area.Select()
            if k=='A11':s.Range('A2:A6').Select()
            if k=='B13' and kind=='functional':
                s.Range('B2').Formula='=D2+1'
                s.Calculate()
                invalid_source=digest(s)
                rejected=run('ValidationAction',k,route,'',token)
                details['outside_formula']=rejected
                check(rejected.startswith('ERROR|') and 'Cleanup cannot preserve' in rejected,'outside formula accepted')
                check(wb.Sheets.Count==1 and digest(s)==invalid_source,'formula rejection changed source')
                s.Range('B2').Formula='=A2*2'
                s.Calculate()
                s.Range('A1:A3').Select()
                rejected=run('ValidationAction',k,route,'',token)
                details['incomplete_scope']=rejected
                check(rejected.startswith('ERROR|') and 'Cleanup selection' in rejected,'partial local name or print area accepted')
                check(wb.Sheets.Count==1 and digest(s)==original['A'],'cleanup preflight changed source')
                area.Select()
            if kind=='guard' and k in ('A01','A11'):
                app.Union(s.Range('A1'),s.Range('A3')).Select()
            if k=='B08' and kind!='guard':
                if number==2:f['params']='QB'
                invalid='QA' if number==2 else 'bad/name'
                before=wb.Sheets.Count
                rejected=run('ValidationAction',k,route,invalid,token)
                details.setdefault('alias_guards',[]).append(rejected)
                check(rejected.startswith('ERROR|') and run('Tr','Invalid settings') in rejected and wb.Sheets.Count==before,'alias preflight')
            if k=='B04' and kind=='functional':
                lookup=wb.Worksheets('Lookup')
                lookup.Range('A2:B3').Value2=(('B',2),('A',1))
                details['reorder']=run('ValidationAction',k,route,'',token)
                check(details['reorder']=='OK','reorder rejected')
                reordered=wb.Worksheets('A_01')
                check(all(reordered.Cells(2,c).Value2 is None for c in (5,13,17)),'reorder generated differences')
                original['A_01']=digest(reordered)
                lookup.Range('A2:B3').Value2=tuple(map(tuple,f['other'][1:]))
                s.Activate()
                area.Select()
            if k=='A10' and kind=='functional':
                s.Range('A1:A3').Select()
                sample=s.Range('A1:A3')
                details['partial_merge']=dict(selection=app.Selection.Address,requested=sample.Address,merged=s.Range('A2').MergeArea.Address)
                rejection=run('ValidationPartialMerge')
                details['partial_merge']['reply']=rejection
                check(rejection=='ERROR|'+run('Tr','Selection crosses table boundary.'),'partial merge accepted or unexpected rejection')
                check(wb.Sheets.Count==1 and digest(s)==original['A'] and s.Range('A2').MergeArea.Address=='$A$2:$B$3','partial merge changed source')
                area.Select()
            if k=='C10' and kind=='guard':
                s.Range('A1:A4').Select()
                rejection=run('ValidationAction',k,route,'',token)
                details['empty_formula_reply']=rejection
                check(rejection.startswith('ERROR|') and run('Tr','No matches') in rejection,'expected no-formula feedback')
                area.Select()
            if k=='I08' and number==2:f=dict(f,params='R=E13')
            if k=='I11':wb.Worksheets('A_01').Activate()
            if k in ('C01','C07'):details['selected_bounds']=[app.Selection.Column,app.Selection.Columns.Count]
            expected_count=wb.Sheets.Count
            start=time.perf_counter()
            cancel=kind=='guard' and k in ('B09','B10','B11','B14','I01','I02','I05','I06','I07','I09','I10','I13','I14','I16','I17','I18','I20')
            before_state=(app.EnableEvents,app.ScreenUpdating,app.Calculation,app.DisplayAlerts)
            details['phase']='cancellation' if cancel else 'production action'
            details['action_started']=True
            if k=='I13':details.setdefault('focus',[]).append([number,app.DecimalSeparator,run('ValidationFocus')])
            prior_status=app.StatusBar
            prior_security=app.AutomationSecurity
            if cancel:reply=run('ValidationCancel',k)
            else:reply=run('ValidationAction',k,route,str(f.get('params','')),token)
            if k=='I13':details['focus'][-1].append(run('ValidationFocus'))
            check(app.StatusBar==prior_status and app.AutomationSecurity==prior_security,'status or macro security changed')
            if not str(reply).startswith('ERROR|'):details['phase']='output verification'
            app.Calculate()
            details.setdefault('action_seconds',[]).append(round(time.perf_counter()-start,4))
            details.setdefault('replies',[]).append(reply)
            check(before_state==(app.EnableEvents,app.ScreenUpdating,app.Calculation,app.DisplayAlerts),'Excel state not restored')
            check(app.Workbooks.Count==1,'unexpected workbook count after action')
            if k=='C06':check(not (root/'~$rates.xlsx').exists(),'dependency open')
            for name,old in original.items():
                check(digest(wb.Worksheets(name))==old,'prior sheet changed '+name)
            if cancel:
                check(reply=='CANCELLED' and wb.Sheets.Count==expected_count and not (root/'Output').exists(),'cancel changed workbook or files')
                break
            if k in ('I11','I15') or (k=='I08' and kind=='guard'):
                check(reply.startswith('ERROR|') and wb.Sheets.Count==expected_count,'rejection required')
                if k=='I11':check(run('Tr','Unsafe undo') in reply,'unexpected undo failure')
                if k=='I15':
                    check((root/'Presets/P_QA.json').read_bytes()==prior_preset,'preset overwritten')
                    check('version' in reply.lower() or run('Tr','Unsupported preset version') in reply,'wrong preset rejection')
                    if kind=='repeat':
                        outcome=run('ValidationAction',k,route,'roundtrip',token)
                        check(outcome=='OK','settings transfer '+outcome)
                        prior=json.loads((root/'Presets/P_Transfer.json').read_text(encoding='utf-8-sig'))
                        check(prior['mode']=='settings' and prior['version']==2 and prior['options']['decimal'] in ('.',','),'settings schema')
                        details.setdefault('transfers',[]).append(prior)
                        check(prior==details['transfers'][0],'locale changed settings')
                        invalid=dict(prior,options=dict(prior['options'],unexpected='x'))
                        rejection=run('ValidationAction',k,route,json.dumps(invalid),token)
                        check(rejection.startswith('ERROR|') and 'unexpected' in rejection,'unknown setting accepted')
                        check(json.loads((root/'Presets/P_Transfer.json').read_text(encoding='utf-8-sig'))==prior,'settings overwritten')
                        check((root/'Presets/P_QA.json').read_bytes()==prior_preset and digest(s)==original['A'],'settings test changed source')
                        continue
                if k=='I08':check((root/'Preferences/KeyQ.txt').read_text()=='E13','binding overwritten')
                if kind=='repeat' and number==2:
                    if k=='I11':
                        wb.Close(False);wb=None
                        details['undo']=rc.undo_round(app,run,token,write_grid)
                        check([(v,n) for v,sep,n in details['undo']]==[('referenced',2),('unknown',2),('unrelated',2),('format',2),('farConditional',2),('sourceConditional',2),('positive',1),('locale',1)],'undo evidence incomplete')
                        check(details['undo'][-1][1]!=details['undo'][-2][1],'undo locale not changed')
                    else:raise Blocked('This negative fixture does not prove successful repeat')
                continue
            if kind=='guard':
                check(wb.Sheets.Count==expected_count,'guard added a sheet')
                check(isinstance(reply,str) and reply.startswith('ERROR|') and reply.split('|')[-1].strip(),'missing guard feedback')
                guard_text=job['guard_text']
                check(guard_text in reply,'unexpected error instead of guard: '+reply)
                break
            if k in ('B09','I20','I09','I10'):
                check('A!' in reply if k in ('I09','I10') else 'A   ' in reply,'missing target')
                if kind=='functional' and k=='B09':
                    check("'O''Brien'!$A$1" in reply and 'HiddenQA' not in reply and 'PrivateQA' not in reply,'visibility or quoting')
                    for i,name in enumerate([sh.Name for sh in wb.Worksheets if sh.Visible==-1],1):
                        s.Activate()
                        check(run('ValidationAction',k,route,str(i),token)==reply and wb.ActiveSheet.Name==name and app.Selection.Address=='$A$1','navigation '+name)
                    s.Activate()
                    check(all(digest(wb.Worksheets(n))==v for n,v in original.items()),'navigation mutation')
                if kind=='functional' and k=='I20':
                    check('Temporary   Unavailable' in reply,'missing output not marked')
                    run('ValidationAction',k,route,'0',token)
                    after=run('ValidationAction',k,route,'',token)
                    check('Temporary' not in after and 'A   ' in after and digest(s)==original['A'],'history clear damaged active data')
                    check((root/'Presets/keep.txt').read_bytes()==b'preserve','saved records removed')
                    details['after_clear']=after
                check(wb.Sheets.Count==expected_count and not (root/'Output').exists(),'preview mutated workbook')
                continue
            check(reply=='OK','production action returned '+str(reply))
            if k in ('B10','B11','I14','I13'):
                ext={'I13':'xlsx','B11':'csv'}.get(k,'pdf')
                paths=list((root/'Output').glob('*.'+ext))
                if k!='B11':
                    check(sentinel.read_bytes()==b'preserve sentinel' and sentinel in paths,'sentinel changed')
                    paths.remove(sentinel)
                    for path in paths:
                        checksum=rc.hashlib.sha256(path.read_bytes()).hexdigest()
                        check(snapshot_hashes.setdefault(path.name,checksum)==checksum,'file overwritten')
                    check(set(snapshot_hashes)=={path.name for path in paths},'prior export removed')
                check(len(paths)==number*(2 if k=='B10' else 1),'file count')
                for path in paths:
                    if ext=='csv':
                        check(path.read_bytes().startswith(b'\xef\xbb\xbf'),'BOM')
                        with path.open(encoding='utf-8-sig',newline='') as stream:
                            parsed=list(csv.reader(stream))
                            check(parsed[1][0]==f['rows'][1][0],'CSV round trip')
                            check([r[0] for r in parsed[3:]]==["'"+prefix+"123" for prefix in '=+-@'],'unsafe CSV text')
                    elif ext=='pdf':
                        import hashlib,re
                        blob=path.read_bytes()
                        check(blob.startswith(b'%PDF-') and b'%%EOF' in blob[-1024:],'incomplete PDF')
                        current=hashlib.sha256(blob).hexdigest()
                        check(pdf_hashes.setdefault(path.name,current)==current,'overwritten PDF')
                        check(pages()==page_snapshot,'PageSetup changed')
                        details.setdefault('pdf',{})[path.name]=dict(sha256=current,pages=len(re.findall(rb'/Type\s*/Page\b',blob)))
                        folder.mkdir(exist_ok=True,parents=True)
                        shutil.copyfile(path,folder/path.name)
                        if kind=='functional':
                            words=['Capability','Verdict withheld:','Normality'] if k=='I14' else ['ID','Value','Y','3']
                            if k=='B10' and 'Lookup' not in path.name:words+=['X','2']
                            details['pdf'][path.name]=rc.pdf_contract(path,words,1)
                    else:
                        import zipfile
                        folder.mkdir(exist_ok=True,parents=True)
                        shutil.copyfile(path,folder/path.name)
                        rc.standalone_parts(path)
                        with zipfile.ZipFile(path) as z:
                            check(not any('externalLink' in n or 'vbaProject' in n for n in z.namelist()),'linked standalone')
                details['files']=[p.name for p in paths]
                if k=='B10' and kind=='functional':
                    # Exercise the actual final commit with an existing target, not only FreeFileName.
                    s.Select(True)
                    refusal=run('ValidationPdfCollision',s,token,sentinel.name)
                    check(refusal=='-2147220803|SavePdf|Export destination exists, locked or unavailable','unexpected no-clobber result '+str(refusal))
                    check(sentinel.read_bytes()==b'preserve sentinel' and not any(x.is_dir() for x in sentinel.parent.iterdir()),'commit cleanup')
                    details['SEC-02']='existing destination refused, sentinel preserved, stage removed'
                continue
            if k=='B14':
                check(wb.ActiveSheet.Name=='Lookup' and wb.Sheets.Count==expected_count,'navigation')
                check(hidden.Visible==2 and hidden.ProtectContents and s.ProtectContents,'changed protected sheet')
                continue
            if k in ('I01','I02','I05','I06','I07','I08','I16','I17','I18'):
                if k in ('I01','I02'):
                    data=json.loads((root/'Presets/P_QA.json').read_text(encoding='utf-8-sig'))
                    check(data['mode']=='dashboard' and set(data)=={'mode','name','options','version'},'preset payload')
                if k=='I02' and kind=='functional':
                    options=data['options']
                    check(options['measure']=='Measurement' and options['order']=='Sequence','saved header mapping')
                    def dashboard(rows):
                        req=dict(op='run',mode='dashboard',options=options,a=dict(rows=rows))
                        return run('ValidationBlock',json.dumps(req),1)
                    matrix=[['Sequence','Measurement']]+[[i,i] for i in range(1,101)]
                    first=dashboard(matrix)
                    second=dashboard([row[::-1] for row in matrix])
                    check(not first.startswith('!') and first==second and 'n50.5' in first,'preset remap')
                    bad=dashboard([row[:1] for row in matrix])
                    check(bad.startswith('!') and 'Measurement' in bad,'missing measure')
                    details['remapped_mean']=50.5
                if k=='I05':check((root/'Preferences/Favorites.txt').read_text()=='|H09|A04|','two distinct pins')
                if kind=='functional' and k in ('I01','I05'):
                    if k=='I01':
                        check((root/'Presets/keep.txt').read_bytes()==b'prior preset','prior preset changed')
                        check(data['name']=='QA' and data['version']==2 and isinstance(data['options'],dict),'preset version')
                        check(not any(t in json.dumps(data).lower() for t in ('secret','password','\\','readings','://')),'private preset fields')
                    details['restart_proof']=rc.persistence(k,root,token,route)
                if k=='I06':check((root/'Preferences/Recent.txt').read_text()=='|A01|E13|','recent')
                if k=='I06' and kind=='functional':
                    details['action_order']=rc.recent(wb,run,token,root,write_grid)
                    details['restart_proof']=rc.persistence(k,root,token,route)
                if k=='I08':
                    prefs=root/'Preferences'
                    if number==2:check((prefs/'KeyR.txt').read_text()=='E13','second valid binding')
                    for invalid in ('Q=E13','Ctrl+C=H09','^V=H09'):
                        rejection=run('ValidationAction',k,route,invalid,token)
                        check(rejection.startswith('ERROR|') and run('Tr','Invalid settings') in rejection,'shortcut rejection')
                    check((prefs/'KeyQ.txt').read_text()=='H09' and len(list(prefs.glob('Key*.txt')))==number,'shortcut overwritten')
                    check(digest(s)==original['A'],'shortcut changed workbook')
                if k=='I18':
                    check(s.Range('D2').Formula=='=1/2' and s.Range('D2').Value2==.5,'formula changed')
                    check(app.DecimalSeparator==(separators[1] if number==1 else mark),'language changed decimal')
                if k=='I16':
                    record=json.loads(next((root/'Logs').glob('*.jsonl')).read_text(encoding='utf-8-sig').splitlines()[-1])
                    check(record['version']=='1.0' and record['step']=='controlled-error' and record['error']==701 and set(record)=={'module','run','step','version','timestamp','error','count'},'audit redaction')
                    details['record']=record
                if k=='I17':
                    check(wb.Sheets.Count==expected_count+122,'missing sample workbooks')
                    details.setdefault('training',[]).append(rc.check_training(wb,number))
                    details.setdefault('loaded_examples',[]).append(122)
                    if number==(2 if kind=='repeat' else 1):
                        wb.Close(False);wb=None
                        manual_workflows(app,run,job,folder,details)
                continue
            if k in ('A01','A11'):
                check(wb.Sheets.Count==expected_count,'selection created sheets')
                addresses=[c.Address for c in app.Selection.Cells]
                if k=='A11':
                    check([bool(s.Rows(i).Hidden) for i in range(2,7)]==[False,True,False,True,False],'row visibility changed')
                details['selection']=addresses
                check(addresses==(['$A$2','$A$5'] if k=='A01' else ['$A$2','$A$4','$A$6']),'wrong selection')
                continue
            check(wb.Sheets.Count==expected_count+1,'expected exactly one working copy')
            target=wb.Worksheets('A_%02d'%(number+int(k=='E09' or (k=='B04' and kind=='functional'))))
            check(target.UsedRange.CountLarge>1,'empty output')
            details['output']=target.Name
            if k=='A10':check(s.Range('A2').MergeArea.Address=='$A$2:$B$3','source merge changed')
            if kind=='functional' and k in ('A05','B07','C01','C07','E13','E15','F03','H04','I03'):
                details['navigation']=dict(sheet=wb.ActiveSheet.Name,selection=app.Selection.Address,visible=app.ActiveWindow.VisibleRange.Address)
                check(wb.ActiveSheet.Name==target.Name and app.Intersect(app.Selection,app.ActiveWindow.VisibleRange) is not None,'result not visible')
            if kind=='functional' and k=='E15':
                folder.mkdir(exist_ok=True,parents=True)
                check(target.Range('H5').HasFormula and target.Range('H5').Value2==target.Range('H31').Value2 and target.Range('H5').Value2.startswith('Verdict withheld:'),'visible withheld summary')
                check(target.PageSetup.PrintArea=='$H$1:$S$33' and target.PageSetup.FitToPagesWide==1,'capability report print bounds')
                check(target.Range('H3').DisplayFormat.Interior.Color==241+246*256+250*65536,'withheld metric must be neutral')
                target.ExportAsFixedFormat(0,str(folder/'verdict.pdf'))
                details['verdict']=rc.pdf_contract(folder/'verdict.pdf',['Capability','Verdict withheld:','Normality','Study details'],1)
                details['studies']=rc.studies(app,run,token,folder,write_grid)
                target.Activate()
            if kind=='functional' and k=='H04':
                details['redraw']=rc.fishbone(target,run)
                folder.mkdir(exist_ok=True,parents=True)
                target.ExportAsFixedFormat(0,str(folder/'fishbone.pdf'))
            if kind=='functional' and k=='I19':
                report=target.Range('H2:H5').Value2
                s.Activate()
                area.Select()
                check(run('ValidationAction',k,route,'',token)=='OK','refresh failed')
                again=wb.Worksheets('A_02')
                check(again.Range('H2:H5').Value2==report and wb.Sheets.Count==3,'non-idempotent refresh')
                s.Activate()
                previous=s.Range('B1').Value2
                try:
                    s.Range('B1').Value2='Renamed'
                    rejected=run('ValidationAction',k,route,'',token)
                    check(rejected.startswith('ERROR|') and run('Tr','Remap changed columns before refreshing.') in rejected and wb.Sheets.Count==3,'missing remap')
                finally:s.Range('B1').Value2=previous
                details['refresh']=report
            verify('H09' if k=='I19' else k,target,f,details)
            if kind=='functional' and k=='B12':
                check(target.Range('W2:X2').Value2==(('=2-1','=3-2'),) and target.Range('AA2:AB2').Value2==((1,1),),'formula delta evidence')
                s.Activate()
                area.Select()
                try:
                    s.Range('B3').Value2=8
                    rejected=run('ValidationAction',k,route,'',token)
                    check(rejected.startswith('ERROR|') and run('Tr','Original drift') in rejected and wb.Sheets.Count==expected_count+1,'drift not blocked')
                finally:s.Range('B3').Value2=2
            if kind=='functional' and k=='C01':
                check([v for v in details['hits'] if v]==['$B$3'],'spill or total flagged')
                details['spill']=s.Range('C2:C4').Value2
                check(target.Range('I2:J2').Value2==((1,1),),'single finding count')
                check(target.Range('G2').Value2=='Different formula' and target.Range('H2').Value2=='=R[-1]C[-1]*2','C01 evidence')
                rc.offset_audit(app,run,token,details)
            if kind=='functional' and k in ('C10','C11'):
                formulas=[[2,1,'=B2'],[2,2,'=A2'],[3,1,'=INDIRECT("A2")'],[4,1,"='[absent.xlsx]A'!A1"]]
                if k=='C10':formulas=[[2,1,'=Table1[Amount]']]
                raw=run('ValidationReferences',json.dumps(dict(op='references',mode='trace' if k=='C11' else 'absolute',top=1,left=1,right=3,bottom=5,formulas=formulas)))
                details['references']=raw
                if k=='C10':check('Unsupported reference' in raw and raw.startswith('!'),'structured reference accepted')
                else:
                    unresolved=json.loads(raw)['unresolved']
                    check(len(unresolved)==4 and sum('Cycle' in t[2] for t in unresolved)==2 and sum('Unknown' in t[2] for t in unresolved)==2,'cycle or unknown edge')
            if kind=='functional' and k=='H08':
                s.Activate()
                extra=app.Workbooks.Add(-4167)
                try:
                    extra.Names.Add('_ETValidation','=146438',False)
                    source=extra.Worksheets(1)
                    source.Name='A'
                    matrix=write_grid(source,[['Week','Count','Volume'],[1,1,2],[1,1,8],[3,2,20]])
                    matrix.Select()
                    check(run('ValidationAction',k,route,'',token)=='OK','week chart')
                    week=extra.Worksheets('A_01')
                    check(week.Range('G2:G4').Value2==((.2,),(None,),(.1,)) and week.ChartObjects(1).Chart.DisplayBlanksAs==1,'missing week not a gap')
                finally:extra.Close(False)
            if kind=='functional' and k=='B15':
                paths=list((root/'Output').glob('*.xlsx'))
                check(len(paths)==1,'conversion count')
                prior=app.AutomationSecurity
                rc.standalone_parts(paths[0])
                reopened=None
                try:
                    app.AutomationSecurity=3
                    reopened=app.Workbooks.Open(str(paths[0]),0,True)
                    region=reopened.Worksheets(1).Range('A1:B3')
                    check(not reopened.HasVBProject and not reopened.LinkSources(1) and region.HasFormula==False,'unsafe conversion')
                    check(region.Value2==(('ID','Value'),('X','2'),('Y','3')),'CSV text preservation')
                    details['reopened']=region.Value2
                finally:
                    app.AutomationSecurity=prior
                    if reopened is not None:reopened.Close(False)
                for ext in ('xlsm','bin'):
                    sentinel=root/'Input'/('reject.'+ext)
                    sentinel.write_bytes(b'synthetic unsupported input')
                    s.Activate()
                    result=run('ValidationAction',k,route,'',token)
                    check(result.startswith('ERROR|') and sentinel.name in result and wb.Sheets.Count==expected_count+1 and list((root/'Output').glob('*.xlsx'))==paths,'unsupported conversion')
                    sentinel.unlink()
            if kind=='functional' and k=='C07':
                findings=[(r[4],r[5]) for r in target.UsedRange.Value2[1:] if r[5]]
                flags={v for _,v in findings}
                check(target.Range('H2:I2').Value2==((6,10),),'distinct affected cells and findings')
                check(sorted(findings)==sorted([(f'$A${i}','Hidden column') for i in range(1,5)]+
                    [(f'${col}${i}',label) for col in 'AB' for i,label in [(2,'Filtered row'),(3,'Manually hidden row')]]+
                    [('HiddenQA','Hidden sheet'),('PrivateQA','VeryHidden')]),'visibility matrix '+str(findings))
                check(s.FilterMode and s.Columns(1).Hidden and [bool(s.Rows(i).Hidden) for i in (2,3,4)]==[True,True,False],'visibility changed')
                check({'Filtered row','Manually hidden row','Hidden column','Hidden sheet','VeryHidden'}<=flags,'visibility classes '+str(flags))
            if kind=='functional' and k=='C12':
                check(target.Range('E2:E3').Value2==(('$B$3',),('$B$3',)) and target.Range('H2:I2').Value2==((1,2),),'distinct flags')
                check(target.Range('F2').Value2.startswith('Error') and target.Range('F3').Value2.startswith('Numeric literal'),'wrong flags')
                for i in [2,3]:
                    link=target.Cells(i,5).Hyperlinks.Item(1)
                    check(link.SubAddress=="'A_01'!$B$3" and not link.Address,'unsafe jump')
            if kind=='functional' and k=='C09':
                for row in (2,3,4):
                    check(target.Cells(row,2).NumberFormat==s.Cells(row,2).NumberFormat and target.Cells(row,2).Value2==s.Cells(row,2).Value2,'lost currency format')
                prior=app.Calculation
                s.Activate()
                try:
                    app.Calculation=-4135
                    check('automatic mode' in run('ValidationAction',k,route,'',token),'stale calculation permitted')
                finally:app.Calculation=prior
                oldFormula=s.Range('B2:B4').Formula
                s.Range('B2:B4').ClearContents()
                s.Range('B2:B4').FormulaArray='=A2:A4*2'
                try:
                    s.Range('B2:B3').Select()
                    check('Array formula' in run('ValidationAction',k,route,'',token) and wb.Sheets.Count==expected_count+1,'array edit permitted')
                finally:
                    s.Range('B2:B4').ClearContents()
                    s.Range('B2:B4').Formula=oldFormula
                    s.Calculate()
                check(s.Range('B2').Formula=='=A2*2' and area.Rows.Count==4,'source formula lost')
            if kind=='functional' and k in ('A09','A12'):
                copied=target.Range(anchor.Address)
                check(copied.HasFormula and copied.Formula==anchor.Formula,'lost formula on working sheet')
                if k=='A12':
                    check(s.Range('C2').Value2=='SENTINEL A' and not s.Range('C2').HasFormula,'source sentinel changed')
                    check(target.Range('C2').Value2==run('Tr','output.source')+' / A' and not target.Range('C2').HasFormula,'wrong source label')
                    check(target.Range('A2:B3').Value2==(('AA','A'),('A','AB')),'working input changed')
                    check(target.Range('E2:F3').Value2==(('BB','B'),('A','BB')),'literal replacement outside contract')
                    check(not any(isinstance(v,str) and 'SENTINEL' in v for row in target.UsedRange.Value2 for v in row),'out-of-scope text copied')
            if kind=='functional' and k=='B13':
                check(s.Range('B2').FormatConditions.Count==1 and s.Range('B2').NumberFormat=='0.000','original formatting changed')
                for tab in (s,target):
                    check(tab.Range('B2').Formula=='=A2*2' and tab.Range('B2').Value2==10,'formula retention '+tab.Name)
                    check(tab.PageSetup.PrintArea=='$A$1:$B$3','print area retention '+tab.Name)
                    named=tab.Range('QAAmount')
                    check(named.Parent.Name==tab.Name and named.Address=='$B$2','named range retention '+tab.Name)
                check(target.Range('B2').FormatConditions.Count==0,'copy still has conditional formatting')
                check(target.Range('B2').NumberFormat=='General','copy still has source formatting')
                target.Activate()
                protected=digest(target)
                undo=run('ValidationAction','I11','undoOutput','',token)
                details['unsafe_undo']=undo
                check(undo.startswith('ERROR|') and run('Tr','Unsafe undo') in undo,'rich cleanup eligible for undo')
                check(wb.Sheets.Count==2 and digest(target)==protected and digest(s)==original['A'],'unsafe undo changed a sheet')
                target.Range('A2').Value2=6
                target.Calculate()
                check(target.Range('QAAmount').Value2==12 and s.Range('QAAmount').Value2==10,'cleanup formula not isolated')
                check(digest(s)==original['A'],'editing cleanup copy changed source')
            if kind=='functional' and k=='G01':
                saved=digest(target)
                s.Activate()
                area.Select()
                result=run('ValidationAction',k,route,'independent',token)
                check(result=='OK' and wb.Sheets.Count==3,'Welch action')
                welch=wb.Worksheets('A_02')
                expected=dict(fixture('G03'))
                check(expected['rows']==f['rows'],'different wizard input')
                expected['cells']=expected['cells']+[[0,0,-4],[0,1,-4/(2.5**.5)],[0,2,100/17]]
                verify('G03',welch,expected,details)
                details['scipy']=rc.wizard(target,welch)
                s.Activate();area.Select()
                check(run('ValidationAction',k,route,'cancel',token).startswith('ERROR|18|'),'method cancellation')
                check(run('ValidationCancel','G01')=='CANCELLED' and wb.Sheets.Count==3,'wizard cancellation')
                check(digest(target)==saved and digest(s)==original['A'],'wizard changed previous inputs')
            if k=='I12':
                check(target.Range('A102').Value2==run('Tr','LiveDependency'),'missing live formula warning')
            if k=='F16':
                check(target.Range('O2').HasFormula,'missing diagnostic formula')
                # Hold operator fixed and vary readings by trial to isolate repeatability.
                target.Range('D2:D91').Value2=tuple((10*i+t,) for i,j,t,v in f['rows'][1:])
                target.Calculate()
                check(target.Range('H2').Value2>target.Range('H3').Value2+target.Range('H4').Value2,'EV should dominate')
                details['diagnosis']=target.Range('O2').Value2
                check(details['diagnosis']==run('Tr','RepeatabilityReview'),'incorrect EV guidance')
            for name,old in original.items():
                check(digest(wb.Worksheets(name))==old,'edit leaked to '+name)
            original[target.Name]=digest(target)
            if k=='E09':
                expected=tuple(map(tuple,f['rows']))+((101,42),)
                history=target.Range(dict(properties(target))['EngTools1History'])
                check(history.Value2==expected,'history append mismatch')
                if kind=='functional':
                    for x in (42,43):
                        s.Activate()
                        s.Range('B2').Value2=x
                        area.Select()
                        outcome=run('ValidationAction',k,route,'A_02',token)
                        details.setdefault('updates',[]).append(outcome)
                        if x==42:
                            check(outcome=='OK' and wb.Sheets.Count==4,'duplicate update')
                            duplicate=wb.Worksheets('A_03')
                            check(duplicate.Range(dict(properties(duplicate))['EngTools1History']).Value2==expected,'duplicate appended')
                            original[duplicate.Name]=digest(duplicate)
                        else:
                            check('Existing reading changed' in outcome and wb.Sheets.Count==4,'changed history must require review')
                    s.Range('B2').Value2=42
                    check(all(digest(wb.Worksheets(n))==v for n,v in original.items()),'history changed')
            if kind=='benchmark':
                import win32process
                details['working_set_bytes']=win32process.GetProcessMemoryInfo(job['handle'])['WorkingSetSize']
        if kind=='functional':
            boundaries(k,run,details)
            if k=='I04':
                log={r[0]:r[1:5] for r in target.Range('A2:E4').Value2}
                with (root/'Input/one.csv').open(encoding='utf-8-sig') as stream:count=len(list(csv.reader(stream)))-1
                check(set(log)=={'one.csv','bad.csv','three.csv'} and log['bad.csv'][0]==0 and log['bad.csv'][3],'bad file missing')
                check(log['one.csv'][0]==log['three.csv'][0]==count and target.Cells(1+2*count,8).Value2 is not None and target.Cells(2+2*count,8).Value2 is None,'batch reconciliation')
                details['file_log']=log
            if k=='I03':
                s.Activate()
                (root/'Input/one.csv').write_text('Other,Lot\nX,1',encoding='utf8')
                for params in [f['params'],json.dumps({'steps':'folder|combine|=1+1'})]:
                    rejected=run('ValidationAction',k,route,params,token)
                    check(rejected.startswith('ERROR|') and wb.Sheets.Count==expected_count+1 and not (root/'Output').exists(),'workflow advanced after failure')
                    details.setdefault('rejections',[]).append(rejected)
                check(all(digest(wb.Worksheets(n))==v for n,v in original.items()),'failed workflow mutation')
            if k=='B08':
                s.Activate()
                area.Select()
                repeated=run('ValidationAction',k,route,'QA',token)
                details['collision']=repeated
                check(repeated.startswith('ERROR|') and run('Tr','Invalid settings') in repeated,'alias collision')
                check(wb.Sheets.Count==expected_count+1 and all(digest(wb.Worksheets(n))==v for n,v in original.items()),'collision changed data')
            if k=='I09':
                check(run('ValidationCancel',k)=='CANCELLED' and wb.Sheets.Count==expected_count and not (root/'Output').exists(),'cancel failed')
                check(all(digest(wb.Worksheets(n))==v for n,v in original.items()),'changed by cancellation')
        if k=='I13' and kind=='functional':
            details['needs_reopen']=True
        if kind=='functional' and k=='B01':
            s.Activate()
            before=digest(s)
            count=wb.Sheets.Count
            for n in range(255):(root/'Input'/('limit%d.csv'%n)).write_bytes(b'ID,Value\nY,3')
            rejected=run('ValidationAction',k,route,'',token)
            check(rejected.startswith('ERROR|') and '256 files' in rejected and digest(s)==before and wb.Sheets.Count==count,'aggregate file limit')
            details['SEC-01']=rejected
        if kind=='functional' and k not in COMPLETE:
            details['assisted_ready']=True
            raise Blocked('Outstanding acceptance evidence: '+job['expected'])
        details['accepted']=job['case']
        status='PASS'
    except Blocked as exc:
        status='BLOCKED'
        reason=str(exc)
    except Exception as exc:
        reason=f"{k} [{details['phase']}] {exc}"
        if hasattr(exc,'hresult'):
            details['hresult']=exc.hresult
            details['com_source']=getattr(exc,'excepinfo',None)
        details['restart']=hasattr(exc,'hresult')
        details['trace']=traceback.format_exc()
    finally:
        if status!='PASS':
            evidence(folder,'input.json',f)
            evidence(folder,'expected.json',job['expected'])
            evidence(folder,'actual.json',details)
            if wb is not None:
                try:
                    for sh in wb.Worksheets:
                        if sh.Name in ('A','A_01','A_02','Lookup'):
                            evidence(folder,sh.Name+'.json',sh.Range('A1:AZ150').Value2)
                            if sh.ChartObjects().Count:
                                sh.ChartObjects(1).Chart.Export(str(folder/(sh.Name+'.png')),'PNG')
                except Exception as e:details['capture_error']=str(e)
        if wb is not None:wb.Close(False)
        if not app.UseSystemSeparators:
            app.ThousandsSeparator=' '
            app.DecimalSeparator=separators[1]
            app.ThousandsSeparator=separators[2]
            app.UseSystemSeparators=separators[0]
        shutil.rmtree(root)
    return dict(status=status,error=reason,actual=details)

def manual_workflows(app,run,job,folder,details):
    from delta import SEED
    from catalog import catalog
    records=details['workflows']={}
    registry=catalog()
    for k in SEED['manual_input_tools']:
        for idx,locale in enumerate(('VN','ZH')):
            key=k+'-'+locale
            if k=='I17':
                check(run('ValidationManual',k,idx)==k,'I17 Help launch')
                records[key]=dict(status='OBSERVED',loader_counts=details['loaded_examples'],route='finder')
                continue
            kind=job['kind']
            child=dict(id=k,route=registry[k]['Route'],kind=kind,case=k+'-'+kind,locale=idx,
                       expected='RC2 manual workflow '+key,guard_text='')
            outcome=execute(app,run,child,folder/'manual'/key)
            actual=outcome['actual']
            records[key]=dict(status=outcome['status'],error=outcome['error'],route=actual.get('mapped'),
                              replies=actual.get('replies'),duration=actual.get('action_seconds'),decimal=actual.get('second_decimal'))
            evidence(folder/'manual'/key,'workflow.json',outcome)
    check(len(records)==82 and not any(x['status']=='FAIL' for x in records.values()),'manual workflow failures')
    check(set(records)=={k+'-'+lang for k in SEED['manual_input_tools'] for lang in ('VN','ZH')},'missing manual locale')
    check(details['loaded_examples']==[122]*(2 if job['kind']=='repeat' else 1),'loader evidence incomplete')
    for key,item in records.items():
        if key.startswith('I17-'):
            check(item['route']=='finder' and item['status']=='OBSERVED','manual Help route')
        elif item['status']=='PASS':
            check(item['route']==registry[key[:3]]['Route'] and item['replies'] and item['duration'],'manual action evidence missing '+key)
            if job['kind']=='repeat':
                check(len(item['replies'])>=2 and item['decimal'] in ('.',','),'manual repeat evidence missing '+key)
    if any(x['status']=='BLOCKED' for x in records.values()):
        details['assisted_ready']=True
        raise Blocked('Manual workflow evidence outstanding')

def worker(path):
    import win32process, win32com.client, win32api
    previous=set(win32process.EnumProcesses())
    app=win32com.client.DispatchEx('Excel.Application')
    pid=win32process.GetWindowThreadProcessId(app.Hwnd)[1]
    check(pid and pid not in previous and app.Workbooks.Count==0,'unowned Excel instance')
    book=None
    try:
        app.Visible=True
        book=app.Workbooks.Open(str(path),0,True)
        check(book.IsAddin and Path(book.FullName).resolve()==path.resolve(),'wrong production XLAM')
        import subprocess
        a=app
        cid=''
        logs=[]
        out=Path(__file__).resolve().parent
        automation=os.environ.get('ENGTOOLS_SYNTHETIC_UNDO')=='1'
        def call(macro,*args):
            return app.Run("'"+book.Name+"'!"+macro,*args)
        def run(m,*args):
         if m=="ValidationUndoAttempt" and (not automation or cid not in ("I11-repeat","I17-repeat")):return call(m,*args)
         if m!='ValidationUndoAttempt':return call(m,*args)
         frame=sys._getframe(1);loc=frame.f_locals
         assert frame.f_code is rc.undo_round.__code__
         if loc['variant'] not in ('positive','locale'):return call(m,*args)
         check(not sys.flags.optimize,"Assertions required")
         t,token=args;wb=loc['wb'];s=loc['sh']
         assert t is loc['copy'] and token==loc['token'] and (Path(os.environ['TEMP'])/('ETQA_'+token)/'validation.marker').is_file()
         assert win32process.GetWindowThreadProcessId(a.Hwnd)[1]==pid and a.Workbooks.Count==1 and not wb.Path and wb.Sheets.Count==2
         assert wb.Name==a.ActiveWorkbook.Name==t.Parent.Name and t.Name==a.ActiveSheet.Name=='A_01' and s.Name=='A' and digest(s)==loc['before']
         assert s.UsedRange.Value2==tuple(map(tuple,rc.fixture('I11')['rows'])) and t.CustomProperties.Count==6
         msg=call('Tr','output.undo_confirm')+' A_01'
         assert msg=='Remove this unchanged EngTools working copy? The original sheet will be kept. A_01',repr(msg)
         proc=subprocess.Popen([str(Path(os.environ['SystemRoot'])/'System32/WindowsPowerShell/v1.0/powershell.exe'),'-NoProfile','-NonInteractive','-File',str(out/'approve.ps1'),str(pid),str(a.Hwnd),msg],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW)
         result=call(m,*args);response=proc.communicate(timeout=15)[0].decode().strip()
         check(not sys.flags.optimize,'Assertions required')
         assert proc.returncode==0 and json.loads(response)['yes'] and wb.Sheets.Count==1 and digest(s)==loc['before']
         logs.append(dict(dialog=json.loads(response),variant=loc['variant'],source=loc['before'],token=token))
         return result
        check(run('EngineSmoke')=='OK','engine smoke')
        tip_count=run('ValidationTips')
        check(tip_count==377,'Ribbon tip mappings')
        forms=run('FormSmoke')
        if forms!='OK':check(False,form_context(app)+' '+str(forms))
        dpi=ctypes.windll.user32.GetDpiForWindow(app.Hwnd)
        from rc_verify import chakra_identity
        chakra=chakra_identity(pid)
        check(chakra['status']!='HOLD','Chakra path or publisher mismatch')
        emit(ready=True,tooltip_controls=tip_count,chakra=chakra,pid=pid,excel=str(app.Version),build=str(app.Build),dpi=dpi,
             decimal=app.DecimalSeparator,language=app.LanguageSettings.LanguageID(2),forms=forms)
        for line in sys.stdin:
            job=json.loads(line)
            if job.get('stop'):break
            check(app.Workbooks.Count==0,'unexpected open workbook')
            key='Select a single rectangular range.' if job['id'] in ('A01','A11') else 'Use a writable workbook with unprotected structure.'
            cid=job['case'];logs=[]
            job['guard_text']=run('Tr',key)
            if job['kind']=='benchmark':
                job['handle']=win32api.OpenProcess(0x410,False,pid)
            result=execute(app,run,job,Path(job['folder']))
            if logs:result['actual']['synthetic_undo']=logs
            if result['actual'].get('needs_reopen'):
                book.Close(False);book=None
                result['actual']['restart']=True
                try:
                    result['actual']['fresh']=rc.reopen(Path(job['folder'])/result['actual']['files'][0],result['actual']['snapshot'])
                except Exception as exc:
                    result.update(status='FAIL',error='Fresh reopen: '+str(exc))
            emit(**result)
            if book is None:break
            if 'handle' in job:job['handle'].Close()
    finally:
        if book is not None:book.Close(False)
        if app.Workbooks.Count==0:app.Quit()

if __name__=='__main__':worker(Path(sys.argv[1]))
