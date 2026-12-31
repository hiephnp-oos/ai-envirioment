// Parse only local A1 arithmetic and quoted strings. Never evaluate source text here.
function parseLocal(item,q){
 var src=item[2],mode=q.mode,i=1,text="=",deps=[],owner=item[0]+","+item[1];
 guard(src[0]==="="&&src.length<=255,"Only simple arithmetic formulas up to 255 characters");
 while(i<src.length){
  var rest=src.slice(i),m=/^(?:"(?:[^"]|"")*"|[0-9]+(?:\.[0-9]*)?|[+*()&=<>.\/%^-])/.exec(rest);
  if(m){text+=m[0];i+=m[0].length;continue;}
  m=/^\$?([a-z]{1,3})\$?([1-9]\d*)/i.exec(rest);
  guard(m&&!/[A-Za-z0-9$_.(]/.test(rest.charAt(m[0].length)),"Unsupported reference syntax at "+owner);
  if(mode==="replace"&&m[0].replace(/\$/g,"").toUpperCase()===q.old){
   var repl=/^([A-Z]{1,3})([1-9]\d*)$/.exec(q.new);
   guard(repl,"Invalid replacement");
   m[1]=repl[1];m[2]=repl[2];
   text+=q.new;
  }else if(mode==="replace")text+=m[0];
  var col=0;
  m[1].toUpperCase().split("").forEach(function(c){col=col*26+c.charCodeAt(0)-64;});
  guard(col>=q.left&&col<=q.right&&+m[2]>=q.top&&+m[2]<=q.bottom,"Reference outside the working selection");
  deps.push(m[2]+","+col);
  if(mode==="replace"){}else if(mode==="keep"||mode==="trace")text+=m[0];
  else text+=(mode==="absolute"||mode==="column"?"$":"")+m[1]+(mode==="absolute"||mode==="row"?"$":"")+m[2];
  i+=m[0].length;
 }
 return {key:owner,refs:deps,formula:[item[0],item[1],text]};
}
function changeReferences(q){
 var mode=q.mode,edges=[],uses=dict(),pending=dict(),byID=dict(),queue=[],result=[],unknown=[];
 guard(["absolute","relative","row","column","keep","trace","replace"].indexOf(mode)>=0,"Choose absolute, relative, row or column");
 q.formulas.forEach(function(item){
  try{var node=parseLocal(item,q);byID[node.key]=node;}
  catch(err){
   if(mode!=="trace"&&mode!=="keep")throw err;
   unknown.push([item[0],item[1],(mode==="trace"?"Unknown: ":"")+err.message]);
  }
 });
 Object.keys(byID).forEach(function(key){
  var node=byID[key];
  pending[key]=0;
  node.refs.forEach(function(dep){
   if(dep in byID){
    if(!uses[dep])uses[dep]=[];
    uses[dep].push(key);
    pending[key]++;
   }
   edges.push([key,dep]);
  });
  if(!pending[key])queue.push(key);
 });
 // Topological order prevents transient cycles. Unresolved chains are never copied.
 for(var i=0;i<queue.length;i++){
  var key=queue[i];
  result.push(byID[key].formula);
  (uses[key]||[]).forEach(function(child){if(--pending[child]===0)queue.push(child);});
 }
 Object.keys(pending).forEach(function(key){
  if(pending[key])unknown.push([byID[key].formula[0],byID[key].formula[1],"Cycle or downstream dependency"]);
 });
 if(mode!=="keep"&&mode!=="trace")guard(!unknown.length,"Circular dependency");
 return {formulas:unknown.length?[]:result,unresolved:unknown,edges:mode==="trace"?edges:[]};
}
