// Infer column roles from the captured selection. Never infer specifications from observed extremes.
function autoChart(q,opts,view){
 if(!q.selection||q.saved||q.edit!==undefined)return false;
 var mode=q.mode,src=table(q.selection),keys=src.h.map(norm),rows=src.r;
 guard(rows.length>0,T("Empty study"));
 cfg=opts;
 function find(re){var found=[];keys.forEach(function(k,i){if(re.test(k))found.push(i);});return found.length===1?found[0]:-1;}
 function numeric(i){return i>=0&&rows.every(function(r){return number(r[i])!==null;});}
 function name(i){return i<0?"":src.h[i];}
 function constant(i){
  if(i<0)return "";
  var value=null;
  rows.forEach(function(r){if(!empty(r[i])){
   var n=required(r[i]);guard(value===null||value===n,T("Multiple specification values in ")+name(i));value=n;
  }});
  return value===null?"":String(value).replace(".",opts.decimal);
 }
 if(mode==="pareto"){
  var cat=find(/^(category|defect|cause|reason|failure|error|loại lỗi|lỗi|nguyên nhân)$/),count=find(/^(count|frequency|qty|quantity|số lượng|tần suất)$/);
  if(keys.length===1){opts.category=name(0);opts.count="";return true;}
  if(keys.length!==2)return false;
  if(count<0&&numeric(0)!==numeric(1))count=numeric(0)?0:1;
  if(cat<0&&count>=0&&!numeric(1-count))cat=1-count;
  if(cat<0||cat===count||!numeric(count))return false;
  opts.category=name(cat);opts.count=name(count);return true;
 }
 if(mode==="gage")return ["part","operator","trial","measurement"].every(function(k){return keys.indexOf(k)>=0;});
 if(!/^(spc|capability|dashboard)$/.test(mode))return false;
 var seq=find(/^(sequence|seq|sample|sample no|stt|index|order|thứ tự)$/),time=find(/^(time|timestamp|date|datetime|ngày)$/);
 var unitIx=find(/^(unit|units|đơn vị)$/),sub=find(/^(subgroup|nhóm con)$/),size=find(/^(size|sample size|opportunities)$/);
 var defect=find(/^(defects|defectives)$/),ambiguous=find(/^(count|counts|defect count)$/);
 var l=find(/^(lsl|lower spec limit)$/),h=find(/^(usl|upper spec limit)$/),target=find(/^(target|nominal)$/);
 if(seq>=0||time>=0){opts.order=name(seq>=0?seq:time);opts.orderType=seq>=0?"sequence":"timestamp";}
 else {opts.order="";opts.rowOrder="yes";}
 opts.subgroup=name(sub);
 opts.unitColumn=name(unitIx);
 opts.unit=T("Unspecified");
 if(unitIx>=0){
  opts.unit=unit(rows[0][unitIx]);
  guard(opts.unit&&rows.every(function(r){return unit(r[unitIx])===opts.unit;}),T("Separate unknown or mixed units."));
 }
 if(mode!=="spc"){opts.lsl=constant(l);opts.usl=constant(h);opts.target=constant(target);}
 var roles=[seq,time,unitIx,sub,size,l,h,target];
 var candidates=[],unknown=false;
 keys.forEach(function(k,i){
  if(roles.indexOf(i)>=0||/^(supplier|machine|product|lot)$/.test(k))return;
  if(/^(id|part id|serial|serial number)$/.test(k)){unknown=true;return;}
  if(numeric(i))candidates.push(i);else unknown=true;
 });
 if(size>=0)opts.size=name(size);
 if(candidates.length!==1||unknown){
  if(opts.measure==="Measurement"&&keys.indexOf("measurement")<0)opts.measure="";
  return false;
 }
 var ix=candidates[0];
 opts.measure=name(ix);opts.characteristic=opts.measure;
 if(ambiguous>=0||size>=0||defect>=0){
  if(defect!==ix||size<0||sub>=0||mode==="capability")return false;
  opts.type=keys[ix];
 }
 if(mode==="capability"&&!opts.lsl&&!opts.usl){
  if(!q.manual){
   view.more=view.primary.filter(function(k){return !/^(lsl|usl|target)$/.test(k);}).concat(view.more);
   view.primary=["lsl","usl","target"];
  }
  return false;
 }
 return !q.manual;
}
