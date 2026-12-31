"""Exercise actual result predicates on synthetic snapshots. No Excel credit."""
import sys,copy
from types import SimpleNamespace as Box
sys.path.insert(0,'tools')
from excel_cases import fixture,verify

class Snapshot:
    Name='A_01'
    def __init__(self):
        self.grid={}
    def Cells(self,r,c):return Box(Value2=self.grid.get((r,c)))
    def Range(self,ref):
        if ref=='A1:AZ1':return Box(Value2=(tuple(self.grid.get((1,j)) for j in range(1,53)),))
        assert ref.startswith('H2:K')
        return Box(Value2=self.records)
    def ChartObjects(self):
        series=Box(Count=1,Item=lambda i:Box(Formula='=SERIES(,A_01!$E$2:$E$3,A_01!$F$2:$F$3,1)'))
        return Box(Count=1,Item=lambda i:Box(Placement=3,Chart=Box(SeriesCollection=lambda:series)))

def exercise(k,s,f,valid=True):
    try:verify(k,s,f,dict(checks=[]))
    except AssertionError:
        if valid:raise
    else:assert valid,'accepted corrupt '+k

for large in (False,True):
    for order in (['Lookup','A'],['A','Lookup']):
        f=dict(fixture('B02',large),source_order=order)
        s=Snapshot()
        n=50000 if large else 100
        offset={'Lookup':n//2,'A':0}
        s.records=[(offset[name]+i,offset[name]+i+1,name,i+2) for name in order for i in range(n//2)]
        s.grid={(1,8):'ID',(2,8):s.records[0][0],(n+1,8):s.records[-1][0]}
        exercise('B02',s,f)
        for bad in (s.records[1],(0,1,'A_01',2),s.records[0][:3]+(500,)):
            s.records[0]=bad
            exercise('B02',s,f,False)
        s.records[0]=(offset[order[0]],offset[order[0]]+1,order[0],2)
        s.records[1],s.records[2]=s.records[2],s.records[1]
        exercise('B02',s,f,False)
for col in (21,28):
    f=fixture('D07')
    s=Snapshot()
    s.grid={(1,5):'X',(1,6):'Y',(2,5):1,(2,6):11,(3,5):3,(3,6):13,
            (1,col):'Excluded count',(1,col+1):'Source row',(2,col):1,(2,col+1):3}
    exercise('D07',s,f)
    for pos in [(1,col),(2,col),(2,col+1),(3,6),(4,5),(3,col+1)]:
        invalid=copy.deepcopy(s)
        invalid.grid[pos]=99
        exercise('D07',invalid,f,False)
print('B02 tab order, provenance and D07 dynamic report regression passed')
