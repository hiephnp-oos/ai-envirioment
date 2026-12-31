/* Synthetic data only. Park-Miller 16807, version 1. */
function etRandom(o,input){
 var seed=o.seed==null?1+Math.floor(Math.random()*2147483646):o.seed,state=seed;
 function integer(x,min,max){guard(typeof x==="number"&&x%1===0&&x>=min&&x<=max,"Invalid integer or capacity");return x;}
 function real(x){guard(typeof x==="number"&&isFinite(x)&&Math.abs(x)<=1e12,"Invalid numeric parameter");return x;}
 function next(){state=state*16807%2147483647;return (state-1)/2147483646;}
 integer(seed,1,2147483646);
 var mode=o.mode||"integer",i,j,k,v,a=[],rows=[],n=integer(o.rows==null?(o.count==null?10:o.count):o.rows,1,100000),m=integer(o.columns==null?1:o.columns,1,512),N=n*m;
 guard((o.unique==null||typeof o.unique==="boolean")&&N<=100000&&!(o.rows!=null&&o.count!=null),"Output size");
 function permute(list){for(var t=list.length-1;t>0;t--){var b=Math.floor(next()*(t+1)),tmp=list[t];list[t]=list[b];list[b]=tmp;}return list;}
 if(mode==="shuffle"){
  guard(o.count==null&&o.rows==null&&o.columns==null&&input.length>1&&!o.unique&&!o.sort&&input.length*input[0].length<=100000,"Select records, no sort or unique");
  return {rows:permute(input.slice()),info:"Synthetic shuffle PM1 seed "+seed};
 }
 var prec=integer(o.precision==null?(mode==="integer"?0:2):o.precision,0,8),factor=Math.pow(10,prec),total=0,capacity=0,bins=[],used=dict();
 function scale(x){var y=real(x)*factor;guard(Math.abs(y)<4e14&&Math.abs(y-Math.round(y))<0.000001,"Grid precision");return Math.round(y);}
 function date(x){guard(typeof x==="string"&&/^\d{4}-\d\d-\d\d$/.test(x)&&x>="1900-03-01","ISO date");var t=Date.parse(x+"T00:00:00Z");guard(isFinite(t)&&new Date(t).toISOString().slice(0,10)===x,"Calendar date");return t/86400000+25569;}
 if(["integer","decimal","ranges","date","time"].indexOf(mode)>=0){
  if(mode==="integer")guard(prec===0,"Integer precision");
  if(mode==="date"||mode==="time")factor=1;
  var rr=mode==="ranges"?o.ranges:[[o.min,o.max]],step=scale(o.step==null?(mode==="decimal"?1/factor:1):o.step);
  guard(step>0&&Array.isArray(rr)&&rr.length&&rr.length<=100,"Ranges/step");
  var weighted=rr[0].length===3;
  rr.forEach(function(r){
   guard(r.length===(weighted?3:2),"Range weights");
   var lo=mode==="date"?date(r[0]):scale(r[0]),hi=mode==="date"?date(r[1]):scale(r[1]);
   guard(lo<=hi&&(mode!=="time"||(lo>=0&&hi<86400)),"Bounds");
   bins.forEach(function(g){guard(g.hi<lo||g.lo>hi,"Overlapping ranges");});
   var size=Math.floor((hi-lo)/step)+1,w=weighted?real(r[2]):size;
   guard(w>=0&&size<=2147483646,"Weight or cardinality");
   if(w>0){total+=w;capacity+=size;bins.push({lo:lo,hi:hi,left:size,w:w,map:dict()});}
  });
  guard(capacity<=2147483646&&total>0&&(!o.unique||N<=capacity),"Insufficient unique values");
  for(i=0;i<N;i++){
   var pick=next()*total,g;
   for(j=0;j<bins.length;j++){g=bins[j];pick-=g.w;if(pick<0)break;}
   k=Math.floor(next()*g.left);v=k in g.map?g.map[k]:k;
   a.push((g.lo+v*step)/(mode==="time"?86400:factor));
   if(o.unique){g.left--;g.map[k]=g.left in g.map?g.map[g.left]:g.left;
    if(!weighted){g.w--;total--;}
    if(!g.left){if(weighted)total-=g.w;bins.splice(j,1);}
   }
  }
 }else if(mode==="normal"||mode==="truncated"){
  var mu=real(o.mean),sd=real(o.sd),tries=0;
  guard(!o.unique&&sd>0&&(mode==="normal"||real(o.min)<real(o.max)),"Normal parameters");
  while(a.length<N){
   guard(++tries<=Math.max(1000,N*100),"Truncation attempt limit");
   v=mu+sd*Math.sqrt(-2*Math.log(1-next()))*Math.cos(2*Math.PI*next());
   if(mode==="normal"||(v>=o.min&&v<=o.max))a.push(v);
  }
 }else if(mode==="text"){
  var chars={upper:"ABCDEFGHIJKLMNOPQRSTUVWXYZ",digits:"0123456789",alnum:"ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"}[o.charset],length=integer(o.length,1,64);
  guard(typeof chars==="string"&&!o.unique&&N*length<=1000000,"Text options");
  for(i=0;i<N;i++){v="";for(j=0;j<length;j++)v+=chars.charAt(Math.floor(next()*chars.length));a.push(v);}
 }else{
  guard(mode==="discrete"&&Array.isArray(o.values)&&o.values.length<=256,"Unknown mode");
  o.values.forEach(function(pair){
   var x=pair[0],w=real(pair[1]),key=typeof x+":"+x;
   guard(w>=0&&(typeof x==="number"?isFinite(x):typeof x==="string"&&x.length<=100)&&!(key in used),"Discrete values");used[key]=true;
   if(w){total+=w;bins.push([x,w]);}
  });
  guard(total>0&&(!o.unique||N<=bins.length),"Discrete weights");
  for(i=0;i<N;i++){v=next()*total;for(j=0;j<bins.length-1;j++)if((v-=bins[j][1])<0)break;
   a.push(bins[j][0]);if(o.unique){total-=bins[j][1];bins.splice(j,1);}}
 }
 if(o.sort){guard((o.sort==="asc"||o.sort==="desc")&&a.every(function(x){return typeof x===typeof a[0];}),"Sorting");a.sort(function(x,y){return (x<y?-1:x>y?1:0)*(o.sort==="desc"?-1:1);});}
 var avg=0,s=0,low=Infinity,high=-Infinity,info="Synthetic PM1 seed "+seed+" n="+N;
 if(a.every(function(x){return typeof x==="number";})){
  a.forEach(function(x,t){var d=x-avg;avg+=d/(t+1);s+=d*(x-avg);low=Math.min(low,x);high=Math.max(high,x);});
  info+=" min="+low+" max="+high+" mean="+avg+" SD="+(N>1?Math.sqrt(s/(N-1)):"n/a");
 }
 for(i=0;i<N;i+=m)rows.push(a.slice(i,i+m));
 return {rows:rows,info:info,format:mode==="date"?"yyyy-mm-dd":mode==="time"?"hh:mm:ss":"General"};
}
function etPlan(q){
 var o=q.settings,id=q.task,rows=q.data,r=rows.length,c=rows[0].length,i,j,k,x,y,z,out=[],mode=o.mode,info="";
 guard(r>0&&c>0&&r*c<=100000,"Input size");
 function int(v,min,max){guard(typeof v==="number"&&v%1===0&&v>=min&&v<=max,"Integer outside limits");return v;}
 function num(v){guard(typeof v==="number"&&isFinite(v),"Numeric input");return v;}
 function blank(n){var t=[];while(n--)t.push(null);return t;}
 function empty(v){return v==null||v==="";}
 if(id==="J29")return etRandom(o,rows);
 if(id==="J05"){
  var parts=q.parts;guard(parts.length>=2&&["vertical","horizontal"].indexOf(mode)>=0,"Multiple ranges required");
  parts.forEach(function(p){
   if(mode==="vertical"){guard(p[0].length===c,"Column count");out=out.concat(p);}
   else{guard(p.length===r,"Row count");p.forEach(function(line,t){out[t]=(out[t]||[]).concat(line);});}
  });
 }else if(id==="J06"){
  guard(["values","formats","transpose","skip blanks"].indexOf(mode)>=0,"Paste mode");
  if(mode==="transpose"){for(i=0;i<c;i++)out.push(rows.map(function(t){return t[i];}));}
  else if(mode==="skip blanks"){var target=q.parts[1];guard(target&&target.length===r&&target[0].length===c,"Destination size");out=rows.map(function(t,h){return t.map(function(v,l){return empty(v)?target[h][l]:v;});});}
  else out=rows;
 }else if(id==="J07"){
  k=int(o.interval,1,100000);guard(mode==="rows"||mode==="columns","Axis");
  var copies=int(o.count===undefined?1:o.count,1,1000),extra=Math.floor((mode==="rows"?r-1:c)/k)*copies;
  guard((mode==="rows"?(r+extra)*c:r*(c+extra))<=100000&&(mode==="rows"||c+extra<=16384),"Insertion size");
  rows.forEach(function(line,t){if(mode==="rows"){out.push(line);if(t&&t%k===0)for(var h=0;h<copies;h++)out.push(blank(c));}
   else{var a=[];line.forEach(function(v,u){a.push(v);if((u+1)%k===0)for(var h=0;h<copies;h++)a.push("");});out.push(a);}});
 }else if(id==="J08"){
  guard(["filter","remove","select"].indexOf(mode)>=0&&o.conditions.length>0,"Conditions");
  out=[rows[0]];var hits=[];
  for(i=1;i<r;i++){
   var matched=o.conditions.every(function(cond){
    var p=rows[0].indexOf(cond[0]);guard(p>=0&&rows[0].lastIndexOf(cond[0])===p,"Header");
    var v=rows[i][p],w=cond[2];switch(cond[1]){case "=":return v===w;case "<>":return v!==w;case ">":return num(v)>num(w);case "<":return num(v)<num(w);default:throw Error("Operator");}});
   if(matched)hits.push(i+1);if(matched!==(mode==="remove"))out.push(rows[i]);
  }
  guard(hits.length,"No match");return {rows:out,hits:hits,info:hits.length+" matches"};
 }else if(id==="J11"){
  var pad=int(o.width,1,24),start=num(o.start),step=num(o.step),index=0;
  guard(typeof o.prefix==="string"&&o.prefix.length<=50&&step!==0,"Numbering");
  for(i=0;i<r;i++){if(i&&o.group&&rows[i][0]!==rows[i-1][0])index=0;
   var n=start+index++*step;int(n,0,99999999999999);x=String(n);while(x.length<pad)x="0"+x;out.push([o.prefix+x].concat(rows[i]));}
 }else if(id==="J12"){
  guard(c>=2&&c<=32,"Select columns");out=[[]];
  for(i=0;i<c;i++){
   var list=rows.map(function(t){return t[i];}).filter(function(v){return !empty(v);});
   guard(list.length&&list.length*out.length*c<=100000,"Join capacity");
   var nextRows=[];out.forEach(function(t){list.forEach(function(v){nextRows.push(t.concat([v]));});});out=nextRows;
  }
 }else if(id==="J13"){
  guard(["linear","repeat","series"].indexOf(mode)>=0,"Fill mode");out=rows;
  for(i=0;i<r;i++)if(empty(rows[i][c-1])){
   j=i-1;while(j>=0&&empty(rows[j][c-1]))j--;
   guard(j>=0&&(c===1||rows[i][0]===rows[j][0]),"Missing start");
   if(mode==="linear"){k=i+1;while(k<r&&empty(rows[k][c-1])&&(c===1||rows[k][0]===rows[i][0]))k++;
    guard(k<r&&(c===1||rows[k][0]===rows[i][0]),"Missing end");
    x=num(rows[j][c-1]);rows[i][c-1]=x+(num(rows[k][c-1])-x)/(k-j);}
   else if(mode==="series")rows[i][c-1]=num(rows[j][c-1])+num(o.step);
   else{var back=i-int(o.period,1,r);guard(back>=0&&(c===1||rows[back][0]===rows[i][0]),"Invalid period");rows[i][c-1]=rows[back][c-1];}
  }
 }else if(id==="J22"){
  var units={mm:[1,1],cm:[1,10],m:[1,1000],in:[1,25.4],ft:[1,304.8],g:[2,1],kg:[2,1000],lb:[2,453.59237],s:[3,1],min:[3,60],h:[3,3600]};
  x=units[o.from];y=units[o.to];guard(Array.isArray(x)&&Array.isArray(y)&&x[0]===y[0],"Incompatible units");
  out=rows.map(function(line){return line.map(function(v){return +((num(v)*x[1]/y[1]).toFixed(int(o.precision,0,10)));});});
 }else if(id==="J27"){
  function date(v){return int(v,61,2958465);}
  var holidays=o.holidays.map(date),week=o.weekend===undefined?"0000011":o.weekend;
  guard(typeof week==="string"&&/^[01]{7}$/.test(week)&&week!=="1111111","Weekend mask Mon-Sun");
  function work(d){return week.charAt((d+5)%7)==="0"&&holidays.indexOf(d)<0;}
  guard(mode==="count"||mode==="offset","Calendar mode");
  var budget=2000000;
  rows.forEach(function(line){
   var d=date(line[0]),n=0,finish=line[1],dir;
   if(mode==="count"){guard(date(finish)>=d,"Date order");for(;d<=finish;d++){guard(--budget>0,"Calendar budget");if(work(d))n++;}out.push([n]);}
   else{n=int(finish,-100000,100000);dir=n<0?-1:1;while(n){guard(--budget>0,"Calendar budget");d=date(d+dir);if(work(d))n-=dir;}out.push([d]);}
  });return {rows:out,format:mode==="offset"?"yyyy-mm-dd":"General",info:mode};
 }else out=rows;
 guard(out.length&&out.length*out[0].length<=100000&&out[0].length<=16384,"Output capacity");
 return {rows:out,info:id+" "+(mode||"")};
}
