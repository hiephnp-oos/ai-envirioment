// NIST e-Handbook 6.3.2.1. Normal sample range moments, c4 via gamma ratio.
var rangeD=[null,null,[2/Math.sqrt(Math.PI),Math.sqrt(2-4/Math.PI)],[1.69256875,.888368],[2.05875075,.8798082],[2.32592895,.86408194],[2.53441272,.84803969],[2.70435675,.83320534],[2.84720061,.81983149],[2.97002632,.80783427],[3.07750546,.79705067]];
function c4(n){return Math.sqrt(2/(n-1))*Math.exp(lg(n/2)-lg((n-1)/2));}
function nelson(z,rules){
 var ids=[],n=z.length;
 function run(len,fn){if(n<len)return false;for(var i=n-len;i<n;i++)if(!fn(z[i],i,i===n-len))return false;return true;}
 function side(length,threshold,hits){
  if(n<length)return false;
  var pos=0,neg=0;z.slice(-length).forEach(function(v){if(v>threshold)pos++;if(v< -threshold)neg++;});return Math.max(pos,neg)>=hits;
 }
 function rule(id,yes){if(yes&&rules.indexOf(String(id))>=0)ids.push(id);}
 rule(1,Math.abs(z[n-1])>3);rule(2,side(9,0,9));
 rule(3,run(6,function(v,i,first){return first||(v-z[i-1])*(z[n-1]-z[n-2])>0;}));
 rule(4,run(14,function(v,i,first){return first||i===n-13||(v-z[i-1])*(z[i-1]-z[i-2])<0;}));
 rule(5,side(3,2,2));rule(6,side(5,1,4));
 rule(7,run(15,function(v){return Math.abs(v)<1;}));
 rule(8,run(8,function(v){return Math.abs(v)>1;})&&!side(8,0,8));return ids.join(",");
}
function recommend(type,ns){
 var fixed=ns.every(function(v){return v===ns[0];});
 if(type==="measurement")return !fixed||ns[0]>10?"Xbar-S":ns[0]===1?"I-MR":"Xbar-R";
 return type==="defectives"?(fixed?"np":"p"):(fixed?"c":"u");
}
function model(points,kind){
 var w=kind==="I-MR",attr=kind.length<3,sample=points.filter(function(p){return !p.out&&!p.next;});
 guard(sample.length>=2,T("At least two baseline points required."));
 var n=sample[0].n,fixed=points.every(function(p){return p.n===n;}),x=[],spread=[],ss=0,df=0,total=0,size=0;
 sample.forEach(function(p){
  if(attr){total+=p.v;size+=p.n;return;}
  p.x.forEach(function(v){x.push(v);});if(p.d!==null)spread.push(p.d);
  if(!w){ss+=p.d*p.d*(p.n-1);df+=p.n-1;}
 });
 var mid,sigma,ratio,clipped=false;
 if(attr){
  guard(fixed||kind==="p"||kind==="u",T("Use p or u for varying opportunities."));
  ratio=total/size;mid=kind==="np"||kind==="c"?total/sample.length:ratio;
 }else{
  mid=stats(x).m;
  if(kind==="Xbar-R")guard(fixed&&n>=2&&n<=10,T("Choose Xbar-S for unequal or large groups."));
  guard(spread.length,T("No usable ranges."));
  sigma=kind==="Xbar-S"?(sample.every(function(p){return p.n===n;})?stats(spread).m/c4(n):Math.sqrt(ss/df)/c4(df+1)):stats(spread).m/rangeD[w?2:n][0];
 }
 function wordsOfRule(v){return v?v.split(",").length:0;}
 var history=[],disp=[],signals=0,flagged=0;
 function test(hist,v,mu,sd){hist.push(sd?(v-mu)/sd:v===mu?0:(v>mu?1:-1)*1e12);return nelson(hist,cfg.rules);}
 points.forEach(function(p){
  var denom=p.n,sd;
  if(attr){
   sd=kind==="p"?Math.sqrt(ratio*(1-ratio)/denom):kind==="np"?Math.sqrt(mid*(1-ratio)):kind==="u"?Math.sqrt(ratio/denom):Math.sqrt(mid);
   if(kind==="p"||kind==="u")p.v/=denom;
  }else{
   sd=sigma/Math.sqrt(denom);
   var d=kind==="Xbar-S"?[c4(denom),Math.sqrt(1-Math.pow(c4(denom),2))]:rangeD[w?2:denom];
   p.dc=sigma*d[0];p.dl=Math.max(0,p.dc-3*sigma*d[1]);p.du=p.dc+3*sigma*d[1];
   if(p.d!==null&&!p.out)p.dr=test(disp,p.d,p.dc,sigma*d[1]);
  }
  p.mid=mid;p.low=mid-3*sd;p.high=mid+3*sd;
  p.rawLow=p.low;
  if(attr&&p.low<0){p.low=0;clipped=true;}
  p.rules=p.out?T("Excluded"):test(history,p.v,mid,sd);
  if(!p.out&&(p.rules||p.dr)){flagged++;signals+=wordsOfRule(p.rules)+wordsOfRule(p.dr);}
 });
 return {sigma:sigma,flagged:flagged,signals:signals,pre:sample.length<(w?100:25),clipped:clipped};
}
function specValue(s){return empty(s)?null:required(s);}
function capability(x,w,result,label,p,draw,quickFit){
 var l=specValue(cfg.lsl),h=specValue(cfg.usl),target=specValue(cfg.target),st=stats(x),v=indices(x,w,l,h,target,+cfg.confidence);
 var ongoing=cfg.study==="ongoing",k=ongoing?v.c.k:v.p.k;
 var reason=result.pre?T("Preliminary"):result.signals?T("Signals"):!(v.ad[1]>=.05)?T("Normality unresolved or rejected"):k===undefined?T("Two limits and positive sigma required"):"";
 var verdict=reason?T("Verdict withheld: ")+reason:k>=(ongoing?+cfg.cpk:+cfg.ppk)?T("Meets threshold"):T("Below threshold");
 p.rows.push([label,verdict,w,st.s,v.c.width,v.c.k,v.c.high,v.c.low,v.p.width,v.p.k,v.p.high,v.p.low,v.cpm,v.ad[0],v.ad[1],v.oos].concat(v.observed,[v.c.ppm[0],v.c.ppm[1],v.c.ppm[2],v.p.ppm[0],v.p.ppm[1],v.p.ppm[2],x.length<25?T("Not shown (n < 25)"):v.ci[0],v.ci[1]],v.pkci));
 if(l===null||h===null)note("One-sided specification, no two-sided indices",label);
 if(!draw)return v;
 var tag=cfg.measure+(unit(cfg.unit)===T("Unspecified")?"":" ("+showUnit(unit(cfg.unit))+")")+"   "+readableGroup(label.replace(/ I$/,""));
 var span=st.max-st.min||Math.max(Math.abs(st.m)*.01,1);
 function nearby(z){return z!==null&&z>=st.min-.35*span&&z<=st.max+.35*span;}
 var off=[];
 if(!quickFit){
  var plots=sheet("Plot "+reports.length,"Sequence|Reading|LSL|USL|Target|Normal quantile|Ordered|Reference");
  x.forEach(function(val,i){var z=quantile((i+.5)/x.length);plots.rows.push([i+1,val,l,h,target,z,v.sorted[i],st.m+z*st.s]);});
  var ys=[2];if(nearby(l))ys.push(3);if(nearby(h))ys.push(4);if(nearby(target))ys.push(5);
  chart(plots,"line",2,x.length+2,1,ys,T("Readings")+"   /   "+tag,{summary:["LSL "+cfg.lsl,"USL "+cfg.usl,T("Target")+" "+cfg.target].filter(function(t){return !/ $/.test(t);}).join("     ")});
  chart(plots,"scatter",2,x.length+2,6,[7,8],T("Normal probability")+"   /   "+tag,{summary:T("Normal probability")});
 }
 var hist=sheet("Fit "+reports.length,"Group|Left|Right|Count|Center|Overall|Within");
 var bins=histogram(x,hist,label,false),width=bins.edges[1]-bins.edges[0];
 function density(center,sd){return sd?x.length*width*Math.exp(-.5*Math.pow((center-st.m)/sd,2))/(sd*Math.sqrt(2*Math.PI)):null;}
 hist.rows.slice(1).forEach(function(r){var center=(r[1]+r[2])/2;r.push(center,density(center,st.s),density(center,w));});
 function metric(value){return typeof value==="number"&&isFinite(value)?value.toFixed(3):"—";}
 var summary="n = "+x.length+"     Cp "+metric(v.c.width)+"     Cpk "+metric(v.c.k)+"     Pp "+metric(v.p.width)+"     Ppk "+metric(v.p.k)+"     "+verdict;
 var panel={low:cfg.lsl||"—",high:cfg.usl||"—",target:cfg.target||"—",average:metric(st.m),within:metric(w),overall:metric(st.s),
  count:x.length,miss:Math.round(v.oos*x.length),cp:metric(v.c.width),cpk:metric(v.c.k),pp:metric(v.p.width),ppk:metric(v.p.k),
  offScale:off.join("     "),verdict:verdict,tag:tag};
 panel.numbers={count:x.length,average:st.m,within:w,overall:st.s,low:l,target:target,high:h,miss:panel.miss,
  cpk:v.c.k,ppk:v.p.k,cp:v.c.width,pp:v.p.width,min:st.min,max:st.max,median:(v.sorted[Math.floor((x.length-1)/2)]+v.sorted[Math.floor(x.length/2)])/2};
 if(quickFit&&(l===null||h===null)){
  panel.verdict+="   /   "+(l===null?"Cpu "+metric(v.c.high)+"   Ppu "+metric(v.p.high):"Cpl "+metric(v.c.low)+"   Ppl "+metric(v.p.low));
 }
 var extra={panel:panel,summary:summary},title=T("Histogram")+"   /   "+tag;
 if(st.min===st.max){chart(hist,"fit",2,3,5,[4],title,extra);return v;}
 // Expand by whole empty bins so the bar edges and the XY scale coincide.
 var left=Math.min(st.min-width,st.m-3.5*st.s),right=Math.max(st.max+width,st.m+3.5*st.s);
 var fullLow=st.min,fullHigh=st.max;
 [l,h,target].forEach(function(z,i){
  if(z===null)return;
  fullLow=Math.min(fullLow,z);fullHigh=Math.max(fullHigh,z);
  if(z<st.min-span||z>st.max+span){off.push(["LSL","USL",T("Target")][i]+" "+z);return;}
  left=Math.min(left,z-width*.5);right=Math.max(right,z+width*.5);
 });
 panel.offScale=off.join("     ");
 if(off.length)extra.scale={low:fullLow,high:fullHigh,min:st.min,max:st.max,lsl:l,usl:h,target:target};
 var before=Math.ceil((st.min-left)/width),after=Math.ceil((right-st.max)/width);
 var x0=extra.x0=st.min-before*width,x1=extra.x1=st.max+after*width;
 var traces=extra.traces=[],peak=0,grid=[],overall=[];
 function trace(name,xx,yy,style){
  var col=hist.rows[0].length+1;
  hist.rows[0].push("X "+name,name);
  for(var i=0;i<xx.length;i++){
   if(!hist.rows[i+1])hist.rows.push([]);
   var r=hist.rows[i+1];
   while(r.length<col-1)r.push(null);
   r.push(xx[i],yy[i]);peak=Math.max(peak,yy[i]);
  }
  traces.push({x:col,y:col+1,n:xx.length,style:style});
 }
 var frequency=[],centers=[];
 for(var j=-before;j<bins.bins.length+after;j++){
  centers.push(st.min+(j+.5)*width);frequency.push(bins.bins[j]||0);
 }
 trace(hist.rows[0][3],centers,frequency,"count");
 for(var i=0;i<=160;i++){
  var z=x0+(x1-x0)*i/160;
  grid.push(z);overall.push(density(z,st.s));
 }
 trace(hist.rows[0][5],grid,overall,"overall");
 extra.top=Math.ceil(peak*1.12);
 trace(T("Mean")+" "+metric(st.m),[st.m,st.m],[0,peak],"mean");
 [l,h,target].forEach(function(z,i){
  if(z!==null&&z>=x0&&z<=x1)trace(["LSL","USL",T("Target")][i]+" "+z,[z,z],[0,peak],i===2?"target":"limit");
 });
 chart(hist,"fit",2,hist.rows.length+1,8,traces.map(function(t){return t.y;}),title,extra);
 return v;
}
function control(a,mode,base,history,tablesOnly,quickFit){
 var attr=cfg.type!=="measurement",measure=a.c(cfg.measure),order=cfg.order?a.c(cfg.order):-1,tie=cfg.tie?a.c(cfg.tie):-1;
 var sub=cfg.subgroup?a.c(cfg.subgroup):-1,stage=cfg.stage?a.c(cfg.stage):-1,sz=attr?a.c(cfg.size):-1;
 var groups=cfg.groups?fields(a,cfg.groups):[],unitCol=cfg.unitColumn?a.c(cfg.unitColumn):-1;
 guard(attr||unit(cfg.unit)&&cfg.characteristic,T("Declare the characteristic and unit."));
 guard(order>=0||cfg.rowOrder==="yes"&&a.c("_File",true)<0,T("Provide an order column or confirm row order for one file."));
 guard(!attr||mode!=="capability",T("Capability requires measurements."));
 var baseline=0;
 if(base){
  guard(JSON.stringify(base.h)===JSON.stringify(a.h),T("Baseline schema mismatch"));baseline=base.r.length;
  if(history){
   guard(JSON.stringify(history.h)===JSON.stringify(base.h)&&JSON.stringify(history.r.slice(0,baseline))===JSON.stringify(base.r),T("History baseline changed."));
   if(order>=0){
    var priorRows=dict(),identity=groups.concat([order],tie<0?[]:[tie]);
    history.r.forEach(function(row){priorRows[key(row,identity)]=JSON.stringify(row);});
    a.r=a.r.filter(function(row){
     var id=key(row,identity);
     if(!(id in priorRows))return true;
     guard(priorRows[id]===JSON.stringify(row),"Existing reading changed. Review history before updating.");
     return false;
    });
   }
   a.r=history.r.slice(baseline).concat(a.r);
  }
  a.r.forEach(function(r){r.next=true;});a.r=base.r.concat(a.r);
 }
 guard(a.r.length,T("Empty study"));
 var pts=sheet("Control","Group|Stage|Point|n|Phase|Value|Center|LCL|UCL|Rules|Spread|Spread center|Spread LCL|Spread UCL|Spread rules|Status|Source row"),
 dash=sheet("Dashboard","Group|Stage|n|Mean|s|Ppk|Cpk|Signals|Status|Chart|Method|Flagged points"),
 cap=mode==="capability"||cfg.usl||cfg.lsl?sheet("Capability","Group|Verdict|Within|Overall|Cp|Cpk|Cpu|Cpl|Pp|Ppk|Ppu|Ppl|Cpm|AD|p|OOS fraction|Observed low ppm|Observed high ppm|Observed ppm|Within low ppm|Within high ppm|Within ppm|Overall low ppm|Overall high ppm|Overall ppm|Pp lower|Pp upper|Ppk lower|Ppk upper|Ppk lower one-sided"):null;
 var frozen=cfg.freeze==="yes"||base,models=[],fitCount=0,chartCount=0,excluded=cfg.exclude?integer(cfg.exclude,1):0,found=false;
 if(excluded)guard(trim(cfg.cause),T("Document an assignable cause."));
 var fixedConfig=copy({},cfg);fixedConfig.freeze="yes";
 var runs=partition(a.r,function(r){return key(r,groups);});
 runs.forEach(function(run){
  var last=null,lastTie=null,prior=null,seen=dict();
  run.forEach(function(r){
   if(!attr&&unitCol>=0)guard(unit(r[unitCol])===unit(cfg.unit),T("Separate unknown or mixed units."));
   if(order>=0){
    var val=cfg.orderType==="timestamp"?stamp(r[order],r.epoch):number(r[order]),t=tie>=0?required(r[tie]):0;
    guard(val!==null&&(last===null||val>last||val===last&&t>lastTie),T("Order must increase. Resolve ties and sort explicitly."));last=val;lastTie=t;
   }
   var s=stage>=0?key(r,[stage]):"I";
   if(s!==prior){guard(!seen[s],T("Stage must be contiguous."));seen[s]=true;prior=s;}
  });
  // Stages share one axis. Choose counts or rates across the entire group.
  var sizes=attr?stats(run.map(function(r){return required(r[sz]);})):null;
  var draw=!tablesOnly&&chartCount++<Math.min(+cfg.limit,12),first=pts.rows.length+1,breaks=[],method="";
  partition(run,function(r){return stage<0?"I":String(r[stage]);}).forEach(function(segment){
   var clusters=sub<0||attr?segment.map(function(r){return [r];}):partition(segment,function(r){return key(r,[sub]);});
   var pos=0;
   var points=clusters.map(function(rows){
    var r=rows[0],n=attr?required(r[sz]):rows.length;
    rows.forEach(function(v){guard(segment[pos++]===v&&v.next===r.next,T("Keep each subgroup contiguous within a phase."));});
    var x=rows.map(function(z){return required(z[measure]);}),st=stats(x);
    if(attr){integer(x[0],0);guard(n>0,T("Positive denominator required."));if(cfg.type==="defectives")guard(integer(n,1)>=x[0],T("Defectives exceed sample."));}
    var out=!!excluded&&r.id===excluded&&!r.next;if(out)found=true;
    return {x:x,n:n,v:st.m,st:st,id:r.id,next:r.next,out:out};
   });
   var range=sizes||stats(points.map(function(p){return p.n;})),rec=recommend(cfg.type,[range.min,range.max]),kind=cfg.chart==="auto"?rec:cfg.chart;
   if(frozen&&cfg.chart==="auto"){if(!models.length)fixedConfig.chart=kind;guard(fixedConfig.chart===kind,T("Freeze separate studies for different chart types."));}
   var why=cfg.type+" "+T("size range ")+range.min+" - "+range.max+" => "+rec;
   if(promptText.indexOf(why)<0)promptText+="\n"+why;
   guard(kind===rec||rec==="Xbar-R"&&kind==="Xbar-S"||rec==="np"&&kind==="p"||rec==="c"&&kind==="u",T("Incompatible chart. Recommended: ")+rec);
   method=kind;
   var x=[];
   points.forEach(function(p,i){
    if(!attr&&kind!=="I-MR")guard(p.n>=2,T("Each subgroup needs at least two readings."));
    p.d=attr?null:kind==="I-MR"?i&&!points[i-1].out?Math.abs(p.v-points[i-1].v):null:kind==="Xbar-R"?p.st.max-p.st.min:p.st.s;
    if(!p.out)p.x.forEach(function(v){x.push(v);});
   });
   var m=model(points,kind);models.push(m);
   guard(!frozen||!m.pre,T("Preliminary limits cannot be frozen."));
   if(m.clipped)note("Negative lower limits set to zero",run.key);
   var status=m.pre?T("Insufficient data"):m.signals?T("Signals"):T("Stable");
   if(pts.rows.length+1>first)breaks.push(pts.rows.length+2-first);
   points.forEach(function(p,i){
    var ceiling=kind==="p"?1:kind==="np"?p.n:Infinity;
    var shown=Math.min(ceiling,p.high);
    if(shown!==p.high||p.low!==p.rawLow){
     var limits=reports.filter(function(report){return report.name==="Theoretical limits";})[0];
     if(!limits)limits=sheet("Theoretical limits",["Group","Stage","Point","LCL raw","UCL raw","LCL displayed","UCL displayed"]);
     limits.rows.push([run.key,segment.key,i+1,p.rawLow,p.high,p.low,shown]);
    }
    pts.rows.push([run.key,segment.key,i+1,p.n,p.next?"II":"I",p.v,p.mid,p.low,shown,p.rules,p.d,p.dc,p.dl,p.du,p.dr,m.pre?T("Preliminary"):status,p.id]);
   });
   var showFit=draw&&mode!=="dashboard"&&cap&&!attr&&fitCount++<Math.min(+cfg.limit,12);
   guard(!quickFit||showFit,T("Chart limit reached. Use Shift for the full report."));
   var st=stats(x),v=cap&&!attr?capability(x,m.sigma,m,run.key+" "+segment.key,cap,showFit,quickFit):null;
   if(draw&&mode==="capability"&&!showFit)note("Omitted",run.key+" "+segment.key);
   dash.rows.push([run.key,segment.key,x.length,st.m,st.s,v?v.p.k:null,v?v.c.k:null,m.signals,status,draw?T("Included"):T("Omitted"),kind,m.flagged]);
  });
  if(draw&&!quickFit){
   var end=pts.rows.length+1;
   var tag=cfg.measure+(attr||unit(cfg.unit)===T("Unspecified")?"":" ("+showUnit(unit(cfg.unit))+")")+"   "+readableGroup(run.key);
   var count=pts.rows.slice(first-1).filter(function(r){return (r[9]&&r[9]!==T("Excluded"))||r[14];}).length;
   var summary=method+"     "+(end-first)+" "+T("points")+"     "+count+" "+T("flagged")+"     "+T("Active rules")+" "+cfg.rules.split("").join(", ");
   chart(pts,"control",first,end,3,[6,7,8,9],(method==="I-MR"?T("Individuals"):method)+"   /   "+tag,{summary:summary,mark:10,breaks:breaks});
   if(!attr)chart(pts,"control",first,end,3,[11,12,13,14],(method==="I-MR"?T("Moving range"):T("Spread "))+"   /   "+tag,{summary:summary,mark:15,breaks:breaks});
   chart(dash,"control",first,end,3,[6,7,8,9],method+"   /   "+tag,{source:pts.name,mark:10,breaks:breaks});
  }
 });
 guard(!excluded||found,T("Excluded row must start a baseline point."));
 note("Active rules",cfg.rules);
 if(frozen){
  var lock=sheet("Frozen","Configuration|Baseline rows|History rows|Origin");
  lock.rows.push([JSON.stringify({name:"Phase",version:2,mode:"update",options:fixedConfig}),baseline||a.r.length,a.r.length,a.r[0].id]);
  var snapshot=sheet("Baseline",a.h);snapshot.rows=snapshot.rows.concat(a.r.slice(0,baseline||a.r.length));
  var appended=sheet("History",a.h);appended.rows=appended.rows.concat(a.r);
 }
 return models;
}
