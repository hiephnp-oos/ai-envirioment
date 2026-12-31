from pathlib import Path
from excel_cases import digest,check
import shutil,time
ROOT=Path(__file__).resolve().parents[1]
def exercise(app,run,job,root,token,wb,s,details,write):
 k=job['id'];kind=job['kind']
 grid={'A18':[['P01']],'A23':[['A',1],['B',2]],'A25':[[25.4]],'A26':[[45292,45296]],'A27':[['seed']],'C14':[['ID','Qty','Price'],['P01',2,3]]}.get(k,[['ID','Qty','Price'],['X',2,3],['Y',4,1],['Z',5,4],['U',2,1]])
 if len(grid)==len(grid[0])==1:
  area=s.Range('A1');area.Value2=grid[0][0];check(area.Value2==grid[0][0],'scalar fixture changed')
 else:area=write(s,grid)
 inp=root/'Input';inp.mkdir()
 if k=='A18':shutil.copyfile(ROOT/'src/ribbon/v2/PNG32/A18.png',inp/'P01.png')
 if k=='B19':
  for n in ['one.csv','two.csv']:(inp/n).write_bytes(b'ID,Value\nX,2')
 if k=='D16':
  for y in (1,140):
   ch=s.ChartObjects().Add(230,y,200,120).Chart;ch.SetSourceData(area)
 if k=='C13':wb.Names.Add('Bad','=#REF!')
 if k=='A19':
  s.Range('C1:C2').Value2=((8,),(9,));area=app.Union(s.Range('A1:A2'),s.Range('C1:C2'))
 if kind=='guard':s.Protect()
 before=digest(s)
 if kind=='guard':check(run('ValidationCancel',k)=='CANCELLED' and digest(s)==before and wb.Sheets.Count==1,'cancel changed input')
 details.update(replies=[],action_seconds=[])
 for index in range(1,3 if kind=='repeat' else 2):
  if index==2:
   mark=',' if app.DecimalSeparator=='.' else '.'
   app.UseSystemSeparators=False
   app.ThousandsSeparator=' '
   app.DecimalSeparator=mark
   details['second_decimal']=app.DecimalSeparator
   check(details['second_decimal']==mark,'decimal change')
  s.Activate();area.Select();start=time.monotonic()
  msg=run('ValidationAction',k,'productivity','',token)
  details['replies'].append(msg);details['action_seconds'].append(time.monotonic()-start)
  check(digest(s)==before,'source changed')
  if kind=='guard':
   check(msg.startswith('ERROR|') and job['guard_text'] in msg and wb.Sheets.Count==1,'guard '+msg);return
  check(msg=='OK' and wb.Sheets.Count==1+index,'production '+msg)
  t=wb.Worksheets('A_%02d'%index)
  if k=='A17':ok=t.Range('A1').Font.Bold and t.Range('B2').Value2==2
  if k=='A18':ok=t.Shapes.Count==1 and t.Shapes(1).Type==13
  if k=='A19':ok=t.Range('A1:A4').Value2==(('ID',),('X',),(8,),(9,))
  if k=='A20':ok=t.Range('A1:E3').Value2==tuple(zip(*grid))
  if k=='A21':ok=t.Range('A4').Value2 is None and t.Range('A5').Value2=='Z' and t.Range('A6').Value2=='U'
  if k=='A22':ok=t.Range('A1:A2').Value2==(('P-001',),('P-002',))
  if k=='A23':ok=t.Range('A1:B4').Value2==(('A',1),('A',2),('B',1),('B',2))
  if k=='A24':ok=t.Comments.Count==15 and t.Range('A1').Comment.Text()=='OK'
  if k=='A25':ok=t.Range('A1').Value2==1
  if k=='A26':ok=t.Range('A1').Value2==5
  if k=='A27':ok=t.Range('A1:A3').Value2==((1,),(2,),(3,)) and not t.UsedRange.HasFormula
  if k=='B17':ok=t.PageSetup.Orientation==2 and t.PageSetup.FitToPagesWide==1 and t.PageSetup.PrintArea=='$A$1:$C$5'
  if k=='B18':ok=t.Hyperlinks.Count==5 and t.Hyperlinks(1).SubAddress=="'A'!$A$1"
  if k=='B19':ok=set(r[0] for r in t.Range('A1:A2').Value2)=={'one.csv','two.csv'}
  if k=='C13':ok=any(x[0]=='Bad' and x[2]=='Broken' for x in t.UsedRange.Value2)
  if k=='C14':ok=t.Range('D2').Formula=='=B2*C2' and t.Range('D2').Value2==6
  if k=='D16':ok=t.ChartObjects().Count==2 and all(abs(o.Width-420)<1 and abs(o.Height-250)<1 and o.Chart.SeriesCollection().Count==2 for o in t.ChartObjects())
  check(ok,'output '+str(t.Range('A1:E6').Value2)[:250])
  details.setdefault('output_contract',[]).append(dict(id=k,sheet=t.Name,verified=bool(ok),source=before,output=digest(t)))
  if index==1:first=digest(t)
  else:check(first==digest(wb.Worksheets('A_01')),'first copy changed')
