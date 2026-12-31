function design(){
 var seed=integer(cfg.seed,1),p=integer(cfg.parts,5),o=integer(cfg.operators,2),t=integer(cfg.trials,2),a=[],i,j,k;
 guard(p*o*t<1048576&&seed<2147483647,T("Check design size and seed."));
 for(i=1;i<=p;i++)for(j=1;j<=o;j++)for(k=1;k<=t;k++)a.push([i,j,k,null]);
 for(i=a.length-1;i>0;i--){seed=seed*16807%2147483647;j=Math.floor(seed/2147483647*(i+1));var temp=a[i];a[i]=a[j];a[j]=temp;}
 var study=sheet("Study","Part|Operator|Trial|Measurement");study.rows=study.rows.concat(a);
 if(p<10||o<3||t<3)note("Small study",true);
}
function gage(a,quick){
 var ip=a.c(cfg.part),io=a.c(cfg.operator),it=a.c(cfg.trial),iv=a.c(cfg.measure);
 uniqueIndex(a,[ip,io,it]);
 function split(ix){return partition(a.r,function(r){return key(r,ix);});}
 var parts=split([ip]),ops=split([io]),cells=split([ip,io]),p=parts.length,o=ops.length,t=split([it]).length;
 guard(p>=5&&o>=2&&t>=2&&cells.length===p*o&&cells.every(function(c){return c.length===t;}),T("Require balanced crossed study, minimum 5 x 2 x 2."));
 if(p<10||o<3||t<3)note("Small study",true);
 function vals(rows){return rows.map(function(r){return required(r[iv]);});}
 var mean=stats(vals(a.r)).m;
 function between(groups){return stats(groups.map(function(g){return g.length*Math.pow(stats(vals(g)).m-mean,2);})).sum;}
 var ps=between(parts),os=between(ops),interaction=Math.max(0,between(cells)-ps-os);
 var residual=stats(cells.map(function(g){return Math.pow(stats(vals(g)).s,2)*(t-1);})).sum;
 var df=[p-1,o-1,(p-1)*(o-1),p*o*(t-1)],ss=[ps,os,interaction,residual];
 var ms=ss.map(function(v,i){return v/df[i];}),im=ms[2],e=ms[3],prob=e?fTail(im/e,df[2],df[3]):im?0:1,pool=prob>+cfg.alpha;
 var an=sheet("ANOVA","Source|df|SS|MS|F|p");
 if(pool){e=(residual+interaction)/(df[2]+df[3]);im=e;}
 rowLabels("Part|Operator|Interaction|Repeatability").forEach(function(name,i){
  var den=i===2?ms[3]:im,f=den&&i<3?ms[i]/den:null;
  an.rows.push([name,df[i],ss[i],ms[i],f,i===2?prob:i<2&&f!==null?fTail(f,df[i],pool?df[2]+df[3]:df[2]):null]);
 });
 note("Interaction pooled",pool);if(pool)an.rows.push([T("Pooled error"),df[2]+df[3],residual+interaction,e]);
 var names=rowLabels("Repeatability|Operator|Interaction|Part|GRR|Total");
 var variance=[e,(ms[1]-im)/(p*t),(im-e)/t,(ms[0]-im)/(o*t)].map(function(x,i){if(x<0)note("Negative estimate set to zero",names[i]);return Math.max(0,x);});
 var grr=Math.sqrt(stats(variance.slice(0,3)).sum),total=Math.sqrt(stats(variance).sum),ndc=grr?Math.floor(1.41*Math.sqrt(variance[3])/grr):null;
 var tol=specValue(cfg.tolerance);guard(tol===null||tol>0,T("Positive tolerance required."));
 var v=sheet("Variation","Source|Variance|SD|Study 6s|Study %|Tolerance %");
 variance.concat([grr*grr,total*total]).forEach(function(x,i){var sd=Math.sqrt(x);v.rows.push([names[i],x,sd,6*sd,total?100*sd/total:null,tol?600*sd/tol:null]);});
 var pct=100*grr/total;
 v.rows.push(["ndc",ndc,grr?pct<+cfg.good&&ndc>=+cfg.ndc?T("Acceptable"):pct<=+cfg.conditional?T("Conditionally acceptable"):T("Unacceptable"):T("Zero GRR, ndc undefined")]);
 if(quick){
  var details=notes.map(function(r){return r[0]+" "+r[1];}).join("   /   ");
  chart(v,"bar",2,7,1,[5],T("Variation")+" / "+v.rows[0][4],{summary:details});
 }
 return {ms:ms,variance:variance,ndc:ndc,p:prob};
}
function pareto(a){
 var category=a.c(cfg.category),count=cfg.count?a.c(cfg.count):-1,g=cfg.groups?fields(a,cfg.groups):[];
 var p=sheet("Pareto","Category|Count|Cumulative|80%|Priority|Group");
 partition(a.r,function(r){return key(r,g);}).forEach(function(group){
  var list=partition(group,function(r){guard(!empty(r[category]),T("Missing category"));return String(r[category]);}).map(function(rows,i){
   return {name:rows.key,i:i,v:stats(rows.map(function(r){return count<0?1:integer(r[count],0);})).sum};
  }).sort(function(a,b){return b.v-a.v||a.i-b.i;});
  function sum(arr){return stats(arr.map(function(o){return o.v;})).sum;}
  var total=sum(list),n=+cfg.bars,start=p.rows.length+1,c=0;
  guard(total>0,T("No counts."));
  if(list.length>n)list.push({name:T("Other"),v:sum(list.splice(n-1))});
  list.forEach(function(o){var vital=c<total*.8;c+=o.v;p.rows.push([o.name,o.v,c/total,.8,vital?T("Vital few"):"",group.key]);});
  chart(p,"pareto",start,p.rows.length+1,1,[2,3,4],T("Pareto")+"   /   "+cfg.category+"   "+readableGroup(group.key),{summary:total+" "+T("total")+"     /     "+p.rows.slice(start-1).filter(function(r){return r[4];}).length+" "+T("categories reach 80%")});
 });
}
function fish(a){
 var cat=a.c("6M"),cause=a.c("Cause"),status=a.c("Status"),proof=a.c("Evidence or reason");
 var p=sheet("Fishbone","6M|Cause|Status|Evidence or reason");p.fish=true;
 a.r.forEach(function(r){if(empty(r[cause]))return;
 guard(rowLabels("People|Machine|Material|Method|Measurement|Environment").indexOf(r[cat])>=0,T("Invalid 6M category at row ")+r.id);
 guard(["Suspected","Verified","Rejected"].indexOf(r[status])>=0&&(r[status]==="Suspected"||!empty(r[proof])),T("Enter status and supporting evidence or reason."));
 p.rows.push([r[cat],r[cause],r[status],r[proof]]);
 });
}
function engineering(a,mode){
 function val(r,h){return required(r[a.c(h)]);}
 if(mode==="tolerance"){
  guard(a.r.length&&cfg.unit,T("Enter the stack components and unit."));var nom=0,wc=0,sq=0;
  a.r.forEach(function(r){var sign=val(r,"Sign"),t=val(r,"Tolerance");guard(Math.abs(sign)===1&&t>=0&&unit(r[a.c("Unit")])===cfg.unit,T("Check signs, tolerance and unit."));nom+=sign*val(r,"Nominal");wc+=t;sq+=t*t;});
  sheet("Stack","Nominal|Worst case|RSS|Minimum|Maximum|Unit").rows.push([nom,wc,Math.sqrt(sq),nom-wc,nom+wc,cfg.unit]);return;
 }
 if(mode==="oee"){
  var p=sheet("Production","Row|Availability|Performance|Quality yield|OEE|Scrap|Capacity|Status");
  a.r.forEach(function(r){
   var time=val(r,"Planned"),down=val(r,"Down"),cycle=val(r,"Ideal"),total=integer(r[a.c("Total")],0),good=integer(r[a.c("Good")],0);
   if(time<=down||down<0||cycle<=0||total===0||good>total){p.rows.push([r.id,null,null,null,null,null,null,T("Invalid inputs")]);return;}
   var av=(time-down)/time,cap=(time-down)*60/cycle,perf=total/cap,q=good/total;
   p.rows.push([r.id,av,perf,q,av*perf*q,total-good,cap,perf>1?T("Input error above 100%"):T("OK")]);
  });return;
 }
 var target=unit(cfg.to),from=unit(cfg.unit),units=[{m:1,mm:.001,cm:.01,in:.0254,ft:.3048},{H:1,mH:.001,uH:1e-6,MH:1e6},{kg:1,g:.001,lb:.45359237},{Pa:1,kPa:1000,MPa:1e6,bar:1e5,psi:6894.757293168},{s:1,min:60,h:3600}],factor;
 if(mode==="convert"){
  units.forEach(function(u){if(typeof u[from]==="number"&&typeof u[target]==="number")factor=u[from]/u[target];});
  guard(factor,T("Incompatible unit pair"));note("Factor",factor);
 }
 var out=sheet("Trial","Row|Original|Unit|Result|Output unit"),l=specValue(cfg.lsl),h=specValue(cfg.usl);
 if(mode==="spec")guard((l!==null||h!==null)&&(l===null||h===null||l<h),T("Check limits."));
 a.r.forEach(function(r){var x=val(r,cfg.measure);
 if(cfg.unitColumn)guard(unit(r[a.c(cfg.unitColumn)])===from,T("Mixed units"));
 out.rows.push([r.id,x,showUnit(from),factor?x*factor:(l===null||x>=l)&&(h===null||x<=h)?T("PASS"):T("FAIL"),showUnit(factor?target:from)]);});
}
