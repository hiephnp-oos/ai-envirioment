function study(id,a,p,lookup){
 var r=a.r,n=r.length,out=[],x,y,s,i,fit;
 if(id==="F02")return prepareData(id,a,p);
 if(id==="E11"||id==="E12"){
  x=numericColumn(r,0);
  var mu=required(p[0]),sd=required(p[1]),k=required(p[2]),h=required(p[3]),z=mu,plus=0,minus=0;
  guard(sd>0&&h>0&&k>=0,"Check reference, sigma and limits");
  if(id==="E11"){
   guard(k>0&&k<=1,"Lambda must be in (0,1]");
   x.forEach(function(v,i){
    z=k*v+(1-k)*z;
    var w=h*sd*Math.sqrt(k/(2-k)*(1-Math.pow(1-k,2*(i+1))));
    out.push([i+1,z,mu-w,mu+w,Math.abs(z-mu)>w]);
   });
   return outputRows("EWMA",["Point","EWMA","LCL","UCL","Signal"],out,["line",2,3,4]);
  }
  x.forEach(function(v,i){
   plus=Math.max(0,plus+(v-mu)/sd-k);minus=Math.min(0,minus+(v-mu)/sd+k);
   out.push([i+1,plus,minus,h,-h,plus>h||minus< -h]);
  });
  return outputRows("CUSUM",["Point","C+","C-","Upper","Lower","Signal"],out,["line",2,3,4,5]);
 }
 if(id==="E14"||id==="E20"){
  guard(p.length===a.h.length,"Supply LSL:USL per field, separated by |");
  a.h.forEach(function(name,j){
   var limits=p[j].split(":"),lo=specValue(limits[0]),hi=specValue(limits[1]);
   guard(limits.length===2&&n>=2,"Specify both sides or leave one side empty");
   if(id==="E14"&&lo===null&&hi===null){out.push([name,n,null,null,null,null,null,null,null,"Unavailable","Missing limits"]);return;}
   x=numericColumn(r,j);s=stats(x);
   var mr=stats(x.slice(1).map(function(v,i){return Math.abs(v-x[i]);})).m;
   var within=mr*Math.sqrt(Math.PI)/2,cap=indices(x,within,lo,hi,null,.95);
   function index(side){return lo===null?side.high:hi===null?side.low:side.k;}
   out.push([name,n,s.m,s.s,mr,within,index(cap.c),index(cap.p),Math.round(cap.oos*n),lo===null?"Cpu/Ppu":hi===null?"Cpl/Ppl":"Cpk/Ppk","Estimates only"]);
  });
  if(id==="E20"){
   guard(out.every(function(row){return row[9]===out[0][9]&&typeof row[6]==="number";}),"Incomparable estimates");
   out.sort(function(a,b){return a[6]-b[6];});
  }
  return outputRows(id,["CTQ","n","Mean","SD","MRbar","Within SD","Within index","Overall index","OOS","Method","Status"],out);
 }
 if(id==="F05"||id==="F06"){
  var ref=a.c("Reference",true),op=a.c("Operator"),part=a.c("Part"),trial=a.c("Trial"),rating=a.c("Assessed"),truth=dict();
  guard(ref>=0||id!=="F06","Reference required for errors");
  uniqueIndex(a,[part,op,trial]);
  partition(r,function(row){return key(row,[op]);}).forEach(function(group){
   var good=0,bad=0,fa=0,fr=0,agree=0,correct=0;
   var parts=partition(group,function(row){return key(row,[part]);});
   parts.forEach(function(g){
    guard(g.length>=2,"Need repeat ratings");
    if(g.every(function(row){return row[rating]===g[0][rating];}))agree++;
    if(ref>=0&&g.every(function(row){return row[rating]===row[ref];}))correct++;
    g.forEach(function(row){
     guard(row[rating]===0||row[rating]===1,"Binary ratings required");
     if(ref<0)return;
     var name=key(row,[part]);
     guard(!(name in truth)||truth[name]===row[ref],"Inconsistent part reference");
     truth[name]=row[ref];
     if(row[ref]===1){good++;if(!row[rating])fr++;}
     else{guard(row[ref]===0,"Binary reference required");bad++;if(row[rating])fa++;}
    });
   });
   out.push([group[0][op],parts.length,agree,ref<0?null:correct,ref<0?null:fa,ref<0?null:bad,ref<0?null:fr,ref<0?null:good,bad?fa/bad:null,good?fr/good:null]);
  });
  return outputRows(id,["Operator","Parts","Repeatable parts","Correct parts","False accepts","NG ratings","False rejects","Good ratings","FA rate","FR rate"],out);
 }
 if(id==="F07"){
  guard(a.h.length===2,"Use two rating columns");
  var left=dict(),right=dict(),match=0,pe=0;
  r.forEach(function(row){var u=key(row,[0]),v=key(row,[1]);left[u]=(left[u]||0)+1;right[v]=(right[v]||0)+1;if(u===v)match++;});
  Object.keys(left).forEach(function(k){pe+=left[k]*(right[k]||0)/(n*n);});
  guard(pe<1,"Kappa undefined for constant ratings");
  return outputRows("Cohen",["Agreement","Expected","Kappa"],[[match/n,pe,(match/n-pe)/(1-pe)]]);
 }
 if(id==="F08"||id==="F11"){
  x=numericColumn(r,0);s=stats(x);var bias=s.m-required(p[0]),ci=meanInterval(s);
  if(id==="F08")return outputRows(id,["Bias","SD","n","Lower bias","Upper bias"],[[bias,s.s,n,ci[0]===null?null:ci[0]-Number(p[0]),ci[1]===null?null:ci[1]-Number(p[0])]]);
  var tol=required(p[1]);guard(tol>0&&s.s>0,"Positive tolerance and SD required");
  return outputRows(id,["Bias","Cg","Cgk","Fraction","k"],[[bias,.2*tol/(6*s.s),(.1*tol-Math.abs(bias))/(3*s.s),.2,6]]);
 }
 if(["F09","F13","F14","F15"].indexOf(id)>=0){
  var offset=id==="F09"?0:1;
  if(offset)uniqueIndex(a,[0]);
  x=numericColumn(r,offset);y=numericColumn(r,offset+1);
  var deltas=y.map(function(v,i){return v-x[i];});
  s=stats(deltas);fit=fitLine(x,id==="F09"?deltas:y);
  if(id==="F09"||id==="F15"){
   guard(fit.xx>0,"Constant reference");var slope=fit.b;
   if(id==="F15"){
    var ratio=required(p[0]);guard(ratio>0&&fit.xy!==0,"Positive Y/X error variance ratio and nonzero covariance required");
    var d=fit.yy-ratio*fit.xx;slope=(d+Math.sqrt(d*d+4*ratio*fit.xy*fit.xy))/(2*fit.xy);
   }
   return outputRows(id,["Slope","Intercept"],[[slope,stats(id==="F09"?deltas:y).m-slope*stats(x).m]]);
  }
  outputRows("Agreement",["Bias B-A","SD","Lower LoA","Upper LoA","Status"],[[s.m,s.s,s.m-1.96*s.s,s.m+1.96*s.s,s.s?"Independent pairs assumed":"Constant difference"]]);
  return outputRows("Bland-Altman",["Pair mean","Difference","Bias","Lower","Upper","Part"],x.map(function(v,i){return [(v+y[i])/2,deltas[i],s.m,s.m-1.96*s.s,s.m+1.96*s.s,r[i][0]];}),["dots",2]);
 }
 if(id==="H06")return inference(id,a,p);
 if(id==="H10"){
  guard(n===1,"One approved plan or one lookup request required");
  var plan=r[0],basis="units",sourceID=plan[0];
  if(a.h.length===11){
   guard(lookup,"Select the approved plan table");
   var approved=table(lookup),matches=[],lot=integer(plan[8],1);
   guard(approved.h.length===15,"Check the 15 plan table fields");
   for(i=0;i<8;i++)guard(!empty(plan[i]),"Incomplete sampling keys");
   approved.r.forEach(function(row){
    for(var j=0;j<8;j++)if(row[j]!==plan[j])return;
    var low=integer(row[8],1),high=integer(row[9],1);
    guard(low<=high,"Invalid interval");
    if(low<=lot&&lot<=high)matches.push(row);
   });
   guard(matches.length===1,"Plan not found or overlapping intervals");
   var match=matches[0];
   guard(!empty(match[13])&&match[14]==="single","Missing provenance, unresolved redirect or unsupported plan");
   sourceID=plan[0]+" / "+plan[1]+" / "+match[13];
   basis=plan[7];plan=[sourceID,lot,match[10],match[11],match[12],plan[9],plan[10]];
  }else{
   guard(a.h.length===7||a.h.length===8,"Check manual plan layout");
   if(a.h.length===8)basis=plan[7];
  }
  var N=integer(plan[1],1),size=integer(plan[2],1),ac=integer(plan[3],0),re=integer(plan[4],1),actual=integer(plan[5],0),observed=integer(plan[6],0);
  guard(basis==="units"||basis==="defects","Choose units or defects");
  guard(!empty(plan[0])&&size<=N&&re>ac&&actual<=N&&(basis==="defects"||observed<=actual&&ac<=size),"Check approved plan and inspected units");
  return outputRows("Single sampling",["Plan / revision","Sampling outcome","Observed","n","Ac","Re","Basis","Inspected","Lot","Scope"],[[plan[0],actual!==size?"Incomplete":observed<=ac?"Accept":observed>=re?"Reject":"Instruction required",observed,size,ac,re,basis,actual,N,"No shipment authorization."]]);
 }
 if(id==="H12"){
  var missing=0,ng=0,ok=0,escape=0,reject=0;
  uniqueIndex(a,[0]);
  r.forEach(function(row){
   guard(row[1]===0||row[1]===1,"Use 1 for good");
   if(empty(row[2])){missing++;return;}
   if(row[2]===1){ok++;if(!row[1])reject++;}
   else{guard(row[2]===0,"Invalid verification");ng++;if(row[1])escape++;}
  });
  return outputRows(id,["Escapes","Verified NG","False rejects","Verified good","Unverified"],[[escape,ng,reject,ok,missing]]);
 }
 if(id==="H11"&&p.length&&p[0]==="grid"){
  guard(p.length===7&&a.h.length===2,"grid|xmin|ymin|width|height|columns|rows");
  var xmin=required(p[1]),ymin=required(p[2]),dx=required(p[3]),dy=required(p[4]),nx=integer(p[5],1),ny=integer(p[6],1),bins=dict(),outside=[],assignments=[];
  guard(dx>0&&dy>0&&nx*ny<=10000,"Invalid grid");
  r.forEach(function(row){
   var x=required(row[0]),y=required(row[1]),i=Math.floor((x-xmin)/dx),j=Math.floor((y-ymin)/dy);
   assignments.push([row.id,x,y,i<0||j<0||i>=nx||j>=ny?"Outside":(i+1)+","+(j+1)]);
   if(i<0||j<0||i>=nx||j>=ny)outside.push(["Outside",1,row.id,x,y]);
   else {var k=(i+1)+","+(j+1);bins[k]=(bins[k]||0)+1;}
  });
  Object.keys(bins).forEach(function(k){out.push([k,bins[k],null,null,null]);});
  outputRows(id,["Column,row","Count","Source row","X","Y"],out.concat(outside));
  return outputRows("Assignments",["Source row","X","Y","Column,row"],assignments);
 }
 if(["H02","H03","H05","H07","H08","H11"].indexOf(id)>=0){
  var paired=id==="H07",weighted=id==="H03",rate=["H05","H07","H08"].indexOf(id)>=0;
  if(id==="H02"){guard(p.length,"Choose parent");r=r.filter(function(v){return String(v[0])===p[0];});guard(r.length,"Unknown parent");}
  var bucket="(Missing)";
  if(id==="H02")while(r.some(function(row){return row[1]===bucket;}))bucket+=" *";
  partition(r,function(row){if(id==="H02"&&empty(row[1]))return "missing";return key(row,paired?[0,1]:[id==="H02"?1:0]);}).forEach(function(group){
   var count=0,exposure=0,value=0;
   group.forEach(function(row){
    var c=id==="H11"?1:integer(row[paired||id==="H02"?2:1],0);count+=c;
    if(rate)exposure+=integer(row[paired?3:2],0);
    if(weighted){var w=required(row[2]);guard(w>=0,"Negative weight");value+=c*w;}
   });
   out.push([paired?group.key:id==="H02"&&empty(group[0][1])?bucket:group[0][id==="H02"?1:0],weighted?value:rate?(exposure?count/exposure:null):count,count,rate?exposure:null]);
  });
  out.sort(function(a,b){return id==="H08"?(a[0]<b[0]?-1:a[0]>b[0]?1:0):b[1]-a[1];});
  if(id==="H08"&&out.every(function(row){return typeof row[0]==="number"&&Math.floor(row[0])===row[0];})){
   guard(out[out.length-1][0]-out[0][0]<=10000,"Week range too large");
   var complete=[];
   out.forEach(function(row){while(complete.length&&complete[complete.length-1][0]+1<row[0])complete.push([complete[complete.length-1][0]+1,null,null,null]);complete.push(row);});
   out=complete;
  }
  var heads=["Group",rate?"Rate":weighted?"Impact":"Frequency","Count","Exposure"];
  if(weighted){var total=stats(out.map(function(v){return v[1];})).sum,cum=0;guard(total>0,"Zero impact");heads.push("Cumulative share");out.forEach(function(v){v.push((cum+=v[1])/total);});}
  return outputRows(id,heads,out,[id==="H08"?"line":"bar",2]);
 }
 throw Error("Unsupported study");
}

function gageAlternative(id,a){
 var r=a.r,part=a.c("Part"),op=a.c("Operator"),trial=a.c("Trial"),value=a.c("Measurement");
 uniqueIndex(a,[part,op,trial]);
 var ops=partition(r,function(row){return key(row,[op]);}),cells=partition(r,function(row){return key(row,[op,part]);});
 var o=ops.length,t=cells[0].length,b=cells.length/o,byPart=partition(r,function(row){return key(row,[part]);});
 guard(o>=2&&t>=2&&b>=2&&cells.every(function(g){return g.length===t;})&&ops.every(function(g){return g.length===b*t;}),"Balanced study required");
 guard(partition(r,function(row){return key(row,[trial]);}).length===t,"Check trial IDs");
 function summary(group){return stats(numericColumn(group,value));}
 var grand=summary(r).m,means=stats(ops.map(function(g){return summary(g).m;}));
 if(id==="F04"){
  guard(byPart.length===b&&t<=10&&o<=10,"Crossed parts and 2 to 10 operators and repeats required");
  var rg=stats(cells.map(function(g){var s=summary(g);return s.max-s.min;})).m;
  var ev=rg/rangeD[t][0],av2=Math.pow((means.max-means.min)/rangeD[o][0],2)-ev*ev/(b*t);
  return outputRows("Range method",["EV (SD)","AV (SD)","Raw AV variance","GRR (SD)","d2 repeats","d2 operators","Warning"],[[ev,Math.sqrt(Math.max(0,av2)),av2,Math.sqrt(ev*ev+Math.max(0,av2)),rangeD[t][0],rangeD[o][0],av2<0?"Negative AV variance truncated to zero":""]]);
 }
 guard(byPart.length===cells.length,"Shared part IDs are not nested");
 var residual=0,within=0,between=0;
 ops.forEach(function(g){
  var m=summary(g).m;between+=b*t*Math.pow(m-grand,2);
  partition(g,function(row){return key(row,[part]);}).forEach(function(c){
   var s=summary(c);within+=t*Math.pow(s.m-m,2);residual+=(t-1)*s.s*s.s;
  });
 });
 var mse=residual/(o*b*(t-1)),msp=within/(o*(b-1)),mso=between/(o-1);
 return outputRows("Nested random effects",["Repeat variance","Raw part variance","Raw operator variance","MS part","MS operator"],[[mse,(msp-mse)/t,(mso-msp)/(t*b),msp,mso]]);
}

function positiveFit(id,a,p){
 var x=numericColumn(a.r,0),n=x.length,s=stats(x);
 guard(n>=3&&s.s>0,"Select nonconstant measurements");
 var positive=s.min>0,sd=s.s*Math.sqrt((n-1)/n);
 if(id==="D12"){
  var rows=[["Normal",s.m,sd,normalAD(ordered(x),s.m,s.s)[1],"Mean / MLE SD"]];
  if(!positive)rows.push(["Lognormal",null,null,null,"Nonpositive data"]);
  else{
   var logs=ordered(x.map(Math.log)),st=stats(logs);
   rows.push(["Lognormal",st.m,st.s*Math.sqrt((n-1)/n),normalAD(logs,st.m,st.s)[1],"Log mean / log MLE SD"]);
  }
  return outputRows("Distribution fits",["Model","Location","Scale","AD p","Parameters"],rows);
 }
 guard(positive&&n>=100,"Lognormal model requires positive data and at least 100 observations");
 var limits=p[0].split(":"),l=specValue(limits[0]),u=specValue(limits[1]);
 guard(limits.length===2&&(l!==null||u!==null)&&(l===null||u===null||l<u),"Invalid limits");
 var z=ordered(x.map(Math.log)),m=stats(z),fit=normalAD(z,m.m,m.s),sigma=m.s*Math.sqrt((n-1)/n);
 guard(fit[1]>=.05,"Lognormal fit rejected");
 function q(prob){return Math.exp(m.m+sigma*quantile(prob));}
 var low=q(.00135),mid=q(.5),high=q(.99865),ppm=x.filter(function(v){return (l!==null&&v<l)||(u!==null&&v>u);}).length/n*1e6;
 return outputRows("Lognormal only",["Log mean","Log SD","AD p","QL","Median","QU","Lower ratio","Upper ratio","Observed ppm"],[[m.m,sigma,fit[1],low,mid,high,l===null?null:(mid-l)/(mid-low),u===null?null:(u-mid)/(high-mid),ppm]]);
}
