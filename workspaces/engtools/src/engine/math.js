// Stirling expansion after recurrence to x >= 12.
function lg(x){
 var t=0;while(x<12){t-=Math.log(x);x++;}
 var q=1/(x*x);
 return t+(x-.5)*Math.log(x)-x+.5*Math.log(2*Math.PI)+(1/12+q*(-1/360+q*(1/1260+q*(-1/1680+q/1188))))/x;
}
function gammaP(a,x,tail){
 if(x===0)return tail?1:0;
 var scale=Math.exp(a*Math.log(x)-x-lg(a)),v,i,d;
 if(x<a+1){
  d=1/a;v=d;for(i=1;i<100000;i++){d*=x/(a+i);v+=d;if(d<v*1e-15)break;}
  return tail?1-v*scale:v*scale;
 }
 var b=x+1-a,c=1e100;d=1/b;v=d;
 for(i=1;i<5000;i++){
  var f=i*(a-i);b+=2;d=1/(b+f*d);c=b+f/c;v*=c*d;if(Math.abs(c*d-1)<1e-15)break;
 }
 return tail?v*scale:1-v*scale;
}
function phi(z){return gammaP(.5,z*z/2,true)*(z<0?.5:-.5)+(z<0?0:1);}
function quantile(p,df){
 var lo=df?0:-10,hi=df?df*3+100:10;
 for(var j=0;j<56;j++){var mid=(lo+hi)/2;if((df?gammaP(df/2,mid/2):phi(mid))<p)lo=mid;else hi=mid;}
 return (lo+hi)/2;
}
function fTail(f,d1,d2){
 var a=d2/2,b=d1/2,x=d2/(d2+d1*f),swap=x>(a+1)/(a+b+2);
 if(swap){var u=a;a=b;b=u;x=1-x;}
 var v=1,c=1,d=0;
 for(var i=1;i<10000;i++){
  var k=Math.floor(i/2),m=a+2*k,t=i%2?-(a+k)*(a+b+k)*x/(m*(m+1)):k*(b-k)*x/((m-1)*m);
  d=1/(1+t*d);c=1+t/c;v*=c*d;
  if(Math.abs(c*d-1)<1e-14)break;
 }
 var prob=Math.exp(lg(a+b)-lg(a)-lg(b)+a*Math.log(x)+b*Math.log(1-x))/(a*v);
 return swap?1-prob:prob;
}
function normalAD(sorted,m,s){
 var n=sorted.length,sum=0;
 sorted.forEach(function(v,i){sum+=(2*i+1)*(Math.log(Math.max(1e-300,phi((v-m)/s)))+Math.log(Math.max(1e-300,phi((m-sorted[n-1-i])/s))));});
 var ad=-n-sum/n,z=ad*(1+.75/n+2.25/(n*n));
 // Stephens finite-sample approximation
 var p=z<.2?1-Math.exp(-13.436+101.14*z-223.73*z*z):z<.34?1-Math.exp(-8.318+42.796*z-59.938*z*z):z<.6?Math.exp(.9177-4.279*z-1.38*z*z):z<=13?Math.exp(1.2937-5.709*z+.0186*z*z):0;
 return [ad,p];
}
function indices(x,w,l,h,target,confidence){
 var st=stats(x),s=st.s,m=st.m,n=x.length,sort=x.slice().sort(function(a,b){return a-b;});
 guard((l!==null||h!==null)&&(l===null||h===null||l<h),T("Check specification limits."));
 var ad=s&&n>=3?normalAD(sort,m,s):[null,null],below=0,above=0;
 x.forEach(function(v){if(l!==null&&v<l)below++;if(h!==null&&v>h)above++;});
 var res={ad:ad,sorted:sort,oos:(below+above)/n,observed:[below*1e6/n,above*1e6/n,(below+above)*1e6/n]};
 function calc(sd){
  var r={ppm:[]};if(!sd)return r;
  if(l!==null)r.low=(m-l)/(3*sd);if(h!==null)r.high=(h-m)/(3*sd);
  if(l!==null&&h!==null){r.width=(h-l)/(6*sd);r.k=Math.min(r.high,r.low);}
  if(ad[1]>=.05){var a=l===null?0:1e6*phi(-3*r.low),b=h===null?0:1e6*phi(-3*r.high);r.ppm=[a,b,a+b];}
  return r;
 }
 res.c=calc(w);res.p=calc(s);res.ci=[];res.pkci=[];
 if(res.p.width){
  if(target!==null)res.cpm=(h-l)/(6*Math.sqrt(s*s+(m-target)*(m-target)));
  if(n>=25){
   var a=(1-confidence)/2,se=Math.sqrt(1/(9*n)+res.p.k*res.p.k/(2*(n-1)));
   res.ci=[a,1-a].map(function(q){return res.p.width*Math.sqrt(quantile(q,n-1)/(n-1));});
   res.pkci=[a,1-a,2*a].map(function(q){return res.p.k+se*quantile(q);});
  }
 }
 return res;
}
