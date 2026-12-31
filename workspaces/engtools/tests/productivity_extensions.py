import sys,os,json,shutil,uuid,hashlib
from pathlib import Path
sys.path.insert(0,'tools')
import rc_windows as rc,excel_worker as w,excel_runner as r
out=Path('../prodtests');cases=r.inventory()
sha=hashlib.sha256(r.XLAM.read_bytes()).hexdigest()
spec=json.loads(Path('src/productivity.json').read_bytes())
results={}
with rc.fresh(True) as (a,pid):
 def run(n,*args):return a.Run("'EngTools.xlam'!"+n,*args)
 assert run('EngineSmoke')=='OK'
 for item in spec:
  key=item['candidate']
  if item['action']=='new':continue
  tool=item['target'].split('/')[0]
  token=uuid.uuid4().hex;root=Path(os.environ['TEMP'])/('ETQA_'+token);root.mkdir();(root/'validation.marker').touch()
  wb=a.Workbooks.Add(-4167);s=wb.Worksheets(1);s.Name='A';wb.Names.Add('_ETValidation','=146438',False)
  try:
   rows={'J08':[['Status','Qty'],['NG',3],['NG',1],['OK',3]],'J13':[[2],[None],[6]],'J16':[[4],[6]]}.get(key,[[2,3,4],[5,6,7]])
   area=w.write_grid(s,rows)
   if key=='J10':s.Range('C1').Formula='=A1+"A1"'
   if key in ['J20','J25']:
    wb.Worksheets.Add(After=s).Name='B';s.Activate()
    if key=='J20':s.Range('A1:C1').Formula='=1+1'
   if key=='J03':
    s.Shapes.AddPicture(str(Path('src/ribbon/v2/PNG32/A18.png').resolve()),False,True,0,0,200,100)
   if key=='J18':
    (root/'Input').mkdir()
    for f in ('one','two'):(root/'Input'/(f+'.csv')).write_text('ID,Value\nX,NG')
   area.Select();before=w.digest(s)
   def action(params):
    reply=run('ValidationAction',tool,cases[tool+'-functional']['route'],key+'|'+params,token)
    assert reply=='OK',reply
    assert w.digest(s)==before
   if key=='J23':
    s.Range('A1').Font.Bold=True;before=w.digest(s);action('{"mode":"save"}')
    s.Range('A1').Font.Bold=False;before=w.digest(s)
   action('')
   t=wb.Worksheets('A_01')
   if key=='J03':assert t.Shapes.Count==1 and abs(t.Shapes(1).Width/t.Shapes(1).Height-2)<.05
   if key=='J08':assert t.Range('A2:B2').Value2==(('NG',3),) and t.Range('A3').Value2 is None
   if key=='J10':assert t.Range('C1').Formula=='=B1+"A1"'
   if key=='J13':assert t.Range('A2').Value2==4
   if key=='J16':assert t.Range('A2').FormatConditions.Count==1
   if key=='J18':assert t.UsedRange.Rows.Count==2
   if key=='J20':assert t.Range('A2:B2').Value2==((2,3),)
   if key=='J23':assert t.Range('A1').Font.Bold
   if key=='J24':assert t.Shapes.Count==1 and t.Shapes(1).TextFrame2.TextRange.Text=='DRAFT'
   if key=='J25':assert t.Hyperlinks.Count==2
   if key=='J26':assert t.Range('A1:B1').Value2==(('A',False),)
   if key=='J28':assert t.UsedRange.Rows.Count>0 and 'gage' in str(t.UsedRange.Value2).lower()
   results[key]='PASS'
  except Exception as ex:results[key]='FAIL '+repr(ex)[:180];print(key,results[key],flush=True)
  finally:wb.Close(False);shutil.rmtree(root)
  (out/(sha[:12]+'-extensions.json')).write_text(json.dumps(results,indent=2))
print(len(results),list(results.values()).count('PASS'))
