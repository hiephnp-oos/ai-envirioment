// Rebuild rectangular Excel array results. No workbook edits from the worksheet function.
function linkedFit(p){
 var spec=p.charts[0],info=spec.extra.panel,v=info.numbers;
 var k=1,power=1;
 while(power<v.count){power*=2;k++;}
 var pad=Math.ceil(k/2)+1,bars=k+2*pad,constant=v.min===v.max;
 var width=constant?Math.max(1,Math.abs(v.min)*.01)/k:(v.max-v.min)/k;
 var x0=constant?v.min-(Math.floor(bars/2)+.5)*width:v.min-pad*width,span=bars*width;
 var rows=[[T("Center"),T("Count"),"X","Overall","X",T("Mean"),"X","LSL","X","USL","X",T("Target"),"Peak","KPI"]];
 var metrics=["cpk","ppk","cp","pp","count","average","within","overall","low","target","high","miss","min","median","max"].map(function(key){
  return v[key]===null||v[key]===undefined?"-":v[key];
 });
 var peak=0,i;
 for(i=0;i<=160;i++){
  var f=i/160,z=x0+f*span,bin=i-pad;
  var count=constant?(i===Math.floor(bars/2)?v.count:0):(bin>=0&&bin<k?p.rows[bin+1][3]:0);
  var density=v.overall?v.count*width*Math.exp(-.5*Math.pow((z-v.average)/v.overall,2))/(v.overall*Math.sqrt(2*Math.PI)):0;
  peak=Math.max(peak,count,density);
  rows.push([x0+(i+.5)*width,count,f,density,null,null,null,null,null,null,null,null,null,null]);
 }
 var traces=[{x:1,y:2,n:bars,style:"count"},{x:3,y:4,n:161,style:"overall"}],outside=[];
 [v.average,v.low,v.high,v.target].forEach(function(value,j){
  var col=4+j*2;
  if(value===null)return;
  var pos=(value-x0)/span;
  if(pos<0||pos>1)outside.push(rows[0][col+1]+" "+value);
  for(var r=1;r<=2;r++){
   rows[r][col]=pos;
   rows[r][col+1]=r===1?0:peak;
  }
  traces.push({x:col+1,y:col+2,n:2,style:["mean","limit","limit","target"][j]});
 });
 metrics.push(info.verdict+(outside.length?"   /   "+outside.join("   "):""));
 metrics.push(v.min,v.max,v.low,v.low,v.high,v.high,v.target,v.target);
 metrics.forEach(function(value,j){rows[j+1][13]=value;});
 for(i=1;i<=bars;i++)rows[i][12]=peak;
 p.rows=rows;
 spec.x=1;spec.y=traces.map(function(t){return t.y;});spec.end=rows.length;
 spec.extra={panel:info,linked:true,traces:traces,x0:0,x1:1};
 if(outside.length)spec.extra.scale={min:v.min,max:v.max,lsl:v.low,usl:v.high,target:v.target};
}

function linkPanels(){
 reports.forEach(function(p){
  if(p.charts.length&&p.charts[0].type==="fit"){linkedFit(p);return;}
  if(!p.charts.length||p.charts[0].extra.source)return;
  var control=p.charts[0].type==="control";
  if(control){
   p.rows[0].push("X signal","Spread signal");
   p.rows.slice(1).forEach(function(r){r.push(r[9]?r[5]:null,r[14]?r[10]:null);});
  }
  var col=p.rows[0].length;
  p.rows[0].push("Summary");
  p.rows.slice(1).forEach(function(r){while(r.length<=col)r.push("");});
  p.charts.forEach(function(c,i){
   c.extra.linked=true;c.extra.captionCol=col+1;
   p.rows[i+1][col]=c.extra.summary||c.title;
   if(control)c.extra.signalCol=c.y[0]===6?18:19;
   if(c.type==="pareto"){
    for(var j=c.start-1;j<c.end;j++)if(p.rows[j][4])p.rows[j][0]="* "+p.rows[j][0];
   }
  });
 });
}
function linkedGrid(q){
 var opt=JSON.parse(q.settings),mode=opt.mode;
 guard(/^(capability|dashboard|gage|pareto)$/.test(mode),T("Unsupported command."));
 var options=validate(mode,opt.options,true);
 if(mode==="capability"||mode==="dashboard"){
  cfg=options;
  var a=table(q.a);
  ["lsl","usl","target"].forEach(function(key,i){
   var re=[/^(lsl|lower spec limit)$/,/^(usl|upper spec limit)$/,/^(target|nominal)$/][i];
   var ix=a.h.map(norm).map(function(h){return re.test(h);}).indexOf(true);
   if(ix<0||!options[key])return;
   var values=a.r.map(function(r){return r[ix];}).filter(function(x){return !empty(x);}).map(function(x){return required(x);});
   guard(values.length&&values.every(function(x){return x===values[0];}),T("Check specification limits."));
   options[key]=String(values[0]).replace(".",options.decimal);
  });
 }
 run({mode:mode,options:options,a:q.a,quick:true,linked:true});
 var panel=reports[q.sheet];
 guard(panel&&panel.name===q.name&&panel.rows.length===q.height&&panel.rows[0].length===q.width,T("Invalid settings"));
 if(panel.name===T("Dashboard")||mode==="gage"){
  panel.rows.forEach(function(r){for(var j=0;j<r.length;j++)if(r[j]===null||r[j]===undefined)r[j]="";});
 }
 return {rows:panel.rows};
}
