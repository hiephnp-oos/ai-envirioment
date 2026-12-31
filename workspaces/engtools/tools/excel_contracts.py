"""Additional seed-specific boundary experiments after checking the rendered workbook."""
import json,math
from statistics import NormalDist
from excel_cases import fixture,check,equal,benchmark,ORACLES,PROBES

def feature(k,rows=None,params=None):
    base=fixture(k)
    return dict(op='feature',id=k,a=dict(rows=rows or base['rows']),params=base.get('params','') if params is None else params)

def spc(rows,**opts):
    return dict(op='run',mode='spc',a=dict(rows=rows),options=dict(order='Sequence',**opts))

def blocks(k):
    # (request, panel, expected error substring or list of body cell checks).
    if k=='B01':
        files=[dict(name=name,rows=rows) for name,rows in [
            ('a',[['ID','Value'],['001',2]]),('b',[['Value','ID'],[3,'002']]),
            ('c',[['ID'],['003']]),('d',[['ID','Value','Lot'],['004',4,'L']])]]
        req=dict(op='run',mode='combine',files=files,options={})
        yield req,0,[(2,2,'value|lot'),(3,3,'lot')]+[(i,1,1) for i in range(4)]
        yield req,1,[(i,j,v) for i,row in enumerate([['001',2,None,'a',2],['002',3,None,'b',2],['003',None,None,'c',2],['004',4,'L','d',2]]) for j,v in enumerate(row)]
    if k=='B05':
        h=['ID','Value','Unit']
        def comparison(x,y,param,u='mm',dup=False):
            return dict(feature(k,[h,['001',x,'mm']],param),b=dict(rows=[h]+[['001',y,u]]*(2 if dup else 1)))
        yield comparison(2,3,'1|0'),0,[(0,3,True)]
        yield comparison(100,110,'0|0.1'),0,[(0,3,True)]
        yield comparison(100,112,'0|0.1'),0,[(0,3,False)]
        yield comparison(2,3,'1|0','kg'),0,'Unit mismatch'
        yield comparison(2,3,'1|0',dup=True),0,'Duplicate lookup'
    if k=='B07':
        wide=[['ID','X','Y'],['001',None,2],['002',4,5]]
        stacked=[['ID','Variable','Value'],['001','X',None],['001','Y',2],['002','X',4],['002','Y',5]]
        for mode,src,want in [('stack',wide,stacked),('unstack',stacked,wide)]:
            yield dict(op='run',mode=mode,a=dict(rows=src),options=dict(keys='ID')),0,[(i,j,v) for i,row in enumerate(want[1:]) for j,v in enumerate(row)]
        yield dict(op='run',mode='unstack',a=dict(rows=stacked+[stacked[1]]),options=dict(keys='ID')),0,'Duplicate keys'
    if k=='B12':
        q=dict(op='run',mode='compare',options=dict(keys='ID'),a=dict(rows=[['ID','Value'],['a',2],['b',3]]),b=dict(rows=[['ID','Value'],['a',4],['b',3]]),beforeFormulas={'3:1':'=1+2'},afterFormulas={'3:1':'=2+1'})
        yield q,0,[(0,2,2),(0,3,4)]
        yield q,3,[(0,2,'=1+2'),(0,3,'=2+1')]
    if k=='B16':
        yield feature(k,[['ID','é'],['001',5]],'Key|e\u0301'),0,[(0,0,'001'),(0,1,5)]
        yield feature(k,params='é|e\u0301'),0,'duplicate header'
        yield feature(k,[['é','e\u0301'],[2,3]],'X|Y'),0,'duplicate header'
    if k=='D13':
        yield feature(k,params='mean'),0,[(0,10,1.0367568385),(0,11,4.9632431615)]
        yield feature(k,[['Y']]+[[0]]*5,'proportion'),0,[(0,2,0),(0,4,0),(0,5,.4344824648),(0,6,'Wilson 95%')]
        yield feature(k,params='proportion'),0,'Binary'
    if k=='E14':
        f=fixture(k)
        for i,spec in enumerate(f['params'].split('|')):
            yield feature(k,[[r[i]] for r in f['rows']],spec),0,[(0,j,v) for r,j,v in f['cells'] if r==i]
        yield feature(k,params='95:105|:|9.8:10.2'),0,[(1,10,'Missing limits')]+[(r,j,v) for r,j,v in f['cells'] if r!=1]
    if k=='E19':
        rows=[['Sequence','Measurement','Shift','Unit']]+[[i,i+off,shift,'mm'] for off,shift in [(0,'A'),(1,'B')] for i in range(1,6)]
        def grouped(a):
            return dict(op='run',mode='capability',a=dict(rows=a),options=dict(order='Sequence',groups='Shift',unitColumn='Unit',unit='mm',lsl='0',usl='6'))
        vals=[1/math.sqrt(2.5),2/(3*math.sqrt(2.5))]
        yield grouped(rows),2,[(0,9,vals[0]),(1,9,vals[1])]
        for i in range(2):yield grouped(rows[:1]+rows[1+5*i:6+5*i]),2,[(0,9,vals[i])]
        yield grouped(rows[:-1]+[[5,6,'B','kg']]),2,'mixed units'
    if k=='E20':
        rows=[['A','B']]+[[i,i] for i in range(1,6)]
        yield feature(k,rows,'0:6|:6'),0,'Incomparable'
        yield feature(k,rows,'0:6|0:6'),0,[(0,0,'A'),(1,0,'B'),(0,6,2/math.sqrt(math.pi)),(1,6,2/math.sqrt(math.pi))]
        yield feature(k,[['A','B'],[1,2],[1,3]],'0:6|0:6'),0,'Incomparable'
    if k in ('E21','E22','E15'):
        def study(values,lo='0',hi='20'):
            return dict(op='run',mode='capability',a=dict(rows=[['Sequence','Measurement']]+[[i,v] for i,v in enumerate(values)]),options=dict(order='Sequence',lsl=lo,usl=hi))
        x=[10+NormalDist().inv_cdf(((i*9)%25+.5)/25) for i in range(25)]
        yield study(x[:-1]),2,[(0,1,'Verdict withheld: Preliminary'),(0,25,'Not shown (n < 25)')]
        # chi-square 2.5% quantile at df=24 from independent statistical tables.
        from statistics import stdev
        yield study(x),2,[(0,25,20/(6*stdev(x))*math.sqrt(12.4011502174/24))]
        yield study(x*4),2,[(0,1,'Meets threshold')]
        yield study(x*4+[40]),2,[(0,1,'Verdict withheld: Signals')]
        yield study(x,'30','20'),2,'limit'
    if k=='G12':
        yield feature(k,[['X','Y'],[2,2],[2,2]]),0,'All observations tied'
        yield feature(k,[['X','Y'],[1,1],[2,2]],'paired'),0,'All paired differences zero'
        yield feature(k,[['X','Y'],[2,1],[2,2],[4,3]],'paired'),0,[(0,0,0),(0,2,1),(0,3,True)]
        yield feature(k,[['X','Y'],[1,3],[2,4]],'kruskal'),0,[(0,0,2.4),(0,2,.12133525036)]
    if k=='H08':
        yield feature(k,[['Week','Count','Volume'],[1,1,2],[1,1,8],[3,2,20]]),0,[(0,1,.2),(1,0,2),(1,1,None),(2,1,.1)]
    if k=='H11':
        yield feature(k,[['X','Y'],[0,0],[1,0],[2,0],[-1,1]],'grid|0|0|1|1|2|1'),0,[(0,0,'1,1'),(0,1,1),(1,0,'2,1'),(1,1,1),(2,0,'Outside'),(2,2,4),(3,2,5)]
        yield feature(k,[['X','Y'],[0,0],[1,0],[2,0],[-1,1]],'grid|0|0|1|1|2|1'),1,[(i,j,v) for i,name in enumerate(['1,1','2,1','Outside','Outside']) for j,v in [(0,i+2),(3,name)]]
    for probe in PROBES:
        if probe['id']==k:
            yield probe['request'],0,probe['error'] or [(i-1,j,w) for panel,i,j,w in probe['checks'] if panel==0]
    if k=='A09':
        rows=[['Lot','Value'],['A',7],['A',''],['A',None],['B',None],['B',0],['B',None],['B',' ']]
        yield dict(feature(k,rows),formulaCells={'1:1':True}),0,[(i,1,v) for i,v in enumerate([7,'',7,None,0,0,' '])]
    if k=='A12':
        rows=[['Left','Right'],['AA','A'],['A','AB']]
        yield dict(feature(k,rows,'A|B'),formulaCells={'1:0':True}),0,[(0,0,'BB'),(0,1,'B'),(1,0,'A'),(1,1,'BB')]
    if k=='D12':
        logs=[math.log(x) for x in range(1,6)]
        import statistics
        yield feature(k),0,[(0,4,'Mean / MLE SD'),(1,0,'Lognormal'),(1,1,statistics.mean(logs)),
                              (1,2,statistics.pstdev(logs)),(1,4,'Log mean / log MLE SD')]
    if k=='G12':
        # Pooled ranks 1,3,3,3,5,6 give U=1 and tie correction 24.
        z=(4.5-1-.5)/math.sqrt(9/12*(7-24/30))
        yield feature(k,[['X','Y'],[1,2],[2,4],[2,5]]),0,[(0,0,1),(0,1,2*NormalDist().cdf(-z)),(0,2,'Normal approximation, tied midranks, continuity 0.5')]
    if k=='E17':
        yield feature(k,fixture(k)['rows'][:100]),0,'at least 100'
        yield feature(k,[['X']]+[[1]]*50+[[100]]*50),0,'Lognormal fit rejected'
    if k=='B06':
        q=dict(op='run',mode='merge',options=dict(keys='ID'),a=dict(rows=fixture(k)['rows']),b=dict(rows=[['ID','Lot'],['B',1],['B',2]]))
        yield q,0,'Duplicate keys'
    if k in ('E01','E07','E08'):
        a=[['Sequence','Measurement']]+[[i,9 if i%2==0 else 11] for i in range(1,101)]
        sigma=math.sqrt(math.pi)
        if k=='E01':
            yield spc(a),1,[(0,10,'I-MR')]
            yield spc(a),0,[(0,6,10),(0,7,10-3*sigma),(0,8,10+3*sigma)]
            for n,kind in [(2,'Xbar-R'),(12,'Xbar-S')]:
                z=[a[0]+['Subgroup']]+[[i,9+2*(i%2),i//n] for i in range(n*3)]
                sd=sigma if n==2 else math.sqrt(n/2)*math.gamma((n-1)/2)/math.gamma(n/2)
                yield spc(z,subgroup='Subgroup'),1,[(0,10,kind)]
                yield spc(z,subgroup='Subgroup'),0,[(0,6,10),(0,7,10-3*sd/math.sqrt(n)),(0,8,10+3*sd/math.sqrt(n))]
            for kind,typ,denom,cl,sd in [('p','defectives',20,.2,math.sqrt(.016)),('np','defectives',10,2,math.sqrt(1.6)),('c','defects',10,2,math.sqrt(2)),('u','defects',20,.2,math.sqrt(.02))]:
                z=[a[0]+['Size'],[1,2,10],[2,denom//5,denom]]
                yield spc(z,type=typ),1,[(0,10,kind)]
                yield spc(z,type=typ),0,[(0,6,cl),(0,7,max(0,cl-3*sd)),(0,8,cl+3*sd)]
            yield spc(z,type='count'),0,'Check data type'
        else:
            future=[a[0]]+[[i,11 if i<109 else 20] for i in range(101,110)]
            q=dict(spc(future),mode='update',b=dict(rows=a))
            if k=='E07':
                yield q,0,[(108,9,'1,2')]
                yield q,1,[(0,11,1)]
            else:
                yield spc(a,freeze='yes'),0,[(0,6,10),(0,7,10-3*sigma),(0,8,10+3*sigma)]
                yield q,0,[(108,6,10),(108,7,10-3*sigma),(108,8,10+3*sigma)]
                yield spc(a[:-1],freeze='yes'),0,'Preliminary limits'
    if k=='G16':
        for reps in [1,2]:
            random_order=list(range(1,8*reps+1))
            seed=121
            for size in range(len(random_order),1,-1):
                seed=16807*seed%2147483647
                j=size*seed//2147483647
                random_order[size-1],random_order[j]=random_order[j],random_order[size-1]
            yield feature(k,params=f'3|{reps}|121'),0,[(i,j,v) for i,t in enumerate(random_order) for j,v in enumerate([t]+[1 if (t-1)&(1<<bit) else -1 for bit in range(3)])]
    if k=='H10':
        keys=['TRAIN','rev1','site','code','level','normal','AQL','units']
        req=feature(k,[list('abcdefghijk'),keys+[500,20,1]])
        plan=keys+[1,600,20,1,2,'Synthetic','single']
        for records,msg in [([plan],[(0,1,'Accept'),(0,9,'No shipment authorization.')]),
                            ([plan,plan],'overlapping'),([plan[:-1]+['arrow']],'unresolved redirect'),
                            ([['UNKNOWN']+plan[1:]],'Plan not found')]:
            yield dict(req,b=dict(rows=[list('abcdefghijklmno')]+records)),0,msg
    if k=='A13':yield feature(k,[['ID'],['a'],['']]),0,'Blank key'
    if k=='F12':
        rows=fixture(k)['rows']
        yield feature(k,rows+[rows[1]]),0,'Duplicate keys'
    if k=='G06':
        yield feature(k,[['Success','N'],[1,5],[2,5]]),0,[(0,5,True),(0,6,'Use Fisher exact test')]
    if k=='F04':
        a=fixture(k)['rows']
        yield feature(k,[a[0]]+[r[:3]+[r[0]+r[2]] for r in a[1:]]),0,[(0,1,0),(0,6,'Negative AV variance truncated to zero')]
    if k=='A07':
        yield feature(k,[['ID','Value'],['001','1.5']],','),0,'finite decimal'
        yield feature(k,[['Lot','Mass'],['007','1,5']],',|no|Mass'),0,[(0,0,'007'),(0,1,1.5)]
    if k=='D07':
        yield feature(k),1,[(0,0,1),(0,1,3)]
        yield feature(k,[['X','Y'],[None,2],[3,4]]),0,'two complete pairs'
    if k=='H02':
        yield feature(k,[['Parent','Child','Count'],['A','(Missing)',1],['A',None,2]],'A'),0,[(0,0,'(Missing) *'),(0,1,2),(1,0,'(Missing)'),(1,1,1)]
    x=[['A'],[1],[2],[3]]
    if k=='A02':
        request=feature(k)
        request['b']=dict(rows=[['ID']])
        yield request,0,'at least one lookup value'
    if k=='A04':yield feature(k,[['Key'],['A'],['A'],['A'],['B']]),0,[(i,1,t) for i,t in enumerate(['First','Duplicate','Duplicate','First'])]
    if k=='A05':yield feature(k,[['Name'],['a b']]),0,[(0,0,'a b')]
    if k=='A08':
        for v,message in [('03/04/26','four-digit year'),('31/02/2024','calendar date')]:
            yield feature(k,[['Date'],[v]]),0,message
    if k in ('A14','F02'):
        f=fixture(k)
        population=list(range(2,len(f['rows'])+1))
        seed=int(f['params'].split('|')[-1])
        for size in range(len(population),1,-1):
            seed=16807*seed%2147483647
            j=size*seed//2147483647
            population[size-1],population[j]=population[j],population[size-1]
        expected=[(i,len(f['rows'][0]),v) for i,v in enumerate(population[:3 if k=='A14' else 5])]
        for _ in range(2):yield feature(k),0,expected
    if k=='A14':yield feature(k,params='6|121'),0,'Sample exceeds population'
    if k=='A15':yield feature(k,[['X','ID'],[1,'a'],[2,'b'],[1,'c']]),0,[(i,1,v) for i,v in enumerate(['b','a','c'])]
    if k=='D01':
        yield feature(k,x),0,[(0,2,2),(0,4,1)]
        yield feature(k,x[:2]),0,[(0,4,None)]
    if k=='D08':yield feature(k,[['X','Y'],[1,4],[2,4],[3,4]]),0,[(0,2,3),(0,3,None)]
    if k=='D10':yield feature(k,[['X'],[3],[3],[3]]),0,'nonconstant'
    if k=='D11':
        yield feature(k,[['X'],[2],[1],[2],[3]]),0,[(i,0,NormalDist().inv_cdf((i+.5)/4)) for i in range(4)]+[(1,1,2),(2,1,2)]
    if k=='D14':
        yield feature(k,[['X'],[3],[1],[2],[2]]),0,[(i,j,v) for i,a in enumerate([3,1,2,2]) for j,v in enumerate([i+2,a,2,a==2])]
    if k in ('E02','E10'):
        a=[['Sequence','Measurement','Stage']]+[[i+1,t,'A' if i<3 else 'B'] for i,t in enumerate([1,3,2,11,12,13])]
        yield spc(a,stage='Stage'),0,[(1,10,2),(2,10,1),(3,10,None),(3,9,'')]
        if k=='E10':
            a=[r[:] for r in a]
            a[-1][-1]='A'
            yield spc(a,stage='Stage'),0,'Stage must be contiguous'
    if k in ('E03','E04'):
        a=[['Sequence','Measurement','Batch']]+[[i+1,i%3,'a' if i<5 else 'b'] for i in range(17)]
        if k=='E03':yield spc(a,subgroup='Batch',chart='Xbar-R'),0,'Xbar-S'
        else:
            import statistics
            samples=[[r[1] for r in a[1:] if r[2]==key] for key in ('a','b')]
            center=statistics.mean(v for group in samples for v in group)
            pooled=math.sqrt(sum((len(s)-1)*statistics.variance(s) for s in samples)/15)
            sd=pooled/(math.sqrt(2/15)*math.gamma(8)/math.gamma(7.5))
            yield spc(a,subgroup='Batch',chart='Xbar-S'),0,[(i,j,v) for i,n in enumerate((5,12)) for j,v in ((3,n),(7,center-3*sd/math.sqrt(n)),(8,center+3*sd/math.sqrt(n)))]
            yield spc(a[:7],subgroup='Batch',chart='Xbar-S'),0,'two'
    if k in ('E05','E06'):
        a=[['Sequence','Measurement','Size'],[1,1,3],[2,2,4]]
        if k=='E05':
            yield spc(a,type='defectives',chart='np'),0,'Incompatible chart. Recommended: p'
            b=benchmark('04-P-chart.csv')
            b[0]=a[0]
            yield spc(b,type='defectives',chart='p'),2,[(0,4,.9+3*.3/math.sqrt(10)),(0,6,1)]
        else:
            a[-1][-1]=0
            yield spc(a,type='defects',chart='u'),0,'Positive denominator'
    if k=='E11':
        yield feature(k,params='0|1|0|3'),0,'Lambda'
        yield feature(k),0,[(i,1,i+1) for i in range(5)]
    if k=='E12':
        yield feature(k,[['A'],[0],[0],[4],[4],[4]]),0,[(0,1,0),(1,2,0),(4,1,10.5)]
    if k in ('E13','E16','E18','E23'):
        def cap(vals,**limits):
            return dict(op='run',mode='capability',a=dict(rows=[['Sequence','Measurement']]+[[i+1,t] for i,t in enumerate(vals)]),options=dict(order='Sequence',**limits))
        if k=='E13':
            yield cap(range(8,13),lsl='4',usl='16'),2,[(0,9,6/(3*math.sqrt(2.5)))]
            yield cap([10]*30,lsl='4',usl='16'),2,[(0,9,None)]
        if k=='E16':
            values=[r[1] for r in benchmark('01-CTQ.csv')[1:]]
            yield cap(values,usl='50'),2,[(0,4,None),(0,8,None),(0,6,1.64222367),(0,10,1.56832407)]
        if k=='E18':yield cap([10]*99+[17],lsl='4',usl='16'),2,[(0,18,10000)]+[(0,j,None) for j in range(19,25)]
        if k=='E23':yield cap([8,9,10,11,12]*20,lsl='4',usl='16'),2,[(0,9,2/math.sqrt(200/99))]
    if k=='F03':
        yield dict(op='run',mode='gage',options={},a=dict(rows=fixture(k)['rows'][:-1])),0,'balanced crossed'
    if k=='F04':yield feature(k),0,[(0,1,math.sqrt(math.pi/4*5/6))]
    if k in ('F05','F06'):
        rows=benchmark('02-Attribute.csv')
        yield feature('F05',rows),0,[(1,1,50),(1,2,50),(1,3,49)]
        if k=='F06':
            yield feature('F05',[r[:-1] for r in rows]),0,[(i,j,None) for i in range(3) for j in range(3,10)]
            yield feature('F06',[r[:-1] for r in rows]),0,'Reference required'
    if k=='F07':yield feature(k,[['A','B'],[1,1],[1,1]]),0,'Kappa undefined'
    if k=='F09':yield feature(k,[['X','Y'],[2,2],[2,3]]),0,'Constant reference'
    if k=='F11':
        yield feature(k),0,[(0,2,2/(6*math.sqrt(2.5)))]
        yield feature(k,[['X'],[3],[3],[3]]),0,'Positive tolerance and SD'
    if k=='F12':yield feature(k,ORACLES['F04']['rows']),0,'not nested'
    if k=='F13':
        a=fixture(k)['rows']
        yield feature(k,[a[0],*reversed(a[1:])]),0,[(0,0,2),(0,1,0)]
        yield feature(k,a+[a[1]]),0,'Duplicate keys'
    if k=='F14':yield feature(k),0,[(0,4,'Constant difference')]
    if k=='F15':yield feature(k,params='0'),0,'Positive Y/X'
    if k=='G03':
        a=fixture(k)
        yield feature(k,[r[::-1] for r in a['rows']]),0,[(0,0,4),(0,3,a['cells'][0][2])]
        yield feature(k),0,[(0,0,-4)]
    if k=='G07':yield feature(k,[['A','B'],[0,0],[1,1]]),0,'Zero marginal'
    if k=='G09':yield feature(k,[['A','B'],[1,3],[2,3],[3,3]]),0,'Zero sample variance'
    if k=='G11':yield feature(k,fixture(k)['rows'][:-1]),0,'Balanced crossed'
    if k=='G14':yield feature(k,[['A','B','Y']]+[[i,i,2*i] for i in range(5)]),0,'Rank deficient'
    if k=='H03':yield feature(k,[['A','B','C'],['a',5,None],['b',8,1]]),0,'finite decimal'
    if k=='H05':yield feature(k,[['Group','Count','N'],['a',1,2],['a',1,8]]),0,[(0,1,.2),(0,2,2),(0,3,10)]

def atom(v):
    if not v:return None
    if v[0]=='n':return float(v[1:])
    if v[0]=='b':return v=='b1'
    if v[0]=='s':return v[1:].replace('%09','\t').replace('%0A','\n').replace('%0D','\r').replace('%25','%')
    raise ValueError('Unexpected type '+v[:20])

def validate(raw,expected):
    if isinstance(expected,str):
        check(raw.startswith('!') and expected.lower() in raw.lower(),'Expected '+expected+' but got '+raw[:100])
        return raw[:120]
    check(not raw.startswith('!'),raw[:120])
    values=[[atom(v) for v in row.split('\t')] for row in raw.split('\n')[1:]]
    observed=[]
    for i,j,w in expected:
        v=values[i][j]
        check(equal(v,w),f'{i},{j}: {v!r} != {w!r}')
        observed.append([i,j,v])
    return observed

def boundaries(k,run,details):
    for q,index,expected in blocks(k):
        entry=dict(panel=index,expected=expected)
        details.setdefault('boundary',[]).append(entry)
        raw=run('ValidationBlock',json.dumps(q,ensure_ascii=False),index)
        entry['actual']=validate(raw,expected)
