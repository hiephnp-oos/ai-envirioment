import sys;sys.path.insert(0,'tools')
from pathlib import Path
import excel_runner as r,excel_worker as w,rc_windows as rc,json,hashlib,time
out=Path('../prodtests').resolve()
sha=hashlib.sha256(r.XLAM.read_bytes()).hexdigest();records={}
with rc.fresh(True) as (a,pid):
 def run(n,*args):return a.Run("'EngTools.xlam'!"+n,*args)
 assert run('EngineSmoke')=='OK' and run('FormSmoke')=='OK' and run('ValidationTips')==377
 for cid,job in r.inventory().items():
  if job['route']!='productivity' or (len(sys.argv)>1 and job['id'] not in sys.argv[1:]):continue
  job['guard_text']=run('Tr','Use a writable workbook with unprotected structure.')
  result=w.execute(a,run,job,out/cid)
  records[cid]=result
  if result['status']!='PASS':print(cid,result['error'][:155],flush=True)
  (out/(sha[:12]+'-delta.json')).write_text(json.dumps(dict(sha=sha,cases=records),default=str))
print(len(records),sum(i['status']=='PASS' for i in records.values()))
