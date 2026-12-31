// The trusted dispatcher supplies a feature ID and literal input values only.
function feature(q){
 reports=[];notes=[];cfg={decimal:".",thousands:"no"};
 var a=table(q.id==="B15"?q.files[0]:q.a),id=q.id,p=q.params?q.params.split("|"):[];
 if(id==="B15"){
  q.files.forEach(function(file){
   var tab=table(file);
   guard(tab.r.length&&/\.csv$/i.test(file.name),"A CSV table is required");
   var panel=outputRows(file.name,tab.h,tab.r);panel.file=file.name.slice(0,-4);
  });
 } else if(id==="D12"||id==="E17")positiveFit(id,a,p);
 else if(id==="F04"||id==="F12")gageAlternative(id,a);
 else if(id==="G15")samplePower(p);
 else if(id==="G12"){
  if(p[0]==="paired")signedRanks(numericColumn(a.r,0),numericColumn(a.r,1));
  else if(p[0]==="kruskal")rankGroups(a);
  else {guard(!p.length||p[0]==="independent","Choose independent, paired or kruskal");mannWhitney(numericColumn(a.r,0),numericColumn(a.r,1));}
 }
 else {
 guard(a.r.length>0,"Select headers and data rows.");
 if(/^[AB]/.test(id))prepareData(id,a,p,q.b,q.formulaCells);
 else if(id[0]==="D")explore(id,a,p);
 else if(id[0]==="G")inference(id,a,p);
 else study(id,a,p,q.b);
 }
 guard(reports.length>0,"No results");
 return {pages:[],sheets:reports.map(function(s){
  guard(s.rows.every(function(r){return r.length===s.rows[0].length&&r.every(function(v){return typeof v!=="number"||isFinite(v);});}),"Invalid result dimensions or numeric overflow");
  return {name:s.name,width:s.rows[0].length,count:s.rows.length,charts:s.charts,file:s.file||"",fish:false};
 })};
}
function outputRows(title,headers,rows,plot){
 var result=sheet(title,headers);
 result.rows=result.rows.concat(rows);
 if(plot)chart(result,plot[0],2,rows.length+2,1,plot.slice(1),title);
 return result;
}
function numericColumn(rows,k){
 return rows.map(function(r){guard(typeof r[k]==="number"&&isFinite(r[k]),"Expected a numeric cell at row "+r.id);return r[k];});
}
function shuffled(rows,seed){
 var copy=rows.slice();
 guard(seed<2147483647,"Seed out of range");
 for(var i=copy.length-1;i>0;i--){
  seed=seed*16807%2147483647;
  var j=Math.floor((i+1)*seed/2147483647),t=copy[i];copy[i]=copy[j];copy[j]=t;
 }
 return copy;
}
function prepareData(id,a,p,b,formulaCells){
 var h=a.h.slice(),r=a.r.slice(),seen=dict(),args=p[0],i;
 function isFormula(i,j){return formulaCells&&formulaCells[i+":"+j]===true;}
 function transform(fn){r=r.map(function(row,i){return row.map(function(v,j){return typeof v==="string"&&!isFormula(i,j)?fn(v):v;});});}
 switch(id){
 case "A02":case "A03":
  guard(b,"Pick the lookup table");
  if(id==="A02")guard(b.rows&&b.rows.length>1,"Select at least one lookup value.");
  table(b).r.forEach(function(row){seen[key(row,[0])]=true;});
  r=r.filter(function(row){return !!seen[key(row,[0])]!==(args==="different");});
  break;
 case "A04":
  h.push("Review");
  r=r.map(function(row){var k=key(row,[0]),flag=seen[k]?"Duplicate":"First";seen[k]=true;return row.concat(flag);});
  break;
 case "A05":transform(function(v){return trim(v.replace(/[\x00-\x1f\x7f\u00a0]+/g," ").replace(/ +/g," "));});break;
 case "A06":
  guard(args&&h.length===1,"Select one column and enter a delimiter");
  r=r.map(function(row){return String(row[0]).split(args);});
  var width=r.reduce(function(n,row){return Math.max(n,row.length);},0);
  while(h.length<width)h.push("Field "+(h.length+1));
  r.forEach(function(row){while(row.length<width)row.push("");});break;
 case "A07":
  guard(args==="."||args===",","Specify . or ,");
  cfg.decimal=args;cfg.thousands=p[1]==="yes"?"yes":"no";
  guard(p.length<=3&&(!p[1]||/^(yes|no)$/.test(p[1])),"Use decimal|yes/no|column");
  var chosen=p[2]?p[2].split(";").map(function(label){return a.c(trim(label));}):[];
  if(!chosen.length){
   h.forEach(function(label,j){if(/^(value|measurement|amount|reading)$/i.test(trim(label)))chosen.push(j);});
   if(!chosen.length&&h.length===1&&!/^(id|code|serial|lot|.* id)$/i.test(trim(h[0])))chosen=[0];
   guard(chosen.length===1,"Specify numeric columns after decimal|yes/no|");
  }
  r=r.map(function(row){return row.map(function(v,j){return chosen.indexOf(j)<0||empty(v)?v:required(v);});});break;
 case "A08":
  guard(/^(ISO|DMY|MDY)$/.test(args),"Use ISO, DMY or MDY");
  transform(function(v){
   var m=/^(\d{2})\/(\d{2})\/(\d{4})$/.exec(v);
   if(args!=="ISO"){
    guard(m,"Use a four-digit year");
    v=m[3]+"-"+m[args==="DMY"?2:1]+"-"+m[args==="DMY"?1:2];
   }
   guard(/^\d{4}-\d\d-\d\d$/.test(v)&&stamp(v,false)!==null,"Invalid calendar date");
   return v;
  });break;
 case "A09":
  guard(h.length>1,"First column is the group");
  r=r.map(function(row,i){var k=key(row,[0]);return row.map(function(v,j){
   if(!j)return v;
   var field=k+":"+j;
   if(!empty(v))seen[field]=v;
   if(isFormula(i,j)||v!=null)return v;
   return field in seen?seen[field]:v;
  });});break;
 case "A12":guard(args&&p.length===2,"Use find|replacement");transform(function(v){return v.split(args).join(p[1]);});break;
 case "A13":
  guard(r.length<=500&&r.every(function(row){return String(row[0]).length<=64;}),"Select up to 500 short keys");
  var pairs=[];
  for(i=0;i<r.length;i++)for(var j=i+1;j<r.length;j++){
   var x=norm(r[i][0]),y=norm(r[j][0]),d=[],u,v;
   guard(x&&y,"Blank key");
   for(v=0;v<=y.length;v++)d.push(v);
   for(u=1;u<=x.length;u++){
    var prev=d[0];d[0]=u;
    for(v=1;v<=y.length;v++){
     var old=d[v];d[v]=Math.min(old+1,d[v-1]+1,prev+(x[u-1]===y[v-1]?0:1));prev=old;
    }
   }
   pairs.push([r[i].id,r[j].id,1-d[y.length]/Math.max(x.length,y.length)]);
  }
  return outputRows(id,["Row A","Row B","Similarity"],pairs.sort(function(a,b){return b[2]-a[2]||a[0]-b[0]||a[1]-b[1];}));
 case "A14":case "F02":
  var n=id==="F02"?r.length:integer(args,1);
  guard(n<=r.length,"Sample exceeds population");
  h.push("Source row");r=shuffled(r,integer(p[1]||args,1)).slice(0,n).map(function(row){return row.concat(row.id);});break;
 case "A15":
  r.sort(function(a,b){return (a[0]<b[0]?-1:a[0]>b[0]?1:0)*(args==="desc"?-1:1)||a.id-b.id;});break;
 case "B05":
  var other=table(b),lookup=dict(),abs=required(args),rel=required(p[1]);
  var u1=a.c("Unit",true),u2=other.c("Unit",true),units=dict();
  guard((u1<0)===(u2<0),"Unit mismatch");
  if(u1>=0){
   other.r.forEach(function(row){units[key(row,[0])]=unit(row[u2]);});
   r.forEach(function(row){var k=key(row,[0]);if(k in units)guard(units[k]&&unit(row[u1])===units[k],"Unit mismatch");});
  }
  guard(abs>=0&&rel>=0,"Nonnegative tolerances required");
  other.r.forEach(function(row){var k=key(row,[0]);guard(!(k in lookup),"Duplicate lookup key");lookup[k]=required(row[1]);});
  h=["Key","Left","Right","Within tolerance"];
  r=r.map(function(row){
   var k=key(row,[0]),x=required(row[1]),y=lookup[k];guard(!(k in seen),"Duplicate key");seen[k]=true;
   return [row[0],x,y,y===undefined?"Missing":Math.abs(x-y)<=Math.max(abs,rel*Math.max(Math.abs(x),Math.abs(y)))];
  });
  other.r.forEach(function(row){if(!(key(row,[0]) in seen))r.push([row[0],null,row[1],"Missing"]);});break;
 case "B16":guard(p.length===h.length,"Enter new names separated by |");table({rows:[p]});h=p;break;
 default:throw Error("Unsupported preparation");
 }
 outputRows(id,h,r);
}
