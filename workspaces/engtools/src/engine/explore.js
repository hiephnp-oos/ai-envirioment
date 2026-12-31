function ordered(x){return x.slice().sort(function(a,b){return a-b;});}
function percentile(sorted,p){
 var t=p*(sorted.length-1),i=Math.floor(t);
 return sorted[i]+(t-i)*(sorted[Math.ceil(t)]-sorted[i]);
}
function fitLine(x,y){
 var sx=stats(x),sy=stats(y),xx=0,xy=0,yy=0;
 guard(x.length===y.length&&x.length>=2,"Need two complete pairs");
 x.forEach(function(v,i){var dx=v-sx.m,dy=y[i]-sy.m;xx+=dx*dx;xy+=dx*dy;yy+=dy*dy;});
 return {xx:xx,xy:xy,yy:yy,r:xx&&yy?xy/Math.sqrt(xx*yy):null,b:xx?xy/xx:null,a:xx?sy.m-xy/xx*sx.m:null};
}
function criticalT(df,alpha){
 var lo=0,hi=1e5;
 for(var i=0;i<70;i++){var m=(lo+hi)/2;if(fTail(m*m,1,df)>alpha)lo=m;else hi=m;}
 return (lo+hi)/2;
}
function meanInterval(s){
 if(s.n<2)return [null,null];
 var w=criticalT(s.n-1,.05)*s.s/Math.sqrt(s.n);
 return [s.m-w,s.m+w];
}
function explore(id,a,p){
 var rows=a.r,h=a.h,out=[],i,n=rows.length;
 if(id==="D02"){
  h.forEach(function(name,i){
   var distinct=dict(),blank=0,err=0,num=0;
   rows.forEach(function(r){var v=r[i];if(empty(v))blank++;else if(v.error)err++;else{distinct[JSON.stringify(v)]=1;if(typeof v==="number")num++;}});
   out.push([name,n,num,blank,err,n-num-blank-err,Object.keys(distinct).length]);
  });
  return outputRows(id,["Field","Rows","Numbers","Blank","Errors","Other","Distinct valid"],out);
 }
 if(id==="D07"){
  guard(h.length>=2,"Choose two columns");
  var omitted=[];
  rows.forEach(function(row){
   if(empty(row[0])||empty(row[1]))omitted.push(row.id);
   else {guard(typeof row[0]==="number"&&typeof row[1]==="number","Non-numeric pair at row "+row.id);out.push(row.slice(0,2));}
  });
  guard(out.length>=2,"Need two complete pairs");
  outputRows("Scatter",h.slice(0,2),out,["dots",2]);
  if(omitted.length)outputRows("Incomplete pairs",["Excluded count","Source row"],omitted.map(function(v){return [omitted.length,v];}));
  return;
 }
 if(id==="D08"){
  h.forEach(function(name,i){h.slice(i+1).forEach(function(other,k){
   var j=i+k+1,pairs=rows.filter(function(r){return typeof r[i]==="number"&&typeof r[j]==="number";});
   out.push([name,other,pairs.length,pairs.length>1?fitLine(numericColumn(pairs,i),numericColumn(pairs,j)).r:null]);
  });});
  guard(out.length,"Select two columns");
  return outputRows("Pearson",["X","Y","Complete pairs","r"],out);
 }
 if(id==="D13"&&p[0]==="proportion"){
  h.forEach(function(name,j){
   var k=0,z=1.959963984540054,z2=z*z;
   rows.forEach(function(r){var v=required(r[j]);guard(v===0||v===1,"Binary observations required");k+=v;});
   var f=k/n,d=n+z2,mid=(k+z2/2)/d,half=z*Math.sqrt(n*f*(1-f)+z2/4)/d;
   out.push([name,n,k,f,k===0?0:mid-half,k===n?1:mid+half,"Wilson 95%"]);
  });
  return outputRows(id,["Measure","n","Successes","Proportion","Lower","Upper","Method"],out);
 }
 if(id==="D13")guard(!p.length||p[0]==="mean","Choose mean or proportion");
 if(id==="D01"||id==="D03"||id==="D13"){
  h.forEach(function(name,k){
   var x=ordered(numericColumn(rows,k)),s=stats(x);
   out.push([name,n,s.m,percentile(x,.5),s.s,s.min,s.max,s.max-s.min,percentile(x,.25),percentile(x,.75)].concat(meanInterval(s)));
  });
  return outputRows(id,["Measure","n","Mean","Median","Sample SD","Min","Max","Range","Q1","Q3","Mean 95% low","Mean 95% high"],out);
 }
 var x=numericColumn(rows,0),s=stats(x),sorted=ordered(x),median=percentile(sorted,.5);
 switch(id){
 case "D04":
  var k=1,t=1;while(t<n){k++;t*=2;}
  if(s.max===s.min)k=1;
  var step=(s.max-s.min)/k;
  for(i=0;i<k;i++)out.push([s.min+(i+.5)*step,0,s.min+i*step,i===k-1?s.max:s.min+(i+1)*step]);
  x.forEach(function(v){out[step?Math.min(k-1,Math.floor((v-s.min)/step)):0][1]++;});
  return outputRows("Histogram",["Center","Count","Left","Right"],out,["bar",2]);
 case "D05":case "D09":
  partition(rows,function(r){return h.length>1?key(r,[1]):"All";}).forEach(function(group){
   var v=ordered(numericColumn(group,0)),q1=percentile(v,.25),q3=percentile(v,.75),d=1.5*(q3-q1);
   var mid=percentile(v,.5),zeroMAD=id==="D09"&&percentile(ordered(v.map(function(x){return Math.abs(x-mid);})),.5)===0;
   group.forEach(function(r){
    var record=[group.key,r.id,r[0],q1,mid,q3,r[0]<q1-d||r[0]>q3+d];
    if(id==="D09")record.push(zeroMAD?"Zero MAD; IQR flags only":"IQR flags");
    out.push(record);
   });
  });
  return outputRows("IQR",["Group","Row","Measurement","Q1","Median","Q3","Flag"].concat(id==="D09"?["Method"]:[]),out);
 case "D06":
  var counts=dict();
  x.forEach(function(v,i){counts[v]=(counts[v]||0)+1;out.push([v,counts[v],rows[i].id]);});
  return outputRows("Dot plot",["Value","Stack","Row"],out,["dots",2]);
 case "D10":
  guard(n>=3&&s.s,"Need three or more nonconstant readings");
  return outputRows("Normality",["AD","Adjusted p","n"],[normalAD(sorted,s.m,s.s).concat(n)]);
 case "D11":
  return outputRows("Normal probability",["Normal quantile","Value"],sorted.map(function(v,i){return [quantile((i+.5)/n),v];}),["dots",2]);
 case "D14":
  return outputRows("Run chart",["Row","Value","Median","Tie"],x.map(function(v,i){return [rows[i].id,v,median,v===median];}),["line",2,3]);
 case "D15":
  guard(h.length===3,"Use measurement, part, time");
  partition(rows,function(r){return key(r,[2,1]);}).forEach(function(g){
   var st=stats(numericColumn(g,0));out.push([g.key,st.m,st.max-st.min,st.n]);
  });
  var times=dict(),parts=dict(),found=dict();
  rows.forEach(function(r){times[key(r,[2])]=r[2];parts[key(r,[1])]=r[1];found[key(r,[2,1])]=true;});
  guard(Object.keys(times).length*Object.keys(parts).length<=100000,"Too many part and time combinations");
  Object.keys(times).forEach(function(t){Object.keys(parts).forEach(function(p){
   var label=JSON.stringify([times[t],parts[p]]);
   if(!found[label])out.push([label,null,null,0]);
  });});
  return outputRows("Multi-Vari",["Time / part","Mean","Range","n"],out,["line",2]);
 default:throw Error("Unsupported analysis");
 }
}
