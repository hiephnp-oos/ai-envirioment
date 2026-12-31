"use strict";
var labels={}, cfg, reports, notes, faults, source, second, promptText, fileList;
function T(k){return labels[k]||k;}
function guard(ok,msg){if(!ok)throw Error(msg);}
function dict(){return Object.create(null);}
function words(s){return s?s.split("|"):[];}
function rowLabels(s){return words(T(s));}
function sheet(name,heads){
 var p={name:T(name),rows:[typeof heads==="string"?rowLabels(heads):heads],charts:[]};
 reports.push(p);return p;
}
function chart(p,type,start,end,x,ys,title,extra){
 if(end>start)p.charts.push({type:type,start:start,end:end-1,x:x,y:ys,title:title,extra:extra||{}});
}
function note(key,value){notes.push([T(key),value]);}
function trim(x){return String(x).replace(/^[\s\u0085]+|[\s\u0085]+$/g,"");}
function norm(x){return trim(x).replace(/[\s\u0085]+/g," ").toLowerCase().normalize("NFC");}
function empty(v){return v===null||v===undefined||trim(v)==="";}
function unit(v){var s=empty(v)?"":trim(v);return /^[\u00b5\u03bc]H$/.test(s)?"uH":s;}
function showUnit(u){return u==="uH"?"\u00b5H":u;}
function number(v){
 if(typeof v==="number")return isFinite(v)?v:null;
 if(typeof v!=="string")return null;
 var dec=cfg.decimal==="."?"\\.":",",sep=cfg.thousands==="yes"?(dec===","?"\\.":","):"";
 var re=new RegExp("^[+-]?(?:[0-9]+"+(sep?"|[0-9]{1,3}(?:"+sep+"[0-9]{3})+":"")+")(?:"+dec+"[0-9]+)?(?:[Ee][+-]?[0-9]+)?$");
 if(!re.test(v))return null;
 if(sep)v=v.split(sep===","?",":".").join("");
 var n=Number(v.replace(",","."));
 return !isFinite(n)||(!n&&/[1-9]/.test(v.split(/[eE]/)[0]))?null:n;
}
function required(v){var n=number(v);guard(n!==null,T("Enter a finite decimal using the selected separator."));return n;}
function integer(v,min){var n=required(v);guard(n>=min&&n===Math.floor(n),T("Invalid count or subgroup size."));return n;}
function stamp(x,epoch){
 if(x&&x.date!==undefined){x=x.date;epoch=false;}
 if(typeof x==="number")return x>=(epoch?0:1)&&x<(epoch?2957004:2958466)&&(epoch||Math.floor(x)!==60)?(x-(epoch?24107:x<60?25568:25569))*86400000:null;
 if(!/^\d{4}-\d\d-\d\d(?:T\d\d:\d\d:\d\dZ?)?$/.test(x))return null;
 var t=Date.parse(x.length===10?x+"T00:00:00Z":x.replace(/Z?$/,"Z"));
 return isFinite(t)&&new Date(t).toISOString().slice(0,19)===(x.length===10?x+"T00:00:00":x.replace(/Z$/,""))?t:null;
}
function table(data){
 guard(data&&data.rows.length,T("Select a rectangle including headers."));
 var header=data.rows[0],index=dict();
 header.forEach(function(h,i){var key=data.keys?data.keys[i]:norm(h);
 guard(typeof h==="string"&&key&&!(key in index),T("Empty or duplicate header. Rename it and retry. ")+h);index[key]=i;});
 function col(h,optional){var k=norm(h);if(k in index)return index[k];guard(optional,T("Map the missing column: ")+h);return -1;}
 var rows=data.rows.slice(1);
 rows.forEach(function(r,i){guard(r.length===header.length,T("Ragged input row ")+(i+2));r.id=data.ids?data.ids[i]:i+(data.first||1)+1;r.epoch=data.epoch;});
 return {h:header,c:col,r:rows,index:index};
}
function key(r,ix){
 var vals=ix.map(function(i){guard(!empty(r[i]),T("Blank key at row ")+r.id);return r[i];});
 return JSON.stringify(vals);
}
function fields(a,s){guard(s,T("Select key fields separated by |"));return words(s).map(function(v){return a.c(v);});}
function keys(a){var ix=fields(a,cfg.keys);guard(ix.length<=5,T("Use one to five key fields."));return ix;}
function partition(rows,fn){
 var by=dict(),list=[];
 rows.forEach(function(r,i){var k=fn(r,i);if(!(k in by)){by[k]=[];by[k].key=k;list.push(by[k]);}by[k].push(r);});return list;
}
function stats(a){
 var mean=0,q=0,min=Infinity,max=-Infinity,total=0;
 a.forEach(function(x,i){var d=x-mean;mean+=d/(i+1);q+=d*(x-mean);min=Math.min(min,x);max=Math.max(max,x);total+=x;});
 return {n:a.length,m:mean,s:a.length<2?null:Math.sqrt(q/(a.length-1)),min:min,max:max,sum:total};
}
function histogram(x,p,label,draw){
 var st=stats(x),k=1,n=1,bins=[],edges=[],start=p.rows.length+1;
 if(!x.length)return;
 if(st.max!==st.min)while(n<x.length){n*=2;k++;}
 for(var j=0;j<=k;j++){
  edges.push(j===k?st.max:st.min+(st.max-st.min)*j/k);
  guard(!j||st.max===st.min||edges[j]>edges[j-1],T("Histogram precision collapsed. Rescale the input."));bins.push(0);
 }
 x.forEach(function(v){var i=0;while(i<k-1&&v>=edges[i+1])i++;bins[i]++;});
 guard(stats(bins).sum===x.length,T("Frequency mismatch"));
 for(j=0;j<k;j++)p.rows.push([label,edges[j],edges[j+1],bins[j]]);
 if(draw)chart(p,"bar",start,p.rows.length+1,2,[4],T("Histogram")+"   /   "+readableGroup(label));
 return {edges:edges,bins:bins.slice(0,k)};
}
function inspect(a,clean){
 var p=sheet("Results",clean?[T("Row")].concat(a.h):"Group|n|Mean|Sample SD|Minimum|Maximum|Chart"),
 raw=sheet("Original",[T("Row")].concat(a.h)),issues=sheet("Exceptions","Row|Field|Original|Reason|Disposition"),
 affected=dict(),seen=dict(),valid=[],ix=cfg.keys?keys(a):[],units=dict(),trans=cfg.trim?fields(a,cfg.trim):[],count=0;
 var m,id,u,time,g,preview,dup=dict();
 if(!clean){
  guard(trim(cfg.characteristic),T("Declare one characteristic."));m=a.c(cfg.measure);id=a.c(cfg.id);
  g=[cfg.product,cfg.supplier,cfg.poolLots==="yes"?"":cfg.lot,cfg.poolMachines==="yes"?"":cfg.machine].filter(Boolean).map(function(s){return a.c(s);});
  a.c(cfg.lot);u=cfg.unitColumn?a.c(cfg.unitColumn):-1;time=cfg.timestamp?a.c(cfg.timestamp):-1;
  guard(unit(cfg.unit),T("Declare the expected unit."));preview=sheet("Included","Row|Part ID|Group|Measurement|Unit");
 }
 function dk(r){return JSON.stringify(ix.map(function(i){return r[i];}));}
 if(ix.length)a.r.forEach(function(r){dup[dk(r)]=(dup[dk(r)]||0)+1;});
 a.r.forEach(function(r){
  var z=r.slice(),ok=true;
  function issue(i,msg,block){affected[r.id]=1;if(block)ok=false;issues.rows.push([r.id,a.h[i],r[i],msg,block?T("Excluded"):T("Review")]);}
  raw.rows.push([r.id].concat(r));
  trans.forEach(function(i){if(typeof z[i]==="string")z[i]=trim(z[i]);});
  if(ix.length&&dup[dk(r)]>1)issue(ix[0],T("Duplicate key"),false);
  z.forEach(function(v,i){if(v&&typeof v==="object"&&v.error)issue(i,T("Excel error"),!clean);if(clean&&empty(v))issue(i,T("Blank"),false);});
  if(clean){
   words(cfg.numeric).forEach(function(h){var i=a.c(h),v=number(z[i]);if(v===null)issue(i,T("Invalid number"),false);else z[i]=v;});
   words(cfg.dates).forEach(function(h){var i=a.c(h),v=stamp(z[i],r.epoch);if(v===null)issue(i,T("Invalid date"),false);else z[i]={date:v/86400000+25569};});
   p.rows.push([r.id].concat(z));count++;return;
  }
  if(empty(z[id]))issue(id,T("Missing identifier"),true);
  if(typeof z[id]==="number")issue(id,T("Numeric ID may have lost leading zeros"),false);
  if(time>=0&&stamp(z[time],r.epoch)===null)issue(time,T("Invalid timestamp"),false);
  var val=number(z[m]),sym=u<0?unit(cfg.unit):unit(z[u]);
  if(val===null)issue(m,T("Invalid or ambiguous measurement"),true);
  if(sym!==unit(cfg.unit))issue(u,T("Review unit"),true);
  if(sym)units[sym]=1;
  if(cfg.characteristicColumn&&z[a.c(cfg.characteristicColumn)]!==cfg.characteristic)issue(a.c(cfg.characteristicColumn),T("Other characteristic"),true);
  g.forEach(function(i){if(empty(z[i]))issue(i,T("Missing grouping key"),true);});
  if(ok){
   var label=JSON.stringify([cfg.characteristic].concat(g.map(function(i){return z[i];}),[showUnit(sym)]));
   valid.push({label:label,v:val,data:z,row:r.id});count++;preview.rows.push([r.id,String(z[id]),label,val,showUnit(sym)]);
  }
 });
 var mixed=Object.keys(units).length>1;
 if(!clean&&!mixed){
  var hist=sheet("Histogram","Group|Left|Right|Count");
  partition(valid,function(v){return v.label;}).forEach(function(group,i){
   var x=group.map(function(t){return t.v;}),s=stats(x),draw=i>=+cfg.offset&&i<+cfg.offset+(+cfg.limit);
   p.rows.push([group.key,s.n,s.m,s.s,s.min,s.max,draw?T("Included"):T("Omitted")]);histogram(x,hist,group.key,draw);
  });
 }
 if(mixed){valid.length=0;p.rows.push([T("Mixed units. Separate before analysis.")]);count=0;preview.rows.length=1;}
 note("Input",a.r.length);note("Included",count);note("Excluded",a.r.length-count);note("Affected rows",Object.keys(affected).length);note("Issues",issues.rows.length-1);
 if(mixed)note("Blocked by mixed units",true);return valid;
}
