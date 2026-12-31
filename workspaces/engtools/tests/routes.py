"""Exercise every new table-based calculation via the actual bridge and block protocol."""
import csv,json,math,subprocess
from pathlib import Path
import scipy.stats as st
from collections import Counter
from statistics import mean,stdev

def rows(*columns):
    return [[chr(65+i) for i in range(len(columns))],*map(list,zip(*columns,strict=True))]
cases={}
def case(k,data,expected,params='',other=None):
    cases[k]=(dict(op='feature',id=k,a=dict(rows=data),params=params,b=dict(rows=other) if other else None),expected)
x=[1,2,3,4,5]
a=rows(x)
b=rows(x,[3,5,7,9,11])
ids=rows(['001',1,1])
case('A02',ids,[[1],[1]],other=rows([1]))
case('A03',ids,[['001']],'different',rows([1]))
case('A04',ids,[['001','First'],[1,'First'],[1,'Duplicate']])
case('A05',rows([' a\xa0b ']),[['a b']])
case('A06',rows(['a::b']),[['a','','b']],':')
case('A07',rows(['1,5']),[[1.5]],',')
case('A08',rows(['29/02/2024']),[['2024-02-29']],'DMY')
case('A09',rows(['A','A','B'],[0,None,None]),[['A',0],['A',0],['B',None]])
case('A12',rows(['AA']),[['BB']],'A|B')
case('A13',rows(['AB12','AB13']),[[2,3,.75]])
case('A14',a,lambda z: len(set(t[1] for t in z))==3,'3|121')
case('A15',a,[[v] for v in reversed(x)],'desc')
case('B05',b,[[1,3,4,True]],'1|0',rows(x,[4,5,7,9,11]))
case('B16',b,[[1,3]],'ID|Measure')
case('D01',a,[['A',5,3,3,stdev(x),1,5,4,2,4]])
case('D02',rows([0,None,'a']),[['A',3,1,1,0,1,2]])
case('D03',a,[['A',5,3,3,stdev(x),1,5,4,2,4]])
case('D04',a,lambda z:len(z)==4 and sum(t[1] for t in z)==5)
for k in ['D05','D09']:case(k,rows([1,2,3,4,100]),lambda z:z[-1][6] is True and z[0][6] is False)
case('D06',rows([1,1,1]),[[1,1,2],[1,2,3],[1,3,4]])
case('D07',b,b[1:])
case('D08',b,[['A','B',5,1]])
case('D10',a,lambda z:abs(z[0][0]-st.anderson(x,method='interpolate').statistic)<1e-8)
case('D11',a,[[st.norm.ppf(.1),1]])
case('D12',a,[['Normal',3,math.sqrt(2)]])
case('D13',a,lambda z:abs(z[0][-1]-st.t.interval(.95,4,loc=3,scale=st.sem(x))[1])<1e-9)
case('D14',a,[[2,1,3,False]])
case('D15',rows(x,['p']*5,['t']*5),lambda z:z[0][1:]==[3,4,5])
case('E11',a,[[1,1,-3,3]],'0|1|1|3')
case('E12',a,[[1,.5,0,5,-5]],'0|1|0.5|5')
for k in ['E14','E20']:case(k,a,[['A',5,3,stdev(x),1,math.sqrt(math.pi)/2]],'0:6')
logvals=st.lognorm(s=.3,scale=10).ppf([(i+.5)/125 for i in range(125)])
shape,_,scale=st.lognorm.fit(logvals,floc=0)
case('E17',rows(logvals),lambda z:abs(z[0][3]-st.lognorm.ppf(.00135,shape,scale=scale))<1e-8,'3:20')
case('F02',a,lambda z:sorted(row[0] for row in z)==x,'42')
for k in ['F04','F12']:
    data=[['Part','Operator','Trial','Measurement']]+[[i+(10*j if k=='F12' else 0),j,t,i+j+t] for i in range(3) for j in range(2) for t in range(2)]
    case(k,data,[[.5 if k=='F12' else math.sqrt(math.pi)/2]])
ratings=[['Part','Operator','Trial','Assessed','Reference'],['P','A',1,1,0],['P','A',2,1,0]]
for k in ['F05','F06']:case(k,ratings,[['A',1,1,0,2,2,0,0,1,None]])
case('F07',rows(x,x),[[1,.2,1]])
case('F08',a,[[0,stdev(x),5]],'3')
case('F09',b,[[1,1]])
case('F11',a,[[0,2/(6*stdev(x))]],'3|10')
pairs=rows(x,x,[v+2 for v in x])
for k in ['F13','F14']:case(k,pairs,[[2,0,2,2]])
case('F15',pairs,[[1,2]],'1')
case('G02',a,[[0,0,4,1]],'3')
case('G03',b,lambda z:abs(z[0][3]-st.ttest_ind(x,[3,5,7,9,11],equal_var=False).pvalue)<1e-9)
case('G04',b,[[4,4*math.sqrt(2),4]])
case('G05',rows([0],[5]),[[0,.0625]],'0.5')
case('G06',rows([5,10],[10,20]),[[0,0,1]])
case('G07',rows([3,3],[4,4]),[[0,1]])
case('G08',rows([1,11],[9,3]),lambda z:abs(z[0][1]-.00275945618522)<1e-10)
case('G09',rows(x,x),[[1,4,4,1]])
case('G10',rows([1,2,4,5],['A','A','B','B']),[['A',9,1,18]])
case('G11',rows([i+j+t for i in range(2) for j in range(3) for t in range(4)],[i for i in range(2) for j in range(3) for t in range(4)],[j for i in range(2) for j in range(3) for t in range(4)]),lambda z:z[3][2]==18)
case('G12',rows([1,2],[3,4]),[[0,st.mannwhitneyu([1,2],[3,4],method='asymptotic').pvalue]])
case('G13',b,[[2,1,1,5]])
case('G14',rows(x,[v*v for v in x],[1+2*v+3*v*v for v in x]),[['Intercept',1,3],['A',2,3],['B',3,3]])
case('G15',a,lambda z:z[0][0]==34 and z[0][1]>=.8>z[0][2],'1|2|0.05|0.8|1')
case('G16',a,lambda z:len(z)==16 and set(Counter(tuple(t[1:]) for t in z).values())=={2},'3|2|121')
case('H02',rows(['a','a'],['A','B'],[1,2]),[['B',2]],'a')
case('H03',rows(['a','b'],[5,8],[2,1]),[['a',10,5,None,10/18]])
case('H05',rows(['a','a'],[1,2],[10,20]),[['a',.1,3,30]])
case('H06',b,[[4,4*math.sqrt(2)]])
case('H07',rows(['a'],['b'],[2],[0]),lambda z:z[0][1] is None)
case('H08',rows(['2025-01-02','2025-01-01'],[3,2],[10,10]),[['2025-01-01',.2]])
case('H10',rows(['TRAIN v1'],[500],[20],[1],[2],[20],[2]),[['TRAIN v1','Reject']])
case('H11',rows(['X','X','Y']),[['X',2]])
case('H12',rows(x,[1,1,0,0,1],[0,1,0,1,None]),[[1,2,1,2,1]])
expected={r['ID'] for r in csv.DictReader(open('src/features.csv')) if r['Route']=='feature'}
assert set(cases)==expected,expected^set(cases)
script="""
const fs=require('fs'),vm=require('vm'),ctx=vm.createContext({})
vm.runInContext(fs.readdirSync('src/engine').sort().map(p=>fs.readFileSync('src/engine/'+p,'utf8')).join('\\n'),ctx)
console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(q=>{
 const meta=ctx.bridge(JSON.stringify(q))
 if(meta.startsWith('!'))throw Error(q.id+meta)
 const block=ctx.bridge(JSON.stringify({op:'block',sheet:0,start:0}))
 if(block.startsWith('!')||block.split('\\n').length!==ctx.reports[0].rows.length)throw Error(q.id+' block')
 return ctx.reports[0].rows.slice(1)
})))
"""
actual=json.loads(subprocess.check_output(['node','-e',script],input=json.dumps([v[0] for v in cases.values()]).encode()))
for (k,(q,exp)),z in zip(cases.items(),actual,strict=True):
    if callable(exp):assert exp(z),(k,z)
    else:
        assert len(z)>=len(exp)
        for r,e in zip(z,exp):
            assert len(r)>=len(e)
            for v,w in zip(r,e):assert (math.isclose(v,w,rel_tol=1e-9,abs_tol=1e-9) if isinstance(w,(int,float)) and type(w)!=bool else v==w),(k,v,w)
print('PASS',len(cases),'production feature routes and block output')
