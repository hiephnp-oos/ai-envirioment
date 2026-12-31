function parseCSV(text){
 var cells=0,out=[],r=[],s="",quoted=false,closed=false,c,i;
 text=text.replace(/^\uFEFF/,"");
 for(i=0;i<text.length;i++){
  c=text.charAt(i);
  if(quoted){
   if(c==='"'){if(text.charAt(i+1)==='"'){s+=c;i++;}else{quoted=false;closed=true;}}else s+=c;
  }else if(c===","||c==="\r"||c==="\n"){
   guard(++cells<=2000000&&r.length<16384&&out.length<1048576,"CSV dimensions");r.push(s);s="";closed=false;
   if(c!==","){out.push(r);r=[];if(c==="\r"&&text.charAt(i+1)==="\n")i++;}
  }else{
   guard(!closed,T("Junk after quoted field"));
   if(c==='"'){guard(!s,T("Unexpected quote"));quoted=true;}else s+=c;
  }
 }
 guard(!quoted,T("Unclosed field"));
 if(r.length||s||closed){guard(++cells<=2000000&&r.length<16384&&out.length<1048576,"CSV dimensions");r.push(s);out.push(r);}
 return out;
}
function encodeCSV(rows){
 var risks=0;
 var csv=rows.map(function(r){return r.map(function(v){
  if(typeof v==="string"&&/^\s*[=+@-]/.test(v)){risks++;v="'"+v;}
  return '"'+String(v===null?"":v).replace(/"/g,'""')+'"';
 }).join(",");}).join("\r\n");
 return {csv:csv,risks:risks};
}
function uniqueIndex(a,ix){
 var idx=dict(),errors=[];
 a.r.forEach(function(r){var k=key(r,ix);if(k in idx)errors.push([k,idx[k].id,r.id]);else idx[k]=r;});
 guard(!errors.length,T("Duplicate keys and source rows: ")+JSON.stringify(errors));return idx;
}
function join(a,b,mode,q){
 var bom=mode==="bom",merge=mode==="merge",left,right;
 if(bom){
  cfg.keys="Parent|Child";if(a.c("Position",true)>=0||b.c("Position",true)>=0)cfg.keys+="|Position";
  [a,b].forEach(function(t){["Quantity","Revision","Unit"].forEach(function(h){var j=t.c(h);t.r.forEach(function(r){guard(!empty(r[j]),T("Missing BOM field: ")+h);if(h==="Quantity"){r[j]=required(r[j]);guard(r[j]>=0,T("Negative quantity"));}});});});
 }
 left=keys(a);right=keys(b);
 if(!merge)uniqueIndex(a,left);
 var lookup=uniqueIndex(b,right),used=dict(),match=0,miss=0,p,other;
 if(merge){
  var heads=a.h.slice(),cols=[];
  b.h.forEach(function(h,i){if(right.indexOf(i)<0){
   var n=h,j=1;while(heads.map(norm).indexOf(norm(n))>=0)n=h+"_"+j++;
   if(n!==h)note("Renamed",n);heads.push(n);cols.push(i);
  }});
  p=sheet("Merge",[T("Status")].concat(heads));other=sheet("Unused",b.h);
 }else{
  p=sheet("Changed","Key|Field|Before|After|Row A|Row B");other=sheet("Added",b.h);
  var removed=sheet("Deleted",a.h),all=Object.keys(a.index);
  Object.keys(b.index).forEach(function(h){if(all.indexOf(h)<0)all.push(h);});
 }
 var formulaPanel;
 if(q&&q.beforeFormulas){
  formulaPanel=sheet("Formula changes","Key|Field|Original formula|Current formula|Row A|Row B|Before|After");
  note("Original drift","Original monitored between B12 comparisons in this session.");
 }
 a.r.forEach(function(r){
  var k=key(r,left),s=lookup[k];used[k]=true;if(!s)miss++;else match++;
  if(merge)p.rows.push([s?T("Matched"):T("Unmatched")].concat(r,cols.map(function(i){return s?s[i]:null;})));
  else if(!s)removed.rows.push(r);
  else all.forEach(function(h){var x=r[a.index[h]],y=s[b.index[h]];if(formulaPanel){
   var old=q.beforeFormulas[r.id+":"+a.index[h]],now=q.afterFormulas[s.id+":"+b.index[h]];
   if(old!==now){formulaPanel.rows.push([k,h,old||null,now||null,r.id,s.id,x,y]);return;}
  }
  if(JSON.stringify(x)!==JSON.stringify(y))p.rows.push([k,h,x,y,r.id,s.id]);});
 });
 b.r.forEach(function(r){if(!used[key(r,right)])other.rows.push(r);});
 note("Matched",match);note("Unmatched",miss);note("Right only",other.rows.length-1);
}
function reshape(a,mode){
 var ix=keys(a),h=ix.map(function(i){return a.h[i];}),p;
 if(mode==="split"){
  partition(a.r,function(r){return key(r,ix);}).forEach(function(g,i){
   p=sheet("K"+(i+1),a.h);p.rows=p.rows.concat(g);p.file=JSON.parse(g.key).join("_");note(p.name,p.file);
  });
 }else if(mode==="stack"){
  var cols=cfg.values?fields(a,cfg.values):a.h.map(function(v,i){return i;}).filter(function(i){return ix.indexOf(i)<0;});
  uniqueIndex(a,ix);guard(cols.length&&cols.every(function(i,j){return ix.indexOf(i)<0&&cols.indexOf(i)===j;}),T("Choose distinct non-key value columns."));
  p=sheet("Stack",h.concat(rowLabels("Variable|Value")));
  a.r.forEach(function(r){var id=JSON.parse(key(r,ix));cols.forEach(function(i){p.rows.push(id.concat([a.h[i],r[i]]));});});
 }else{
  var j=a.c(cfg.variable),v=a.c(cfg.value);
  uniqueIndex(a,ix.concat([j]));var names=dict();
  a.r.forEach(function(r){if(!(r[j] in names)){names[r[j]]=h.length;h.push(String(r[j]));}});
  p=sheet("Unstack",h);
  partition(a.r,function(r){return key(r,ix);}).forEach(function(g){var r=JSON.parse(g.key);while(r.length<h.length)r.push(null);g.forEach(function(z){r[names[z[j]]]=z[v];});p.rows.push(r);});
  table(p);
 }
}
function fill(a){
 var p=sheet("Filled",a.h),log=sheet("Fill log","Row|Column|Source row"),prev=[];
 a.r.forEach(function(r){var z=r.slice();r.forEach(function(v,i){if(!empty(v))prev[i]=r;else if(prev[i]){z[i]=prev[i][i];log.rows.push([r.id,a.h[i],prev[i].id]);}});p.rows.push(z);});
}
function combine(files){
 guard(files.length<=256,"Batch file limit");
 var union=dict(),heads=[],tables=[],audit=sheet("File log","File|Rows|Missing|Extra|Result"),map=dict();
 words(cfg.aliases).forEach(function(pair){var q=pair.split(">");guard(q.length===2&&q[1],T("Use old>new aliases"));map[norm(q[0])]=q[1];});
 files.forEach(function(f){
  try{
   if(f.error)throw Error(T("Skipped"));
   if(f.csv)f.rows=parseCSV(f.csv);
   f.rows[0]=f.rows[0].map(function(h){return map[norm(h)]||h;});
   delete f.keys;var a=table(f);a.name=f.name;a.extra=[];
   Object.keys(a.index).forEach(function(k){if(!(k in union)){union[k]=heads.length;heads.push(a.h[a.index[k]]);if(tables.length)a.extra.push(k);}});
   tables.push(a);
  }catch(e){audit.rows.push([f.name,0,null,null,e.message]);}
 });
 guard(tables.length,T("No readable files."));
 guard(!("_file" in union)&&!("_row" in union),T("Reserve _File and _Row for source references."));
 var height=tables.reduce(function(n,a){return n+a.r.length;},1);
 guard(height<=1048576&&heads.length<=16382&&height*(heads.length+2)<=2000000,"Combined output exceeds worksheet budget");
 var p=sheet("Combined",heads.concat(["_File","_Row"]));
 tables.forEach(function(a){
  var missing=Object.keys(union).filter(function(h){return !(h in a.index);});
  audit.rows.push([a.name,a.r.length,missing.join("|"),a.extra.join("|"),T("Included")]);
  a.r.forEach(function(r){p.rows.push(heads.map(function(h){var i=a.c(h,true);return i<0?null:r[i];}).concat([a.name,r.id]));});
 });
 return table(p);
}
