// Pickers only change the values on display. The complete configuration stays intact.
function picker(mode,options){
 var map={spc:"measure order subgroup type unit",capability:"measure lsl usl target order unit",dashboard:"measure order groups subgroup lsl usl",
  inspect:"measure id lot characteristic unit",clean:"trim numeric dates",pareto:"category count",gage:"part operator trial measure tolerance",
  design:"parts operators trials",workflow:"preset steps order lsl usl",update:"measure order",combine:"recursive aliases",spec:"measure unit lsl usl"};
 var all=Object.keys(schema[mode]),primary=map[mode]?map[mode].split(" "):all.slice(0,7);
 var extra={spc:"rules limit",capability:"confidence rules limit",dashboard:"rules limit",pareto:"bars",gage:"alpha good conditional ndc",inspect:"limit"};
 if(extra[mode])all=all.concat(extra[mode].split(" "));
 return {primary:primary,more:all.filter(function(k){return primary.indexOf(k)<0;})};
}
function readableGroup(raw){
 function unpackGroup(s){
  if(typeof s!=="string"||s[0]!=="[")return s;
  try{return JSON.parse(s).map(function(v){return Array.isArray(v)?v[v.length-1]:v;}).join(" / ");}catch(e){return s;}
 }
 return String(raw).replace(/\[(?:[^\[\]]|\[[^\]]*\])*\]/g,unpackGroup).trim();
}
function chartPages(mode){
 var pages=[];
 reports.forEach(function(p){
  p.charts.forEach(function(spec,i){
   var info=spec.extra;
   if(info.source)return; // KPI dashboard owns its own small charts
   pages.push({panel:info.panel||{},diagnostic:mode==="capability"&&spec.type!=="fit",name:p.name,number:i+1,kind:spec.type,summary:info.summary||""});
  });
 });
 if(mode==="capability"){
  pages=pages.filter(function(p){return p.kind==="fit";}).concat(pages.filter(function(p){return p.kind!=="fit";}));
 }
 return pages;
}
function reviewText(mode){
 if(/^(spc|capability|dashboard|update)$/.test(mode)){
  var text=[T("Values")+"   "+cfg.measure,T("Order by")+"   "+(cfg.order||T("Worksheet order"))];
  if(cfg.subgroup)text.push(T("Subgroup")+"   "+cfg.subgroup);
  if(cfg.groups)text.push(T("Group")+"   "+cfg.groups);
  if(cfg.lsl||cfg.usl)text.push(T("Specification limits")+"   "+(cfg.lsl||"—")+"   /   "+(cfg.usl||"—"));
  text.push("",T("Recommended chart"),trim(promptText),T("Chart type")+"   "+cfg.chart);
  return text.join("\n");
 }
 var lines=[trim(promptText)];
 reports.forEach(function(p){
  if(p.name===T("Run Info"))return;
  lines.push(p.name+"   /   "+(p.rows.length-1)+" "+T("rows"));
 });
 var sample=reports[0].rows.slice(0,4).map(function(r){return r.slice(0,5).map(function(x){
  if(typeof x==="number")return String(+x.toPrecision(6));
  if(x&&typeof x==="object")return x.error||x.date||"";
  return x===null||x===undefined?"":String(x).slice(0,45);
 }).join("   |   ");});
 return lines.join("\n")+"\n\n"+sample.join("\n");
}
