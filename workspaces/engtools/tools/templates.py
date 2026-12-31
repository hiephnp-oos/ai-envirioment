import hashlib,re,datetime,json,io,zipfile
from pathlib import Path
from openpyxl import Workbook,load_workbook
from openpyxl.styles import PatternFill,Font,Alignment,Protection,Border,Side
from openpyxl.utils import get_column_letter as col
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.chart import BarChart,Reference
from openpyxl.workbook.properties import CalcProperties
from openpyxl.worksheet.page import PageMargins
fixed=datetime.datetime(2026,12,16)
def save(w,path):
    w.properties.created=fixed
    raw=io.BytesIO();w.save(raw)
    with zipfile.ZipFile(raw) as src,zipfile.ZipFile(path,'w') as out:
        for p in sorted(src.namelist()):
            b=src.read(p)
            if p=='docProps/core.xml':b=re.sub(rb'(<dcterms:modified[^>]*>).*?(</dcterms:modified>)',rb'\g<1>2026-12-16T00:00:00Z\2',b)
            out.writestr(zipfile.ZipInfo(p,fixed.timetuple()[:6]),b,8)
def fill(color):return PatternFill('solid',fgColor=color)
def heading(c):
    c.fill=fill('123354');c.font=Font(color='FFFFFF',bold=True);c.alignment=Alignment(vertical='center',wrap_text=True)
def data(c):
    c.fill=fill('DCF5F3');c.protection=Protection(locked=False)
def page(s):
    s.sheet_view.showGridLines=False;s.freeze_panes='B6'
    s.sheet_properties.pageSetUpPr.fitToPage=True;s.page_setup.orientation='landscape';s.page_setup.fitToWidth=1;s.page_setup.fitToHeight=0
    s.protection.sheet=True;s.protection.autoFilter=False;s.protection.objects=False
    s.row_dimensions[1].height=28;s.row_dimensions[5].height=34
def build(title,layout):
    w=Workbook();w.remove(w.active)
    meta=w.create_sheet('Common Data');guide=w.create_sheet('Instructions')
    page(meta);page(guide);meta.column_dimensions['A'].width=25;meta.column_dimensions['B'].width=42;guide.column_dimensions['A'].width=114
    for i,f in enumerate('Part number|Part name|Revision|Customer|Supplier|Prepared by|Date'.split('|'),1):
        heading(meta.cell(i,1,f));data(meta.cell(i,2))
    meta['B7'].number_format='yyyy-mm-dd';meta['B1'].number_format=meta['B3'].number_format='@'
    for i,t in enumerate([title+'   /   EngTools 1.0',"Complete Common Data first. Fill teal cells. Protected cells contain headings, prompts and formulas.","Use a separate copy for each issue or submission. Record evidence references. Verify criteria with the customer.","Enter positive tolerance magnitudes. Blank readings stay unassessed. Review all results before release.","Score inputs are 0–100. Weights are 50% quality, 30% delivery and 20% response. A ≥ 90, B ≥ 75.","Use approved S, O, D and AP criteria. This file contains no rating tables. Flags use a seven day warning.","Enter evidence or rejection reason before selecting Verified or Rejected. Use Redraw with the Causes table.","Timing uses the earliest planned start. Insert pictures over shaded boxes. Save as a new .xlsx file."],1):guide.cell(i,1,t)
    heading(guide['A1'])
    for line in layout:
        name,fields=line.split(': ');h=fields.split('|')
        if h[-1]=='Weeks':h=h[:-1]+['W'+str(i+1) for i in range(26)]
        s=w.create_sheet(name);page(s);s.merge_cells(start_row=1,start_column=1,end_row=1,end_column=max(4,len(h)))
        heading(s.cell(1,1,title+'   /   '+name+'     1.0'))
        for i in range(7):
            j=i%4+1;r=2+i//4
            s.cell(r,j,'="{}  "&{}'.format(meta.cell(i+1,1).value,"'Common Data'!B"+str(i+1) if i<6 else 'IF(\'Common Data\'!B7="","",TEXT(\'Common Data\'!B7,"yyyy-mm-dd"))'))
        end=15 if name.endswith(' form') or name=='Alert' else 105
        s.auto_filter.ref='A5:'+col(len(h))+str(end)
        causes=name in ['Five Why','Three legs','Causes','Eight D']
        for j,f in enumerate(h,1):
            L=col(j);s.column_dimensions[L].width=6 if f.startswith('W') and f[1:].isdigit() else 31 if f in ['Cause','Question','Element','Discipline','Evidence or reason'] or 'photo' in f.lower() else 21
            heading(s.cell(5,j,f));region=f'{L}6:{L}{end}'
            choices={'Decision':'Accept,Reject,Conditional','Status':'Suspected,Verified,Rejected' if causes else 'Open,In progress,Closed','Result':'PASS,FAIL,Review','Disposition':'Rework,Return,Scrap,Concession','AP':'H,M,L','Residual AP':'H,M,L','6M':'People,Machine,Material,Method,Measurement,Environment','Required':'Yes,No'}
            dv=None
            if f in choices:dv=DataValidation(type='list',formula1='"'+choices[f]+'"')
            if f in ['S','O','D','Quality','Delivery','Responsiveness']:dv=DataValidation(type='whole',operator='between',formula1='1' if len(f)==1 else '0',formula2='10' if len(f)==1 else '100')
            if causes and f=='Status':
                # Until evidence is entered only Suspected is selectable.
                proof=col(h.index('Evidence or reason')+1)
                for n,text in enumerate(['Suspected','Verified','Rejected'],1):s.cell(n,40,text)
                s.column_dimensions['AN'].hidden=True
                dv=DataValidation(type='list',formula1=f'IF(LEN(TRIM({proof}6))>0,$AN$1:$AN$3,$AN$1)')
                dv.allow_blank=False
            if dv:dv.showErrorMessage=True;s.add_data_validation(dv);dv.add(region)
            if f in ['Flag','Response flag','Verdict','Grade']:
                for word,color in [('OVERDUE','FFCECA'),('DUE SOON','FFE699'),('FAIL','FFCECA'),('PASS','BFEADB'),('C','FFCECA')]:
                    s.conditional_formatting.add(region,FormulaRule(formula=[f'{L}6="{word}"'],fill=fill(color)))
            if causes and f=='Status':
                proof=col(h.index('Evidence or reason')+1)
                s.conditional_formatting.add(region,FormulaRule(formula=[f'AND(OR({L}6="Verified",{L}6="Rejected"),{proof}6="")'],fill=fill('FFCECA')))
            for r in range(6,end+1):
                c=s.cell(r,j);formula=None
                def ref(k):return col(h.index(k)+1)+str(r)
                if f=='ID':formula=f'IF(B{r}="","","{title[:2]}-"&TEXT({r-5},"0000"))'
                elif f=='Flag':
                    d=ref('Due');st=ref('Status');formula=f'IF(OR({d}="",{st}="Closed"),"",IF({d}<TODAY(),"OVERDUE",IF({d}<=TODAY()+7,"DUE SOON","OPEN")))'
                elif f=='Due' and 'Interval months' in h:formula=f'IF(COUNT(E{r}:F{r})=2,EDATE(E{r},F{r}),"")'
                elif f=='Age days':formula=f'IF(B{r}="","",IF(M{r}="",TODAY(),M{r})-B{r})'
                elif f=='Response due':formula=f'IF(COUNT(B{r},E{r})=2,B{r}+E{r}/24,"")'
                elif f=='Response flag':formula=f'IF(F{r}="","",IF(IF(G{r}="",NOW(),G{r})>F{r},"OVERDUE","OK"))'
                elif f=='Score':formula=f'IF(COUNT(B{r}:D{r})=3,B{r}*0.5+C{r}*0.3+D{r}*0.2,"")'
                elif f=='Grade':formula=f'IF(E{r}="","",IF(E{r}>=90,"A",IF(E{r}>=75,"B","C")))'
                elif f=='Verdict':
                    readings=ref('Reading') if 'Reading' in h else f'F{r}:O{r}';n=ref('Nominal');lo=ref('Minus');hi=ref('Plus')
                    formula=f'IF(OR(COUNT({n}:{hi})<3,COUNT({readings})=0),"",IF(AND(COUNT({readings})=COUNTA({readings}),MIN({readings})>={n}-{lo},MAX({readings})<={n}+{hi}),"PASS","FAIL"))'
                elif name=='Timing plan' and j>4:
                    formula=f'IF(COUNT($B{r}:$C{r})<2,"",IF(AND($B{r}<MIN($B$6:$B$105)+{7*(j-4)},$C{r}>=MIN($B$6:$B$105)+{7*(j-5)}),"x",""))'
                if formula:c.value='='+formula
                else:data(c)
                if f.lower().endswith(('date','due','start','finish','opened','sent','last check','expiry')):c.number_format='yyyy-mm-dd hh:mm'
                if 'photo' in f.lower():s.row_dimensions[r].height=65;c.border=Border(bottom=Side(style='thin',color='138780'))
        seeds={'Elements':'Design record|Engineering changes|Technical authorization|Design risks|Process flow|Process risks|Control plan|Measurement studies|Dimensional evidence|Test reports|Initial studies|Laboratory scope|Appearance review|Product samples|Reference sample|Checking aids|Customer additions|Submission declaration','Phase checklist':'Planning|Product development|Process development|Validation|Feedback','Checklist':'How is the current revision identified?|Where are rejected parts isolated?|What confirms the gauge was in date?|How was the last action verified?','Lot checklist':'Identity|Packaging|Quantity|Certificate|Dimensions','Eight D':'D0 Prepare|D1 Team|D2 Problem|D3 Containment|D4 Occurrence|D4 Non-detection|D5 Permanent action|D6 Verify effectiveness|D7 Prevent recurrence|D8 Closure','Causes':'People|Machine|Material|Method|Measurement|Environment'}
        for r,txt in enumerate(seeds.get(name,'').split('|'),6):
            if txt:s.cell(r,2 if name in ['Checklist','Lot checklist'] else 1,txt)
        if name in ['Three legs','Five Why']:
            for i in range(15 if name=='Three legs' else 5):
                s.cell(i+6,2,i%5+1)
                if name=='Three legs':s.cell(i+6,1,['Occurrence','Non-detection','Systemic'][i//5])
        if name=='Timing plan':s.conditional_formatting.add('E6:AD105',FormulaRule(formula=['E6="x"'],fill=fill('159B96')))
        if name=='Register':
            d=w.create_sheet('Dashboard');page(d);d.column_dimensions['A'].width=28;d['A1']="='Common Data'!B1";d.append(['Status','Count'])
            for i,label in enumerate(['Open','In progress','Closed','OVERDUE','DUE SOON'],3):
                letter=col(h.index('Flag' if i>=6 else 'Status')+1)
                d.append([label,f'=COUNTIF(Register!{letter}6:{letter}105,A{i})'])
            chart=BarChart();chart.title='Register status';chart.add_data(Reference(d,min_col=2,min_row=3,max_row=7));chart.set_categories(Reference(d,min_col=1,min_row=3,max_row=7));d.add_chart(chart,'D3')
            if 'Cost' in h:
                d.append(['Total cost','=SUM(Register!G6:G105)']);d.append(['Mean age','=IFERROR(AVERAGE(Register!L6:L105),0)'])
                for label in ['Rework','Return','Scrap','Concession']:d.append([label,f'=COUNTIF(Register!F6:F105,"{label}")'])
    catalog=json.loads(Path('src/i18n/strings.json').read_text('utf8'))
    for ws in w:
        for row in ws:
            for cell in row:
                if cell.data_type=='s' and cell.value and cell.column!=40:
                    key='tpl_'+hashlib.sha256(cell.value.encode()).hexdigest()[:16]
                    cell.value=catalog[key]['en']
    w.active=2;path=Path('templates')/('T'+title[:2]+'.xlsx');save(w,path)
    test=load_workbook(path);assert not test._external_links and all(s.protection.sheet for s in test)
if __name__=='__main__':
    for block in Path('docs/templates-spec.md').read_text().split('\n## ')[1:]:
        title,*layout=block.strip().splitlines();build(title,layout)
