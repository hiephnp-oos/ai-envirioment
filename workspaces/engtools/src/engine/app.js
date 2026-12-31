var defaults={decimal:".",thousands:"no",limit:"12",rules:"12",cpk:"1.33",ppk:"1.67",confidence:"0.95",alpha:"0.05",good:"10",conditional:"30",ndc:"5",bars:"10",parts:"10",operators:"3",trials:"3"};
var inspection={characteristicColumn:"",characteristic:"Inductance",id:"Part ID",lot:"Lot",measure:"Measurement",unit:"uH",unitColumn:"",machine:"",supplier:"",product:"",timestamp:"",poolLots:"no",poolMachines:"no",keys:"Part ID",trim:"",offset:"0"};
var processFields={type:"measurement",measure:"Measurement",characteristic:"Length",unit:"mm",unitColumn:"",groups:"",order:"",orderType:"sequence",tie:"",rowOrder:"no",subgroup:"",size:"Size",stage:"",chart:"auto",exclude:"",cause:"",freeze:"no",lsl:"",usl:"",target:"",study:"ongoing"};
var schema={settings:{},inspect:inspection,clean:{keys:"",trim:"",numeric:"",dates:""},combine:{aliases:"",recursive:"no"},combineOpen:{aliases:""},compare:{keys:"ID"},bom:{},merge:{keys:"ID"},stack:{keys:"ID",values:""},unstack:{keys:"ID",variable:"Variable",value:"Value"},split:{keys:"ID",files:"no"},fill:{},spc:processFields,update:processFields,capability:processFields,dashboard:processFields,design:{seed:"12345"},gage:{part:"Part",operator:"Operator",trial:"Trial",measure:"Measurement",tolerance:""},pareto:{category:"Category",count:"",groups:""},fish:{},tolerance:{unit:"mm"},convert:{measure:"Measurement",unit:"mm",unitColumn:"",to:"in"},spec:{measure:"Measurement",unit:"mm",unitColumn:"",lsl:"",usl:""},oee:{},workflow:{steps:"folder|combine|clean|preset|spc|capability|dashboard|pdf",preset:"Weekly",recursive:"no",aliases:"",trim:"",order:"Sequence",lsl:"",usl:"",subgroup:"",stage:"",study:"ongoing"}};
function copy(to,from){Object.keys(from).forEach(function(k){to[k]=from[k];});return to;}
function validate(mode,options,partial){
 guard(Object.prototype.hasOwnProperty.call(schema,mode),T("Unsupported command."));
 var allowed=copy(copy(dict(),schema[mode]),defaults),values=copy(dict(),allowed);
 guard(options&&Object.prototype.toString.call(options)==="[object Object]",T("Invalid settings"));
 Object.keys(options).forEach(function(k){
  var s=options[k];guard(k in allowed&&typeof s==="string"&&s.length<=512&&!/[\x00-\x1f\\/]/.test(s)&&!/^\s*[=+@]/.test(s),T("Invalid setting: ")+k);values[k]=s;
 });
 if(!partial)guard(Object.keys(options).length===Object.keys(allowed).length,T("Missing preset fields"));
 Object.keys(values).forEach(function(k){if(allowed[k]==="no")guard(/^(yes|no)$/.test(values[k]),k);});
 guard(/^[.,]$/.test(values.decimal)&&/^[1-8]+$/.test(values.rules),T("Check decimal mark and Nelson rule numbers."));
 ["limit","ndc","bars","parts","operators","trials"].forEach(function(k){guard(/^\d+$/.test(values[k])&&+values[k]>0&&+values[k]<100000,k);});
 ["confidence","alpha","good","conditional","cpk","ppk"].forEach(function(k){guard(/^\d+(\.\d+)?$/.test(values[k])&&+values[k]>0&&isFinite(+values[k]),k);});
 guard(+values.confidence>.5&&+values.confidence<1&&+values.alpha<1&&+values.good<+values.conditional&&+values.conditional<=100&&+values.bars>=2,T("Invalid thresholds."));
 if(values.offset!==undefined)guard(/^\d+$/.test(values.offset),T("Use a nonnegative chart offset"));
 if(values.type!==undefined)guard(/^(measurement|defectives|defects)$/.test(values.type)&&/^(sequence|timestamp)$/.test(values.orderType),T("Check data type and order."));
 if(values.study!==undefined)guard(/^(ongoing|preliminary)$/.test(values.study),T("Unknown study type"));
 if(mode==="settings")guard(+values.parts>=5&&+values.operators>=2&&+values.trials>=2&&values.parts*values.operators*values.trials<1048576,T("Require balanced crossed study, minimum 5 x 2 x 2."));
 if(mode==="workflow")guard(/^folder\|combine(\|clean)?\|preset(\|spc)?(\|capability)?(\|dashboard)?(\|pdf)?$/.test(values.steps)&&/^[\w -]{1,48}$/.test(values.preset),T("Unsupported workflow sequence or preset."));
 return values;
}
function readPreset(text){
 var p=JSON.parse(text);
 guard(p&&Object.keys(p).sort().join()==="mode,name,options,version"&&typeof p.name==="string"&&/^[\w -]{1,48}$/.test(p.name)&&typeof p.mode==="string",T("Invalid preset schema"));
 if(p.version===1){p.options=validate(p.mode,p.options,true);p.version=2;}
 guard(p.version===2,T("Unsupported preset version"));p.options=validate(p.mode,p.options,false);return p;
}
function configure(q){
 var mode=q.mode,base=copy(dict(),defaults),preset;
 if(q.settings){preset=readPreset(q.settings);guard(preset.mode==="settings",T("Invalid defaults"));copy(base,preset.options);}
 if(q.saved){preset=readPreset(q.saved);mode=preset.mode;copy(base,preset.options);}
 var config=validate(mode,base,true);
 if(q.headers&&!q.saved){
  if("order" in config&&mode!=="workflow"&&q.headers.indexOf("sequence")>=0)config.order="Sequence";
  if(mode==="pareto"&&q.headers.indexOf("count")>=0)config.count="Count";
  var fields={machine:"Machine",supplier:"Supplier",product:"Product",timestamp:"Timestamp",unitColumn:"Unit",characteristicColumn:"Characteristic"};
  Object.keys(fields).forEach(function(k){if(k in config&&q.headers.indexOf(norm(fields[k]))>=0)config[k]=fields[k];});
  if(config.groups!==undefined&&mode!=="pareto")config.groups=["Supplier","Product","Lot","Machine"].filter(function(k){return q.headers.indexOf(norm(k))>=0;}).join("|");
 }
 
 if(q.edit!==undefined){
  var edit=dict();q.edit.split(q.nativeForm?/[\r\n]+/:/ ; |[\r\n]+/).forEach(function(line){
   if(!line)return;var j=line.indexOf("="),k=line.slice(0,j);
   guard(j>0&&!(k in edit),T("Use one key=value per line."));edit[k]=line.slice(j+1);
  });
  // Only live form edits can inherit omitted options. Stored v2 presets stay strict.
  var live=!q.saved&&/^(spc|capability|dashboard|pareto|settings)$/.test(mode);
  if(live){
   guard(Object.keys(edit).length>0,T("Use one key=value per line."));
   Object.keys(edit).forEach(function(k){
    guard(!/[a-zA-Z]\w*=/.test(edit[k])||edit[k]===config[k]||(q.headers&&q.headers.indexOf(norm(edit[k]))>=0),T("Use one key=value per line."));
   });
  }
  config=validate(mode,live?copy(config,edit):edit,false);
 }
 // VBA-JSON expands each escaped LF to CRLF. Sending CRLF would add a second CR.
 var view=picker(mode,config);
 var direct=autoChart(q,config,view)&&!q.manual;
 return {direct:direct,primary:view.primary,more:view.more,mode:mode,options:config,edit:Object.keys(config).map(function(k){return k+"="+config[k];}).join(q.nativeForm?"\n":" ; \n")};
}
function workflow(files,saved){
 var wf=cfg,pr=readPreset(saved);guard(pr.mode==="inspect"&&pr.name===wf.preset,T("Choose a versioned inspection preset."));
 var a=combine(files);
 if(wf.steps.indexOf("clean")>=0){
  cfg=validate("clean",{trim:wf.trim,decimal:wf.decimal,thousands:wf.thousands},true);
  var before=reports.length;inspect(a,true);a=table(reports[before]);reports.splice(before,3);
  a.h.shift();a.r.forEach(function(r){r.shift();});a=table({rows:[a.h].concat(a.r)});
 }
 cfg=pr.options;var opts=cfg,valid=inspect(a,false);
 Object.keys(cfg).forEach(function(k){note("preset."+k,cfg[k]);});
 if(/spc|capability|dashboard/.test(wf.steps)){
  var ix=[opts.supplier,opts.product,!isYes(opts.poolLots)?opts.lot:"",!isYes(opts.poolMachines)?opts.machine:""].filter(Boolean);
  var auto={measure:opts.measure,unit:opts.unit,unitColumn:opts.unitColumn,characteristic:opts.characteristic,groups:ix.join("|"),order:wf.order,subgroup:wf.subgroup,stage:wf.stage,study:wf.study,lsl:wf.lsl,usl:wf.usl};
  Object.keys(defaults).forEach(function(k){auto[k]=opts[k];});
  cfg=validate("spc",auto,true);guard(valid.length,T("Resolve mixed units or missing measurements."));
  a.r=valid.map(function(v){v.data.id=v.row;v.data[a.c(opts.measure)]=v.v;return v.data;});
  control(a,wf.steps.indexOf("capability")>=0?"capability":"dashboard");
 }
 cfg=wf;
}
function isYes(x){return x==="yes";}
function run(q){
 reports=[];notes=[];promptText="";var mode=q.mode;
 cfg=validate(mode,q.options,true);
 var a=q.a?table(q.a):null,b=q.b?table(q.b):null;
 switch(mode){
 case "inspect":case "clean":inspect(a,mode==="clean");break;
 case "split":case "stack":case "unstack":reshape(a,mode);break;
 case "merge":case "compare":case "bom":join(a,b,mode,q);break;
 case "combine":case "combineOpen":combine(q.files);break;
 case "workflow":workflow(q.files,q.saved);break;
 case "fill":fill(a);break;
 case "spc":case "capability":case "dashboard":case "update":control(a,mode,b,q.history?table(q.history):null,mode==="capability"&&q.tablesOnly===true,q.quick===true&&mode==="capability");break;
 case "gage":gage(a,q.quick===true);break;
 case "design":design();break;
 case "pareto":pareto(a);break;
 case "fish":fish(a);break;
 default:engineering(a,mode);
 }
 if(q.linked===true)linkPanels();
 var info=sheet("Run Info","Parameter|Value");
 note("EngTools","1.0");note("Schema",2);note("Preset",q.name||"");note("Source",q.source||"");note("Time",new Date().toISOString());note("Command",mode);
 Object.keys(cfg).forEach(function(k){note(k,cfg[k]);});info.rows=info.rows.concat(notes);
 return {pages:chartPages(mode),preview:reviewText(mode),sheets:reports.map(function(p){return {name:p.name,count:p.rows.length,width:p.rows[0].length,charts:p.charts,file:p.file||"",fish:!!p.fish};})};
}
function block(q){
 function atom(x){
  if(x===undefined||x===null)return "";
  if(typeof x==="number"){guard(isFinite(x),T("Numeric overflow"));return "n"+x;}
  if(typeof x==="boolean")return x?"b1":"b0";
  if(x.date!==undefined){guard(typeof x.date==="number"&&isFinite(x.date),T("Invalid date"));return "d"+x.date;}
  var s=String(x.error||x);guard(s.length<=32767,T("Cell exceeds Excel text limit."));
  return "s"+s.replace(/%/g,"%25").replace(/\t/g,"%09").replace(/\r/g,"%0D").replace(/\n/g,"%0A");
 }
 return reports[q.sheet].rows.slice(q.start,q.start+2000).map(function(r){return r.map(atom).join("\t");}).join("\n");
}
function bridge(text){
 try{
  var q=JSON.parse(text);
  switch(q.op){
   case "feature":return JSON.stringify(feature(q));
   case "references":return JSON.stringify(changeReferences(q));
   case "sample":return JSON.stringify(sampleData(q.kind,q.seed));
   case "grid":return JSON.stringify(linkedGrid(q));
   case "live":return JSON.stringify(liveSpec(q.size,q.count));
   case "init":labels=q.labels;return "OK";
   case "smoke":cfg={decimal:",",thousands:"no"};var comma=number("1,5")===1.5;cfg.decimal=".";return comma&&number("1.5")===1.5&&number("1,234")===null&&parseCSV('a,"b,c"')[0][1]==="b,c"&&norm("A")==="a"?"OK":"FAIL";
   case "preset":return JSON.stringify(readPreset(q.text));
   case "config":return JSON.stringify(configure(q));
   case "block":return block(q);
   case "csv":
    // Keep literal backslashes intact. Unicode escapes avoid VBA-JSON expanding LF to CRLF.
    return JSON.stringify(encodeCSV(q.rows)).replace(/\\(\\|n)/g,function(m,c){return c==="n"?"\\u000a":m;});
   case "productivity":return JSON.stringify(etPlan(q));
   case "file":return JSON.stringify(readFileData(q));
   case "run":return JSON.stringify(run(q));
  }
  throw Error(T("Invalid operation"));
 }catch(e){return "!"+e.message;}
}
