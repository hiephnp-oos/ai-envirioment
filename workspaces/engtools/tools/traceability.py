"""Generate offline documentation and the manual test workbook without overwriting owner evidence."""
import csv,json
from pathlib import Path
from catalog import ROOT,catalog
from openpyxl import Workbook,load_workbook
from openpyxl.styles import Alignment,Font,PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

def records(file):
    with (ROOT/file).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))

def generate():
    registry=catalog()
    dest=ROOT/'docs/validation'
    dest.mkdir(exist_ok=True)
    source=records('src/features.csv')
    seeds=records('tests/seeds.csv')
    assert len(seeds)==len({s['Case'] for s in seeds})==489
    assert {s['ID'] for s in seeds}==set(registry)
    assert all(sum(s['ID']==k for s in seeds)==3 for k in registry)
    examples=json.loads((ROOT/'src/examples.json').read_text('utf8'))
    book=Workbook()
    matrix=book.active
    matrix.title='Coverage'
    matrix.append(['ID','Feature','Wave','Route','Implementation','Portable evidence','Excel','Cases','Example','Scope note'])
    manual=book.create_sheet('Excel')
    manual.append(['Case','Feature','Setup','Steps','Expected','Evidence to record','Excel','Build / locale','Actual / evidence'])
    areas={'A':'Selected data only. Check type preservation, row order, keys and blanks.',
           'B':'File operations need a disposable folder. B08 sets history aliases. B15 handles CSV to XLSX only.',
           'C':'Selected rectangle. Review flags manually. Limited tokenizer and dependency coverage.',
           'D':'Snapshot, mostly fixed column roles. Group, method and chart options limited.',
           'E':'Check the selected chart and phases. Some options use the shared SPC dialog.',
           'F':'Confirm design and field order. Binary attribute methods and paired comparisons use fixed roles.',
           'G':'Fixed two-sided tests. Check assumptions, column order and available alternatives.',
           'H':'Fixed layouts. H10 accepts one manual defective-unit plan only.',
           'I':'Shared launcher and workbook services. Review known limitations before use.'}
    implemented=set('A01 A11 D01 D04 D10 D11 E11 E12 F07 F08 F11 F15 G02 G08 G13 H01 H09 I05 I07'.split())
    for r in source:
        k=r['ID'];entry=registry[k];route=entry['Route']
        paths=[s for s in seeds if s['ID']==k]
        portable='PASS • tests/routes.py • core fixture' if route=='feature' else 'Mapping only'
        if k=='H09':portable='PASS • tests/dashboard.cjs'
        if k=='C10':portable='PASS • tests/waves.cjs • token guard'
        if k=='F07':implemented.discard(k)
        matrix.append([k,r['Feature'],r['Wave'],route,'Implemented • core' if k in implemented else 'Partial',portable,'PENDING',', '.join(s['Case'] for s in paths),entry['Example'] or 'Manual input',areas[k[0]]])
        for s in paths:
            case=s['Case']
            setup='Use a disposable workbook with a sheet A. Record existing sheet names, cell values and formulas. '
            if k in examples:
                e=examples[k]
                setup+='Load example in Find or use the input columns '+str(e['rows'][0])+'. '
                if e['params']:setup+='Options '+e['params']+'. '
            if case.endswith('functional'):
                setup+='Prepare this case. '+r['AcceptanceSeed']
                steps=r['UserFlow']
            elif case.endswith('guard'):
                setup+='Keep a prior result and a second workbook open.'
                steps='Start this workflow. '+r['UserFlow']+' Cancel before applying. For immediate actions use a missing selection or invalid input. Check the other workbook and Excel settings.'
            else:
                setup+='Start in English. Keep a copy of the first output.'
                steps=r['UserFlow']+' Switch to Vietnamese, then Simplified Chinese. Run from the current working data. Compare eligible results and verify prior sheets are unchanged.'
            manual.append([case,r['Feature'],setup,'Find tools > '+k+'. '+steps,s['Expected'],'Record inputs, before/after, actual values, warnings, worksheet count and screenshot.','PENDING','',''])
    for name,ws,widths in [('Coverage',matrix,[9,33,9,20,23,38,14,41,18,56]),('Excel',manual,[21,30,57,65,54,40,16,24,48])]:
        ws.freeze_panes='C2';ws.auto_filter.ref=ws.dimensions;ws.sheet_view.showGridLines=False
        for j,width in enumerate(widths,1):ws.column_dimensions[get_column_letter(j)].width=width
        for i,row in enumerate(ws,1):
            ws.row_dimensions[i].height=28 if i==1 else (66 if name=='Coverage' else 138)
            for cell in row:
                cell.alignment=Alignment(vertical='center',wrap_text=True)
                cell.font=Font(name='Segoe UI',size=10,bold=i==1 or cell.column==1,color='FFFFFF' if i==1 else '142D43')
                cell.fill=PatternFill('solid',fgColor='142D43' if i==1 else 'FFF2D1' if cell.column==7 else 'F0F5F7' if i%2 else 'FFFFFF')
    valid=DataValidation(type='list',formula1='"PENDING,PASS,FAIL,BLOCKED"',showErrorMessage=True)
    manual.add_data_validation(valid);valid.add('G2:G439')
    path=dest/'Manual-Excel.xlsx'
    if path.exists():raise FileExistsError('Keep existing evidence. Generate in a clean checkout.')
    book.save(path)
    saved=load_workbook(path)
    assert [s.max_row for s in saved]==[147,439]
    assert not any(c.data_type=='f' for sheet in saved for row in sheet for c in row)
    with (dest/'Coverage.csv').open('w',encoding='utf-8-sig',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows(matrix.values)
    for i,locale in enumerate(['en','vi','zh-Hans']):
        (dest/f'Help-{locale}.md').write_text('# EngTools 1.0\n\n'+'\n\n'.join('## '+v['Help'][i] for v in registry.values())+'\n',encoding='utf8')
    print('163 IDs and 489 manual cases. Windows execution pending.')

if __name__=='__main__':generate()
