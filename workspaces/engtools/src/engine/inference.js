// Two-sided tests. Tail probabilities use the existing incomplete beta and gamma routines.
function compareMeans(id,d,se,df){
 guard(df>0&&se>0,"Zero standard error or insufficient degrees of freedom");
 var t=d/se,w=criticalT(df,.05)*se;
 return outputRows(id,["Difference","t","df","p two-sided","95% low","95% high"].concat(id==="Paired B - A"?["Pairs"]:[]),[[d,t,df,fTail(t*t,1,df),d-w,d+w].concat(id==="Paired B - A"?[df+1]:[])]);
}
function logChoose(n,k){return lg(n+1)-lg(k+1)-lg(n-k+1);}
function exactSum(lo,hi,obs,logp){
 guard(hi-lo<=100000,"Exact enumeration limit 100000");
 var cutoff=logp(obs)+1e-10,sum=0;
 for(var k=lo;k<=hi;k++){var lp=logp(k);if(lp<=cutoff)sum+=Math.exp(lp);}
 return Math.min(1,sum);
}
function wilson(k,n){
 var z=quantile(.975),d=1+z*z/n,p=k/n,b=(p+z*z/(2*n))/d,w=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;
 return [Math.max(0,b-w),Math.min(1,b+w)];
}
function inference(id,a,p){
 var r=a.r,x=numericColumn(r,0),s=stats(x),y,b,i,j,n=s.n;
 function second(){y=numericColumn(r,1);b=stats(y);}
 switch(id){
 case "G02":return compareMeans(id,s.m-required(p[0]),s.s/Math.sqrt(n),n-1);
 case "G03":
  second();
  var u=s.s*s.s/n,v=b.s*b.s/b.n;
  return compareMeans("Welch",s.m-b.m,Math.sqrt(u+v),Math.pow(u+v,2)/(u*u/(n-1)+v*v/(b.n-1)));
 case "G04":case "H06":
  second();var diff=stats(y.map(function(t,i){return t-x[i];}));
  return compareMeans("Paired B - A",diff.m,diff.s/Math.sqrt(n),n-1);
 case "G05":case "G06":case "G07":case "G08":
  second();
  guard(n===(id==="G05"?1:2)&&a.h.length===2,"Check count table dimensions");
  x.concat(y).forEach(function(k){integer(k,0);});
  var k=x[0],m=y[0],l=x[1],t=y[1],prob;
  if(id==="G05"||id==="G06"){
   guard(k<=m&&m>0,"Check successes and trials");
   var ci=wilson(k,m);
   if(id==="G05"){
    var nullP=required(p[0]);guard(nullP>0&&nullP<1,"Null proportion must be between 0 and 1");
    prob=exactSum(0,m,k,function(z){return logChoose(m,z)+z*Math.log(nullP)+(m-z)*Math.log(1-nullP);});
    return outputRows(id,["Proportion","Exact p","Wilson low","Wilson high"],[[k/m,prob,ci[0],ci[1]]]);
   }
   guard(l<=t&&t>0,"Check second group");
   var pooled=(k+l)/(m+t),d=k/m-l/t,ci2=wilson(l,t),se=Math.sqrt(pooled*(1-pooled)*(1/m+1/t));
   guard(se>0,"Constant response");
   return outputRows(id,["Difference","z","p","Newcombe low","Newcombe high","Expected < 5","Review"],[[d,d/se,2*phi(-Math.abs(d/se)),d-Math.sqrt(Math.pow(k/m-ci[0],2)+Math.pow(ci2[1]-l/t,2)),d+Math.sqrt(Math.pow(ci[1]-k/m,2)+Math.pow(l/t-ci2[0],2)),Math.min(m,t)*Math.min(pooled,1-pooled)<5,Math.min(m,t)*Math.min(pooled,1-pooled)<5?"Use Fisher exact test":""]]);
  }
  var total=k+m+l+t,den=(k+m)*(l+t)*(k+l)*(m+t);
  guard(den>0,"Zero marginal total");
  var chi=total*Math.pow(k*t-m*l,2)/den;
  prob=id==="G07"?gammaP(.5,chi/2,true):exactSum(Math.max(0,k-t),Math.min(k+l,k+m),k,function(z){return logChoose(k+l,z)+logChoose(m+t,k+m-z)-logChoose(total,k+m);});
  return outputRows(id,["Pearson chi-square",id==="G08"?"Fisher p":"Chi-square p","Min expected"],[[chi,prob,Math.min(k+m,l+t)*Math.min(k+l,m+t)/total]]);
 case "G09":
  second();guard(s.s>0&&b.s>0,"Zero sample variance");
  var f=s.s*s.s/(b.s*b.s),tail=fTail(f,n-1,b.n-1);
  return outputRows("Normal F test",["F","df1","df2","p"],[[f,n-1,b.n-1,2*Math.min(tail,1-tail)]]);
 case "G10":case "G11":
  var totalSS=s.s*s.s*(n-1),out=[];
  function factor(cols){
   var cells=partition(r,function(row){return key(row,cols);}),ss=0;
   cells.forEach(function(g){ss+=g.length*Math.pow(stats(numericColumn(g,0)).m-s.m,2);});
   return {ss:ss,df:cells.length-1,groups:cells};
  }
  var A=factor([1]),B,AB=A;
  if(id==="G11"){
   B=factor([2]);AB=factor([1,2]);
   guard(AB.groups.length===(A.df+1)*(B.df+1)&&AB.groups.every(function(g){return g.length===AB.groups[0].length;}),"Balanced crossed replication required");
  }
  var df=n-1-AB.df,err=totalSS-AB.ss;
  guard(df>0&&err>0,"Residual variance unavailable");
  function add(name,ss,dof){
   guard(dof>0,"Need multiple levels");
   var f=Math.max(0,ss/dof/(err/df));out.push([name,ss,dof,f,fTail(f,dof,df)]);
  }
  add("A",A.ss,A.df);
  if(B){add("B",B.ss,B.df);add("Interaction",AB.ss-A.ss-B.ss,A.df*B.df);}
  out.push(["Residual",err,df,null,null],["Total",totalSS,n-1,null,null]);
  outputRows(id,["Source","SS","df","F","p"],out);
  if(id==="G10")outputRows("Group sizes",["Level","n"],A.groups.map(function(g){return [g[0][1],g.length];}));
  return;
 case "G13":
  second();var fit=fitLine(x,y);guard(fit.xx>0,"Constant predictor");
  var exact=x.every(function(v,i){return Math.abs(y[i]-fit.a-fit.b*v)<=1e-12*Math.max(1,Math.abs(y[i]));});
  outputRows(id,["Slope","Intercept","r","n","R squared","Warning"],[[fit.b,fit.a,fit.r,n,fit.r===null?null:fit.r*fit.r,exact?"Degenerate residuals":""]]);
  return outputRows("Residuals",["X","Residual"],x.map(function(v,i){return [v,y[i]-fit.a-fit.b*v];}),["dots",2]);
 case "G14":
  var cols=a.h.length,qr=[],coef=[],upper=[];
  guard(n>cols&&cols>=3&&cols<=32,"Need predictors, final response and residual df");
  function dot(a,b){return a.reduce(function(sum,v,i){return sum+v*b[i];},0);}
  y=numericColumn(r,cols-1);
  for(j=0;j<cols;j++){
   var vec=j?numericColumn(r,j-1):x.map(function(){return 1;}),scale=Math.sqrt(dot(vec,vec));
   upper[j]=[];
   for(i=0;i<j;i++){
    upper[i][j]=dot(qr[i],vec);
    vec=vec.map(function(v,k){return v-upper[i][j]*qr[i][k];});
   }
   var length=Math.sqrt(dot(vec,vec));guard(length>1e-12*scale,"Rank deficient");
   upper[j][j]=length;qr[j]=vec.map(function(v){return v/length;});
   coef[j]=dot(qr[j],y);
  }
  for(i=cols-1;i>=0;i--){for(j=i+1;j<cols;j++)coef[i]-=upper[i][j]*coef[j];coef[i]/=upper[i][i];}
  return outputRows("QR",["Term","Estimate","Rank"],coef.map(function(c,i){return [i?a.h[i-1]:"Intercept",c,cols];}));
 case "G16":
  var factors=integer(p[0],2),rep=integer(p[1],1),designRows=[],headers=["Standard order"];
  guard(factors<=5&&rep<=500,"Use 2-5 factors and up to 500 replicates");
  for(j=0;j<factors;j++)headers.push(String.fromCharCode(65+j));
  for(i=0;i<(1<<factors)*rep;i++){
   var row=[i+1];for(j=0;j<factors;j++)row.push((i>>j)&1?1:-1);
   designRows.push(row);
  }
  return outputRows("DOE",headers,shuffled(designRows,integer(p[2],1)));
 default:throw Error("Unsupported test");
 }
}

function mannWhitney(x,y){
 var all=x.concat(y).map(function(v,i){return {v:v,first:i<x.length};}).sort(function(a,b){return a.v-b.v;});
 var total=all.length,rank=0,ties=0,m=x.length,n=y.length;
 for(var i=0;i<total;){
  var j=i+1;
  while(j<total&&all[j].v===all[i].v)j++;
  ties+=Math.pow(j-i,3)-(j-i);
  for(var k=i;k<j;k++)if(all[k].first)rank+=(i+1+j)/2;
  i=j;
 }
 var u=rank-m*(m+1)/2,sd=Math.sqrt(m*n/12*(total+1-ties/(total*(total-1))));
 guard(sd>0,"All observations tied");
 var z=Math.max(0,Math.abs(u-m*n/2)-.5)/sd;
 return outputRows("Mann-Whitney",["U first","Two-sided p","Method"],[[u,2*phi(-z),"Normal approximation, tied midranks, continuity 0.5"]]);
}
function samplePower(p){
 var effect=Math.abs(required(p[0])),sd=required(p[1]),alpha=required(p[2]),target=required(p[3]),groups=integer(p[4],1);
 guard(groups<=2&&sd>0&&effect>0&&alpha>=.0001&&alpha<.5&&target>alpha&&target<=.9999,"Check effect, SD, alpha, power and groups");
 // Squared noncentral t is noncentral F. Poisson mixture of central F tails.
 function power(n){
  var df=groups*(n-1),t=criticalT(df,alpha),lambda=n*Math.pow(effect/sd,2)/(2*groups);
  if(lambda>500)return 1;
  var sum=0,w=Math.exp(-lambda);
  for(var j=0;j<=lambda+14*Math.sqrt(lambda)+40;j++){
   sum+=w*fTail(t*t/(1+2*j),1+2*j,df);
   w*=lambda/(j+1);
  }
  return sum;
 }
 var lo=1,hi=2;
 while(power(hi)<target){lo=hi;hi*=2;guard(hi<=1048576,"Sample size out of range");}
 while(hi-lo>1){var mid=Math.floor((lo+hi)/2);if(power(mid)<target)lo=mid;else hi=mid;}
 guard(hi*Math.pow(effect/sd,2)/(2*groups)<=500,"Extreme effect outside validated range");
 return outputRows("Two-sided t",["Per group","Power","Power at n-1","Groups"],[[hi,power(hi),hi===2?null:power(hi-1),groups]]);
}

function midRanks(list){
 list.sort(function(a,b){return a.x-b.x;});
 var t=0;
 for(var i=0;i<list.length;){
  var j=i+1;
  while(j<list.length&&list[i].x===list[j].x)j++;
  t+=Math.pow(j-i,3)-(j-i);
  for(var k=i;k<j;k++)list[k].rank=(i+j+1)/2;
  i=j;
 }
 return t;
}
function signedRanks(x,y){
 guard(x.length===y.length,"Paired observations required");
 var list=[],positive=0,squares=0;
 x.forEach(function(v,i){var d=v-y[i];if(d)list.push({x:Math.abs(d),positive:d>0});});
 var n=list.length;guard(n>0,"All paired differences zero");
 var ties=midRanks(list);
 list.forEach(function(r){if(r.positive)positive+=r.rank;squares+=r.rank*r.rank;});
 var mu=n*(n+1)/4,z=Math.max(0,Math.abs(positive-mu)-.5)*2/Math.sqrt(squares);
 return outputRows("Wilcoxon",["W","Two-sided p","Zeros removed","Ties","Method"],[[Math.min(positive,2*mu-positive),2*phi(-z),x.length-n,ties>0,"Asymptotic midranks, continuity 0.5"]]);
}
function rankGroups(a){
 var list=[],sums=[],m=a.r.length;
 guard(a.h.length>=2&&m>0,"Select groups");
 a.h.forEach(function(h,i){sums[i]=0;numericColumn(a.r,i).forEach(function(v){list.push({x:v,g:i});});});
 var n=list.length,t=midRanks(list),correction=1-t/(n*n*n-n);
 guard(correction>0,"All observations tied");
 list.forEach(function(r){sums[r.g]+=r.rank;});
 var h=Math.max(0,(12*sums.reduce(function(v,s){return v+s*s/m;},0)/(n*(n+1))-3*(n+1))/correction);
 return outputRows("Kruskal-Wallis",["H","df","p","Ties","Method"],[[h,sums.length-1,gammaP((sums.length-1)/2,h/2,true),t>0,"Asymptotic chi-square, tied midranks, zeros retained"]]);
}
