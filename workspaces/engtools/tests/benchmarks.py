"""Independent expectations and cross-language checks. No Excel claims."""
import csv, json, math, statistics as st, subprocess
from pathlib import Path
from scipy import stats

def read(name):
    with open(Path('tests/benchmark')/name,encoding='utf-8-sig') as stream:
        return [[float(v) if v.replace('.','',1).isdigit() else v for v in row] for row in csv.reader(stream)]

def close(x,y):
    assert math.isclose(x,y,abs_tol=1e-9,rel_tol=1e-9),(x,y)

ctq,ratings,pairs,counts=map(read,['01-CTQ.csv','02-Attribute.csv','03-Paired.csv','04-P-chart.csv'])
js="""
const fs=require('fs'),vm=require('vm'),ctx=vm.createContext({})
vm.runInContext(fs.readdirSync('src/engine').sort().map(p=>fs.readFileSync('src/engine/'+p,'utf8')).join('\\n'),ctx)
function get([id,rows,params]){
 if(id==='p'){
  ctx.cfg={rules:'12'}
  const points=rows.slice(1).map(r=>({v:r[1],n:r[2]}))
  ctx.model(points,'p')
  return points[0]
 }
 const answer=ctx.bridge(JSON.stringify({op:'feature',id,a:{rows},params}))
 if(answer[0]==='!')throw Error(answer)
 return ctx.reports[0].rows.slice(1)
}
console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(get)))
"""
sample=[1,2,4,6,9]
inputs=[['E14',ctq,'95:105|:50|9.8:10.2'],['F06',ratings],['F05',[r[:-1] for r in ratings]],['F14',pairs],['F15',pairs,'1'],['p',counts],['G02',[['X']]+[[v] for v in sample],'1'],['G08',[['A','B'],[1,9],[11,3]]],['G05',[['Success','Trials'],[0,5]],'0.5']]
caps,attribute,blind,agreement,deming,point,tt,fish,binom=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(inputs).encode()))
for j,(_,_,lo,hi,*expected) in enumerate(read('01-Expected.csv')[1:]):
    x=[r[j] for r in ctq[1:]]
    m,s=st.mean(x),st.stdev(x)
    mr=st.mean(abs(a-b) for a,b in zip(x,x[1:]))
    w=mr*math.sqrt(math.pi)/2
    gap=min(hi-m,m-lo if lo!='' else math.inf)
    for v,actual,ref in zip([m,s,mr,w,gap/(3*w),gap/(3*s),0],caps[j][2:9],expected,strict=True):
        close(v,actual)
        assert abs(v-ref)<1e-7
assert attribute[1][1:4]==[50,50,49]
assert [sum(row[j] for row in attribute) for j in range(4,8)]==[3,225,1,225]
assert all(row[3:]==[None]*7 for row in blind)
assert agreement[0][:4]==[2,0,2,2] and deming[0]==[1,2]
p=sum(r[1] for r in counts[1:])/sum(r[2] for r in counts[1:])
close(point['mid'],p)
for sign,key in [(1,'high'),(-1,'low')]:close(point[key],p+sign*3*math.sqrt(p*(1-p)/10))
ref=stats.ttest_1samp(sample,1)
close(tt[0][1],ref.statistic)
close(tt[0][3],ref.pvalue)
close(fish[0][1],stats.fisher_exact([[1,9],[11,3]]).pvalue)
close(binom[0][1],stats.binomtest(0,5).pvalue)
print('PASS three CTQs, attribute denominators with/without reference, paired bias, Deming, p limits, t, Fisher and binomial')
