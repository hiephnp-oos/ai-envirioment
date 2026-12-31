from serialize_reference import reference_json
import csv,json,hashlib,math,unicodedata
from pathlib import Path
import numpy as np, scipy, statsmodels
from scipy.stats import norm,chi2
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.diagnostic import normal_ad
import pandas as pd
root=Path('tests/fixtures')
seed=160126
rng=np.random.default_rng(seed)
def write(name,rows):
    with (root/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f: csv.writer(f).writerows(rows)
h=['Part ID','Lot','Measurement','Machine','Supplier','Unit','Sequence','Tên 中文']
def series(n,g=1):
    return [h]+[[f'{i:05}','L'+str(i%g),8+i%5,'A','S','µH',i,'Đỗ'] for i in range(n)]
for n in (0,1,2,5,8,16,32,128,50000):write('n'+str(n),series(n,10 if n==50000 else 1))
write('groups',series(65,13))
write('reordered',[list(reversed(row)) for row in series(5)])
for i in range(2):
    rows=series(120)
    for j,r in enumerate(rows[1:]):
        r[4]='S'+str(i);r[2]=round(rng.normal(10,.3),6);r[1]='L'+str(j%2)
    write('weekly'+str(i),[row[::-1] if i else row for row in rows])
write('collision',[['Tên 中文',unicodedata.normalize('NFD',' Tên\t 中文 ')],[1,2]])
write('traps',[h]+[[x,'A',y,'M','S',u,i,'a,"b"\r\nc'] for i,(x,y,u) in enumerate(zip(['00123','=1','+4','-5','@A','00123','','x','w','z','p'],['1,5','1.5','1,234','1e-3','12x','0','','1e309','1e-400','12,34,567','TRUE'],['uH','μH','µH','mH','MH','H','','x','uH','uH','uH']))])
answers={'versions':[np.__version__,scipy.__version__,statsmodels.__version__],'relative':1e-6,'closedRelative':1e-9,
# centered squares sum 10, four df. Four bins, max belongs to last.
'n5':[5,10,math.sqrt(10/4),8,12,1,1,1,2],
# six sigma span =12, upper distance 4, lower 8
'nist':[1,4/6,4/6,8/6],'ndc':math.floor(1.41*4.95),'OEE':420/480*(756*.5/420)*720/756,'stack':[7,.3,math.hypot(.2,.1)]}
write('nist',[['Measurement'],[14],[16],[18]])
for name,x in [('stable',rng.normal(16,2,150).round(7)),('shift',np.r_[rng.normal(size=100),np.full(12,6)]),('constant',np.ones(100))]:
    write(name,[['Measurement','Sequence','Stage','Batch']]+[[v,i,i//100,i//5] for i,v in enumerate(x)])
    if name=='constant':continue
    n=len(x);s=x.std(ddof=1);m=x.mean();p=min(20-m,m-8)/(3*s);se=math.sqrt(1/(9*n)+p*p/(2*(n-1)))
    answers[name]=dict(mean=m,s=s,within=np.abs(np.diff(x)).mean()*math.sqrt(math.pi)/2,ad=list(normal_ad(x)),pp=2/s,ppk=p,ci=list(2/s*np.sqrt(chi2.ppf([.025,.975],n-1)/(n-1))),pkci=list(p+norm.ppf([.025,.975,.05])*se),ppm=1e6*(norm.cdf(8,m,s)+norm.sf(20,m,s)))
for name,interaction in [('gage',0),('cross',2)]:
    rows=[[p,a,t,round(p*5+a*.1+rng.normal()*.2+interaction*p*a,6)] for p in range(10) for a in range(3) for t in range(3)]
    rng.shuffle(rows);df=pd.DataFrame(rows,columns=['Part','Operator','Trial','Measurement']);write(name,[list(df)]+rows)
    table=anova_lm(ols('Measurement ~ C(Part)*C(Operator)',df).fit());pm,am,im,e=table.mean_sq
    if table.iloc[2,-1]>.05:e=(table.sum_sq.iloc[2:].sum()/78);im=e
    v=[e,max(0,(am-im)/30),max(0,(im-e)/3),max(0,(pm-im)/9)]
    answers[name]=dict(ms=list(table.mean_sq),variance=v,ndc=int(1.41*math.sqrt(v[-1]/sum(v[:3]))))
for name,rows in dict(oee=[['Planned','Down','Ideal','Total','Good'],[480,60,30,756,720],[480,60,60,756,720]],stack=[['Nominal','Tolerance','Sign','Unit'],[10,.2,1,'mm'],[3,.1,-1,'mm']],bomA=[['Parent','Child','Position','Quantity','Unit','Revision'],['P','A',1,1,'ea','A'],['P','B',2,2,'ea','A']],bomB=[['Parent','Child','Position','Quantity','Unit','Revision'],['P','C',3,1,'ea','A'],['P','B',2,2,'ea','B']],pareto=[['Category','Count']]+[[chr(65+i),12-i] for i in range(12)],attributes=[['Count','Size']]+[[i%4,10+i%3] for i in range(30)],wide=[['ID','A','B'],['001',1,2],['002',3,4]]).items():write(name,rows)
answers.update(pareto=[*range(12,3,-1),sum([3,2,1])],bom={'A':'Deleted','B':'Changed','C':'Added'})
# Write Excel inputs with explicit text types. Formula-like fixture strings must stay inert.
import sys
sys.path.insert(0,"tools")
from templates import save
from openpyxl import Workbook
for name in ['n5','reordered','weekly0','weekly1','traps','collision','groups','stable','shift','gage','cross','attributes','wide','bomA','bomB','oee','stack','pareto']:
    w=Workbook();ws=w.active;ws.title="Kiểm tra" if name!="reordered" else "检验"
    with open(root/(name+".csv"),encoding="utf-8-sig",newline="") as f:
        for i,row in enumerate(csv.reader(f),1):
            for j,val in enumerate(row,1):
                cell=ws.cell(i,j,val)
                if i>1 and name!="traps" and ws.cell(1,j).value in ["Measurement","Sequence","Batch","Quantity","Count","Size","Planned","Down","Ideal","Total","Good","Nominal","Tolerance","Sign"]:
                    cell.value=float(val)
                else:cell.data_type="s";cell.number_format="@"
    save(w,root/(name+".xlsx"))
w=Workbook();ws=w.active
for row in series(6):ws.append(row)
ws["C2"]=True;ws["C3"]="#DIV/0!";ws["C4"].number_format="yyyy-mm-dd";ws["C5"]=0;ws.row_dimensions[5].hidden=True;ws["A6"]="00123";ws["A7"]="00123"
save(w,root/"typed.xlsx")
# NIST 6.3.2.1 limits via scipy basic moments, independent of EngTools
xx=np.array([1.,2.,4.,6.,7.,11.]).reshape(3,2)
answers["xbarR"]=[float(xx.mean()),float(np.ptp(xx,axis=1).mean()*math.sqrt(math.pi)/2)]
answers["xbarS"]=[float(xx.mean()),float(np.std(xx,axis=1,ddof=1).mean()*math.sqrt(math.pi/2))]
answers["attribute"]={}
for kind in ["p","np","c","u"]:
    nn=np.array([10+i%3 if kind in ["p","u"] else 10 for i in range(30)])
    defects=np.arange(30)%4
    fraction=defects.sum()/nn.sum()
    center=fraction if kind in ["p","u"] else defects.mean()
    spread={"p":np.sqrt(fraction*(1-fraction)/nn),"np":np.sqrt(center*(1-fraction)),"u":np.sqrt(fraction/nn),"c":np.sqrt(center)}[kind]
    answers["attribute"][kind]=[center,np.broadcast_to(center+3*spread,nn.shape).tolist()]
Path('tests/reference/answers.json').write_text(reference_json(answers))
(root/'MANIFEST.json').write_text(json.dumps(dict(seed=seed,version=1,files={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted([*root.glob('*.csv'),*root.glob('*.xlsx')])}),indent=2))
