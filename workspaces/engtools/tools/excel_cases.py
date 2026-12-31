"""Synthetic Excel inputs and result checks. No imports of the production engine."""
import csv, hashlib, itertools, json, math, statistics
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ORACLES=json.loads((ROOT/'tests/oracles.json').read_text('utf8'))
PROBES=json.loads((ROOT/"tests/qa/ReferenceProbes.json").read_text("utf8"))
DELTA=json.loads((ROOT/'tests/qa/WindowsOracleDelta.json').read_text('utf8'))
BENCH={'Data':'A05','Files':'B02','SPC':'E03','MSA':'F03'}
# Only complete, explicit seed contracts may earn functional credit.
COMPLETE=set("B13 A09 A11 A12 D12 E17 I08 I18 B08 B14 F16 I12 B04 B06 E01 E07 E08 G16 C08 B02 B11 F12 H10 C06 A10 A13 B03 C04 D09 D15 E23 F04 G06 G10 G13 H06 A06 A07 A16 D02 D07 D10 E09 G04 H01 H02 H12 A01 A02 E04 I15 H07 A03 A04 A05 A08 A14 A15 D01 D08 D11 D14 E02 E03 E05 E06 E10 E11 E12 E13 E16 F02 F03 F05 F06 F07 F09 F11 F13 F14 F15 G03 G07 G09 G11 G14 H03 H05 I11 C02 C03 C05 D03 D04 D05 D06 F01 F08 G02 G05 G08 G15 H09 I07 I09 I10 I16".split())

COMPLETE.update(["I20","B12","C01","C10","C11","H08",'B01', 'B05', 'B07', 'B09', 'B15', 'B16', 'C07', 'C09', 'C12', 'D13', 'E14', 'E18', 'E19', 'E20', 'E21', 'E22', 'F10', 'G12', 'H11', 'I02', 'I03', 'I04', 'I19'])
COMPLETE.update({'G01','I01','I05','I06'})
# Independent result checks for these specific IDs live in productivity_cases.exercise.
PRODUCTIVITY_ORACLES=frozenset("A17 A18 A19 A20 A21 A22 A23 A24 A25 A26 A27 B17 B18 B19 C13 C14 D16".split())
COMPLETE.update(PRODUCTIVITY_ORACLES)
REPEAT_REVIEW={'I17'}

def review_required(case):
    k,kind=case.split('-',1)
    return kind=='functional' and k not in COMPLETE or kind=='repeat' and k in REPEAT_REVIEW

class Blocked(Exception): pass

def check(condition,message):
    if not condition: raise AssertionError(message)

def equal(actual,want):
    if isinstance(want,bool): return type(actual) is bool and actual==want
    if isinstance(want,(int,float)):
        return type(actual) in (int,float) and math.isclose(actual,want,rel_tol=1e-7,abs_tol=1e-8)
    return actual==want or (want=='' and actual is None)

def benchmark(name):
    with (ROOT/'tests/benchmark'/name).open(encoding='utf-8-sig') as f:
        return [[float(v) if v.replace('.','',1).isdigit() else v for v in row] for row in csv.reader(f)]

def fixture(k,large=False):
    n=50000 if large else 100
    if large and k=='A05':
        return dict(rows=[list('ABCDEFGH')]+[[' a  ']*8 for _ in range(n)],cells=[[0,0,'a'],[n-1,7,'a']])
    if k in ('I03','I04'):
        return dict(rows=[['Part ID','Lot','Measurement'],['P1','X',1],['P2','X',2]],params='{"steps":"folder|combine|preset"}')
    if k in ('B01','B08','B09','B10','B11','B14','B15') or k.startswith('I') and k!='I12':
        return dict(rows=[['ID','Value'],['X',2],['Y',3]],params={'B14':'Lookup','B08':'QA','I08':'Q=H09'}.get(k,''),other=[['ID','Value'],['Y',3]] if k in ('B09','B10','B14') else [])
    if k=='G01':return dict(ORACLES['G04'],params='paired')
    if k=='E09':return dict(rows=[['Sequence','Measurement']]+[[i,10+i%3] for i in range(1,101)])
    if k=='E14':
        return dict(rows=benchmark('01-CTQ.csv'),params='95:105|:50|9.8:10.2',
                    cells=[[i,j+2,v] for i,r in enumerate(benchmark('01-Expected.csv')[1:]) for j,v in enumerate(r[4:])])
    if k=='F06':return dict(rows=benchmark('02-Attribute.csv'),cells=[[1,3,49]])
    if k in ('F14','F15'):return dict(ORACLES[k],rows=benchmark('03-Paired.csv'))
    if k=='A03':return dict(rows=[['ID'],['A'],['A'],['B']],other=[['ID'],['A'],['C']],params='same',cells=[[0,0,'A'],[1,0,'A']])
    if k=='D04':return dict(rows=[['A']]+[[i] for i in range(8)],cells=[[i,1,2] for i in range(4)])
    if k=='G02':return dict(ORACLES[k],rows=[['A'],[1],[2],[3]],params='2',cells=[[0,0,0],[0,1,0],[0,2,2],[0,3,1]])
    if k=='F08':return dict(rows=[['A'],[10],[11],[12]],params='10',cells=[[0,0,1],[0,1,1],[0,2,3]])
    if k in ('A07','D07','D10','F04','G10','G13','H02','H06','H12'):
        case=next(p for p in PROBES if p['id']==k and p['checks'] and (k!='A07' or len(p['checks'])==2))
        q=case['request']
        return dict(rows=q['a']['rows'],params=q.get('params',''),cells=[[i-1,j,v] for _,i,j,v in case['checks']])
    if k=='D02':return dict(rows=[['X'],[0],[None],['word'],[None],[3]],cells=[[0,j,v] for j,v in enumerate([5,2,1,1,1,3],1)])
    if k=='A13':return dict(rows=[['Text'],['AB12'],['AB13'],['AB14']],cells=[[i,j,v] for i,row in enumerate([(2,3,.75),(2,4,.75),(3,4,.75)]) for j,v in enumerate(row)])
    if k=='D09':return dict(rows=[['X'],[1],[1],[1],[1],[100]],cells=[[i,2,v] for i,v in enumerate((1,1,1,1,100))]+[[4,6,True],[4,7,'Zero MAD; IQR flags only']])
    if k=='D15':
        values=[['["T1","a"]',3,2,2],['["T1","b"]',5,0,1],['["T2","b"]',6,0,1],['["T2","a"]',None,None,0]]
        return dict(rows=[['Y','Part','Time'],[2,'a','T1'],[4,'a','T1'],[5,'b','T1'],[6,'b','T2']],cells=[[i,j,v] for i,row in enumerate(values) for j,v in enumerate(row)])
    if k=='B03':return dict(rows=[['ID','Value'],['a/b',1],['a:b',2]])
    if k=='F12':return dict(ORACLES[k],cells=[[0,j,v] for j,v in enumerate((.5,.75,1/6,2,3))])
    if k in ORACLES:return ORACLES[k]
    if k in ('A01','A11'):return dict(rows=[['Test'],[1],[2],['x'],[0],[3]])
    if k in ('A10','B13'):return dict(rows=[['ID','Amount'],['a',10],['b',20]])
    if k=='A16' or k.startswith('C'):
        return dict(rows=[['X','Y'],[1,None],[2,None],[3,None]])
    if k=='B02':
        return dict(rows=[['ID','Value']]+[[i,i+1] for i in range(n//2)],
                    other=[['ID','Value']]+[[i,i+1] for i in range(n//2,n)])
    if k=='B06':return dict(rows=[['ID','Value'],['A',1],['B',2],['B',3]],other=[['ID','Lot'],['B',25],['C',37]])
    if k=='B04':return dict(rows=[['ID','Value'],['A',1],['B',2]],other=[['ID','Value'],['B',3],['C',1]])
    if k in ('B07','B12'):
        return dict(rows=[['ID','Value'],['a',1],['b',2]],other=[['ID','Value'],['b',3],['a',1]])
    if k=='E03':return dict(rows=[['X1','X2','X3','X4','X5']]+[[10+i%3+j for j in range(5)] for i in range(10000 if large else 25)])
    if k in ('E02','F10'):return dict(rows=[['Measurement']]+[[i] for i in ([1,3,2]*10 if k=='E02' else [1,2]*10+[25]*10)])
    if k=='E05':return dict(rows=benchmark('04-P-chart.csv'),params=json.dumps(dict(order='Sample',type='defectives',chart='p',measure='Defectives',size='Inspected')))
    if k=='E06':return dict(rows=[['Sequence','Measurement','Size']]+[[i,2*j,j] for i,j in enumerate([1,3]*10,1)],params=json.dumps(dict(order='Sequence',type='defects',chart='u')))
    if k in ('E01','E04','E07','E08','E10','H09','I12'):
        rows=[['Sequence','Measurement']]+[[i,i] for i in range(1,101)]
        if k=='E04':
            rows=[['Sequence','Measurement','Batch']]+[[i,1+i%5,i//5] for i in range(100)]
            return dict(rows=rows,params=json.dumps(dict(chart='Xbar-S',subgroup='Batch',order='Sequence')))
        if k=='E10':
            return dict(rows=[r+['Stage' if not i else ('A' if i<=50 else 'B')] for i,r in enumerate(rows)],params=json.dumps(dict(stage='Stage',order='Sequence')))
        return dict(rows=rows)
    if k.startswith('E') and int(k[1:])>=13:
        x=[8,9,10,11,12]*20
        if k=='E18':x[-1]=17
        if k=='E21':x=x[:25]
        if k=='E16':return dict(rows=[['Sequence','Measurement','USL']]+[[i,v,16] for i,v in enumerate(x,1)])
        return dict(rows=[['Sequence','Measurement','LSL','USL','Target']]+[[i,v,4,16,10] for i,v in enumerate(x,1)])
    if k in ('F01','F03','F16'):
        return dict(rows=[['Part','Operator','Trial','Measurement']]+[[i,j,t,10*i+j+t] for i,j,t in itertools.product(range(1,1001 if large else 11),range(1,4),range(1,4))])
    if k=='H01':return dict(rows=[['Category','Count'],['X',3],['Y',1]])
    if k=='H04':return dict(rows=[['6M','Cause','Status','Evidence or reason'],['Machine','Wear','Suspected','Test']])
    return None

def audit_input(k,s):
    if k=='A01':
        s.Range('A2').Formula='=NA()'
        s.Range('A5').Formula='=1/0'
    if k=='A11':
        s.Rows(3).Hidden=True
        s.Rows(5).Hidden=True
    if k=='A10':
        s.Range('A2:B3').ClearContents()
        s.Range('A2').Value2='X'
        s.Range('A2:B3').Merge()
    if k=='A06':s.Range('B2').Formula='=7*6'
    if k=='D02':s.Range('A5').Formula='=NA()'
    if k=='A16':
        s.Range('B2:B3').NumberFormat='General'
        s.Range('B2').Validation.Add(1,1,1,1,10)
        s.Range('B2').Value2=11
        s.Range('B3').Validation.Add(7,1,1,'=A3>0')
    if k.startswith('C'):
        s.Range('B2:B4').NumberFormat='General'
        for i in (2,3,4):s.Cells(i,2).Formula='=A'+str(i)+'*2'
        if k=='C01':s.Range('B3').Formula='=A2*2'
        if k in ('C02','C12'):s.Range('B3').Value2=0
        if k=='C03':s.Range('B3').ClearContents()
        if k=='C05':
            s.Range('B2').Formula='=NA()'
            s.Range('B3').Value2='#N/A text'
        if k=='C07':s.Rows(3).Hidden=True
        if k=='C08':
            s.Range('A10').Value2=1
            s.Range('B2').Formula='=A10*1.25'
            s.Range('B4').Formula='=A4'
            s.Range('B3').Formula='="123"'
        if k=='C10':s.Range('B2').Formula='=A2&"A1"'

        for i in range(2,5):
            c=s.Cells(i,2)
            if i==3 and k in ('C02','C03','C05','C12'):
                check(not c.HasFormula and c.Value2=={'C03':None,'C05':'#N/A text'}.get(k,0),'fixture trap')
            else:
                check(c.HasFormula,'fixture formula stored as text')
                want={(2,'C05'):-2146826246,(2,'C08'):1.25,(4,'C08'):3,(3,'C08'):'123',(2,'C10'):'1A1',(3,'C01'):2}.get((i,k),2*(i-1))
                c.Calculate()
                check(equal(c.Value2,want),f'{k} fixture B{i} expected {want}, observed {c.Value2}')

def properties(s):
    items=s.CustomProperties
    return [(items.Item(i).Name,items.Item(i).Value) for i in range(1,items.Count+1)]

def digest(sheet):
    region=sheet.UsedRange
    labels=[(v.Name,v.RefersTo,v.Visible) for v in sheet.Names]
    shapes=[(v.Name,v.Type,v.Left,v.Top,v.Width,v.Height) for v in sheet.Shapes]
    return hashlib.sha256(repr((labels,shapes,sheet.Visible,region.FormatConditions.Count,region.Address,region.Formula,region.Value2,region.NumberFormat,region.Font.Bold,region.Interior.ColorIndex,sheet.Shapes.Count,properties(sheet))).encode()).hexdigest()

def audit_lane(grid, first, width):
    candidates=[first+j for j in range(len(grid)-2)
                if tuple(grid[j:j+3])==('Address','Review','Evidence')]
    check(candidates==[first+width+2], 'Missing, ambiguous or displaced audit header '+str(candidates))
    return candidates[0]

def verify(k,s,f,actual):
    rows=f['rows']
    lane=len(rows[0])+3
    if k in ('C01','C07'):
        first,width=actual['selected_bounds']
        header=s.Range(s.Cells(1,first),s.Cells(1,s.UsedRange.Column+s.UsedRange.Columns.Count-1)).Value2[0]
        lane=actual['audit_lane']=audit_lane(header,first,width)
        check(dict(properties(s)).get('EngTools1Run'),'report owner missing')
    def cell(row,col):return s.Cells(row,lane+col).Value2
    def expect(label,value,want):
        actual['checks'].append([label,value,want])
        check(equal(value,want),f'{label}: {value!r} != {want!r}')
    if k in ORACLES or k=='G01':
        check(s.Cells(1,lane).Value2 is not None,'Missing output header')
        for r,c,v in f['cells']:expect(f'body[{r},{c}]',cell(r+2,c),v)
        if k=='D12':
            expect('fit diagnostic',cell(1,3),'AD p')
            for row in (2,3):check(0<=cell(row,3)<=1,'invalid fit probability')
        if k=='E17':
            for j,title in enumerate(('QL','Median','QU','Lower ratio','Upper ratio'),3):
                expect('quantile method',cell(1,j),title)
            lo,mid,hi=[cell(2,j) for j in (3,4,5)]
            expect('lower ratio',cell(2,6),(mid-3)/(mid-lo))
            expect('upper ratio',cell(2,7),(20-mid)/(hi-mid))
            expect('observed ppm',cell(2,8),1e6*sum(not 3<=row[0]<=20 for row in rows[1:])/(len(rows)-1))
        if k=='G13':
            expect('R squared',cell(2,4),1)
            expect('warning',cell(2,5),'Degenerate residuals')
        if k=='G10':
            expect('SS',cell(2,1)+cell(3,1),cell(4,1))
            expect('df',cell(2,2)+cell(3,2),cell(4,2))
            for i,g in enumerate(('A','B'),2):
                expect('level',cell(i,7),g)
                expect('n',cell(i,8),2)
        if k=='H10':expect('scope',cell(2,9),'No shipment authorization.')
        if k=='H06':expect('denominator',cell(2,6),4)
        if k=='A13':expect('no duplicate pairs',cell(5,0),None)
        if k=='D07':
            headers=s.Range('A1:AZ1').Value2[0]
            positions=[i+1 for i in range(len(headers)-1) if tuple(headers[i:i+2])==('Excluded count','Source row')]
            check(len(positions)==1,'missing or duplicate exclusion report')
            col=positions[0]
            expect('excluded count',s.Cells(2,col).Value2,1)
            expect('excluded row',s.Cells(2,col+1).Value2,3)
            expect('no extra excluded rows',s.Cells(3,col+1).Value2,None)
            expect('pair count',cell(4,0),None)
        if k=='H02':
            expect('missing child',cell(3,0),'(Missing)')
            expect('parent total',sum(cell(i,1) for i in range(2,5)),6)
            expect('no other parent',cell(5,0),None)
        if k=='A02':expect('no textual ID',cell(4,0),None)
        if k=='D05':
            for i,record in enumerate(rows[1:],2):
                expect('original row',cell(i,1),i)
                expect('measurement',cell(i,2),record[0])
                expect('IQR outlier',cell(i,6),record[0]==100)
        if k=='A03':expect('exact match count',cell(4,0),None)
        if k=='A14':check(len({cell(r,1) for r in range(2,5)}-{None})==3,'sample without replacement')
        if k=='F02':check(sorted(cell(r,0) for r in range(2,7))==[1,2,3,4,5],'permutation')
        if k=='D04':expect('no fifth bin',cell(6,1),None)
        if k=='F06':
            for c,n in enumerate((3,225,1,225),4):expect('decision totals',sum(cell(r,c) for r in range(2,5)),n)
        if k=='G15':check(cell(2,1)>=.8>cell(2,2),'minimum sample power')
        if k=='G16':
            from collections import Counter
            counts=Counter(tuple(cell(r,c) for c in (1,2,3)) for r in range(2,18))
            check(sorted(cell(r,0) for r in range(2,18))==list(range(1,17)),'standard order IDs')
            check(len(counts)==8 and set(counts.values())=={2},'factorial replication')
    elif k=='A10':
        check(not s.Range('A2:B3').MergeCells,'still merged')
        expect('unmerged',s.Range('A2:B3').Value2,(('X','X'),('X','X')))
    elif k=='B13':expect('value',s.Range('B3').Value2,20)
    elif k=='B01':
        combined=s.Range('H2:I5').Value2
        header=s.Range('H1:I1').Value2[0]
        check(set(header)=={'ID','Value'},'combined schema')
        check(sorted((row[header.index('ID')],int(row[header.index('Value')])) for row in combined)==[('X',2),('Y',3),('Z',4),('a',1)],'file alignment')
    elif k=='B15':expect('CSV converted',s.Range('A2').Value2,'X')
    elif k in ('I03','I04'):
        check(s.UsedRange.Rows.Count>=3 and s.Range('A2').Value2 is not None,'missing batch output')
    elif k=='B08':
        actual['metadata']=properties(s)
        expect('alias',[v for name,v in actual['metadata'] if name=='EngTools1Alias'],[f['params']+'A'])
    elif k=='B02':
        n=len(rows)+len(f['other'])-2
        expect('combined header',s.Cells(1,8).Value2,'ID')
        expect('rows',n,DELTA['B02_expected']['functional_rows' if n==100 else 'benchmark_rows'])
        sources={'A':rows,'Lookup':f['other']}
        check(sorted(f['source_order'])==sorted(sources),'ineligible source list')
        expected=[(*values,name,index) for name in f['source_order']
                  for index,values in enumerate(sources[name][1:],2)]
        records=list(s.Range('H2:K'+str(n+1)).Value2)
        from collections import Counter
        missing=Counter(expected)-Counter(records)
        extra=Counter(records)-Counter(expected)
        actual['reconciliation']=dict(rows=n,missing=sum(missing.values()),extra=sum(extra.values()),first=records[0],last=records[-1])
        check(not missing and not extra,'row or provenance mismatch')
        check(records==expected,'expected workbook tab order')
        expect('no previous result rows',s.Cells(n+2,8).Value2,None)
        expect('combined end',s.Cells(n+1,8).Value2,expected[-1][0])
        expect('combined first',s.Cells(2,8).Value2,expected[0][0])
    elif k=='B03':
        for j,(key,value) in enumerate(rows[1:]):
            expect('partition key',cell(2,j*4),key)
            expect('partition value',cell(2,j*4+1),value)
            expect('no extra rows',cell(3,j*4),None)
    elif k in ('B04','B12'):
        expect('before',cell(2,2),2)
        expect('after',cell(2,3),3)
        if k=='B04':
            for j,value in ((0,'["B"]'),(8,'C'),(12,'A')):
                expect('changed/added/removed',cell(2,j),value)
                expect('only one',cell(3,j),None)
    elif k=='B06':
        for i,(key,value) in enumerate(rows[1:],2):
            expect('left key',cell(i,1),key)
            expect('left value',cell(i,2),value)
            expect('joined',cell(i,3),25 if key=='B' else None)
        expect('unused key',cell(2,6),'C')
        expect('unused count',cell(3,6),None)
        expect('no multiplication',cell(5,1),None)
    elif k=='B07':expect('stacked',cell(3,2),2)
    elif k=='C10':expect('reference',s.Range('B2').Formula,'=$A$2&"A1"')
    elif k=='C11':expect('precedent',cell(2,1),'$A$2')
    elif k=='C09':expect('frozen',s.Range('B2').HasFormula,False);expect('value',s.Range('B2').Value2,2)
    elif k=='C06':
        expect('external cell',cell(2,0),'$B$2')
        expect('scan scope',cell(2,1),'Possible external reference (formula scan only)')
        check('rates.xlsx' in cell(2,2).lower() and not s.Range('B2').HasFormula,'dependency leaked or missing evidence')
    elif k.startswith('C') or k=='A16':
        hits=[cell(i,0) for i in range(2,max(11,s.UsedRange.Row+s.UsedRange.Rows.Count))]
        actual['hits']=hits
        if k=='C08':
            expect('literal only',cell(2,1),'Numeric literal 1.25')
            expect('no quoted digits',cell(3,0),None)
        if k=='C04':
            for i in (2,3,4):
                pos=hits.index('$B$'+str(i))+2
                expect('kind',cell(pos,1),'Formula')
                expect('normalized pattern',cell(pos,2),'=RC[-1]*2')
        if k=='A16':
            check(cell(hits.index('$B$2')+2,1).startswith('Invalid '),'validation violation')
            check(cell(hits.index('$B$3')+2,1)=='Unknown custom rule','custom rule classification')
        target='$B$3' if k in ('C01','C02','C03','C07','C12') else '$B$2'
        check(target in hits,'missing audit hit '+target)
        if k in ('C02','C03','C05'):check(len([v for v in hits if v])==1,'unexpected audit hit')
    elif k in ('E02','E03','F10'):
        expect('first mean',s.Range('B38').Value2,statistics.mean(rows[1]))
        check(s.Range('B38').HasFormula,'live formula')
        if k=='F10':
            expect('fixed center',s.Range('G3').Value2,1.5)
            expect('first shift',s.Range('J58').Value2,'R1')
            expect('sustained shift',s.Range('J67').Value2,'R1')
            s.Range('N25').Value2=1
            s.Calculate()
            expect('signal clears',s.Range('J58').Value2,'')
            expect('baseline unchanged',s.Range('G3').Value2,1.5)
            s.Range('N25').Value2=25
            s.Calculate()
        if k=='E02':expect('MR2',s.Range('F39').Value2,2);expect('MR3',s.Range('F40').Value2,1)
        before=s.Range('B38').Value2
        s.Range('N5').Value2+=5
        s.Calculate()
        expect('live edit',s.Range('B38').Value2,before+5/len(rows[0]))
    elif k in ('E01','E04','E05','E06','E07','E08','E10'):
        if k=='E05':expect('p',cell(2,6),.9);expect('bounded',cell(2,8),1)
        elif k=='E06':expect('u',cell(2,6),2)
        elif k=='E04':expect('subgroup mean',cell(2,5),3)
        else:expect('first observation',cell(2,5),1)
    elif k=='E09':expect('new sequence',cell(102,5),42)
    elif k.startswith('E'):
        x=[r[1] for r in rows[1:]]
        m=statistics.mean(x)
        within=statistics.mean(abs(a-b) for a,b in zip(x,x[1:]))*math.sqrt(math.pi)/2
        gap=16-m if k=='E16' else min(m-4,16-m)
        check(s.Cells(10,lane+10).HasFormula,'missing live mean')
        expect('mean',cell(10,10),m)
        if k=='E23':
            lsl,usl=cell(16,10),cell(20,10)
            expect('LSL',lsl,4)
            expect('USL',usl,16)
            for i,sd in enumerate((cell(12,10),cell(14,10))):
                expect('sd',sd,within if i==0 else statistics.stdev(x))
                expect('spread index',cell(3,6+3*i),(usl-lsl)/(6*sd))
                expect('centered index',cell(3,3*i),min(usl-cell(10,10),cell(10,10)-lsl)/(3*sd))
        expect('out of spec',cell(22,10),sum(t>16 or t<4 for t in x))
        if k!='E16':
            expect('Cpk',cell(3,0),gap/(3*within))
            expect('Ppk',cell(3,3),gap/(3*statistics.stdev(x)))
        s.Range('B2').Value2+=5
        s.Calculate()
        expect('mean after edit',cell(10,10),m+5/len(x))
    elif k=='F01':
        slots=s.Range('A2:C91').Value2
        check(set(slots)==set(itertools.product(range(1,11),range(1,4),range(1,4))),'90 unique slots')
    elif k in ('F03','F16'):
        p=(len(rows)-1)//9
        for phase in ('before','after_D2_plus_5'):
            if phase!='before':
                s.Range('D2').Value2+=5
                s.Calculate()
            oracle=DELTA['gage_crossed'][str(p)][phase]
            for i,key in enumerate(('EV','AV','interaction','PV','GRR','Total','ndc'),2):
                check(s.Cells(i,lane+1).HasFormula,'missing formula '+key)
                expect(phase+' '+key,cell(i,1),oracle[key])
    elif k=='H01':
        expect('Pareto fraction',cell(2,15),.75)
        expect('Pareto cumulative',cell(3,15),1)
    elif k=='H04':check(s.Shapes.Count>0,'missing fishbone')
    elif k in ('H09','I12'):
        expect('dashboard mean',s.Range('H2').Value2,50.5)
        check(s.Range('H2').HasFormula,'missing dashboard formula')
        s.Range('B2').Value2=51
        s.Calculate()
        expect('dashboard after edit',s.Range('H2').Value2,51)
    else:raise Blocked('No independent output check')
    charts=s.ChartObjects()
    actual['charts']=charts.Count
    if k in ('D04','D06','D07','D11','D14','H01','H09','I12','F03','F16') or (k.startswith('E') and k not in ORACLES):
        check(charts.Count>0,'missing chart')
    for i in range(1,charts.Count+1):
        obj=charts.Item(i)
        check(obj.Placement==3,'chart is not free floating')
        series=obj.Chart.SeriesCollection()
        check(series.Count>0,'no series')
        for j in range(1,series.Count+1):
            formula=series.Item(j).Formula
            actual.setdefault('series',[]).append(formula)
            import re
            refs=re.findall(r"(?:'((?:[^']|'')+)'|([\w.]+))!",formula)
            check('#REF!' not in formula and refs and all((a or b)==s.Name for a,b in refs),'chart reference '+formula)
