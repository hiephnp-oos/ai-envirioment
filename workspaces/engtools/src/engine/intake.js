// Restricted read-only OPC intake. No Office activation, file extraction or relationship fetching.
function unpack(base64){
 var abc="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/",buf=[],acc=0,bits=0;
 base64.replace(/\s/g,"").split("").forEach(function(c){if(c==="=")return;var k=abc.indexOf(c);guard(k>=0,"base64");acc=acc*64+k;bits+=6;if(bits>=8){bits-=8;buf.push(acc>>bits);acc&=(1<<bits)-1;}});
 return buf;
}
function inflate(bytes,limit){
 var pos=0,out=[],last,kind,lit,dist;
 function get(n){
  guard(pos+n<=bytes.length*8,"deflate EOF");
  var i=pos>>3,v=(bytes[i]|bytes[i+1]<<8|bytes[i+2]<<16)>>(pos%8);pos+=n;return v&((1<<n)-1);
 }
 function tree(lengths){
  var code=0,map=[],b;
  for(b=1;b<=15;b++){
   map[b]=dict();lengths.forEach(function(len,i){if(len===b)map[b][code++]=i;});code*=2;
  }
  return function(){var v=0;for(var n=1;n<=15;n++){v=2*v+get(1);if(v in map[n])return map[n][v];}throw Error("Huffman");};
 }
 do{
  last=get(1);kind=get(2);guard(kind!==3,"block");
  if(!kind){
   pos=(pos+7)&~7;var size=get(16);guard((size^get(16))===65535&&out.length+size<=limit,"stored");
   while(size--)out.push(get(8));continue;
  }
  var lengths=[],i;
  if(kind===1){
   for(i=0;i<288;i++)lengths.push(i<144?8:i<256?9:i<280?7:8);
   lit=tree(lengths);dist=tree(Array.apply(null,Array(32)).map(function(){return 5;}));
  }else{
   var nl=get(5)+257,nd=get(5)+1,nc=get(4)+4,code=[],order=[16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15];
   for(i=0;i<nc;i++)code[order[i]]=get(3);
   var read=tree(code);
   while(lengths.length<nl+nd){
    var t=read();if(t<16)lengths.push(t);
    else{var repeat=t===16?3+get(2):t===17?3+get(3):11+get(7),v=t===16?lengths[lengths.length-1]:0;while(repeat--)lengths.push(v);}
   }
   lit=tree(lengths.slice(0,nl));dist=tree(lengths.slice(nl));
  }
  while(true){
   var sym=lit();if(sym===256)break;
   guard(out.length<limit&&sym<=285,"inflate limit");
   if(sym<256)out.push(sym);
   else{
    var ix=sym-257,len=[3,4,5,6,7,8,9,10,11,13,15,17,19,23,27,31,35,43,51,59,67,83,99,115,131,163,195,227,258][ix]+get(ix===28?0:Math.max(0,(ix>>2)-1));
    var d=dist(),extra=Math.max(0,(d>>1)-1),back=d<4?d+1:((2+d%2)<<extra)+1+get(extra);
    guard(back<=out.length&&d<30&&out.length+len<=limit,"distance");
    while(len--)out.push(out[out.length-back]);
   }
  }
 }while(!last);
 return out;
}
function utf(bytes){
 var s="",parts=[];
 for(var j=0;j<bytes.length;j+=8192)parts.push(String.fromCharCode.apply(null,bytes.slice(j,j+8192)));
 s=parts.join("");return decodeURIComponent(escape(s)).replace(/^\uFEFF/,"");
}
function archive(s){
 guard(s.length<=23000000,"Input limit");
 var b=unpack(s),parts=dict(),total=0;
 function u(i){return b[i]+256*b[i+1];}
 function l(i){return u(i)+65536*u(i+2);}
 var end=b.length-22;guard(l(end)===0x06054b50,"ZIP");
 var ptr=l(end+16),directory=ptr,seen=dict();
 guard(u(end+10)<=4096&&ptr+l(end+12)===end,"Directory size");
 for(var j=0;j<u(end+10);j++){
  guard(l(ptr)===0x02014b50&&!(u(ptr+8)&1),"directory");
  var n=u(ptr+28),name=utf(b.slice(ptr+46,ptr+46+n)),local=l(ptr+42),method=u(ptr+10),size=l(ptr+24);
  guard(!(name in parts)&&!/(macrosheet|intlmacro|\.\.\/)/i.test(name)&&l(local)===0x04034b50,"unsafe OPC");
  guard(!(name.toLowerCase() in seen)&&n<=1024&&local<directory&&u(local+8)===method&&[0,8].indexOf(method)>=0,"Invalid or duplicate part");
  seen[name.toLowerCase()]=true;
  guard(utf(b.slice(local+30,local+30+u(local+26)))===name,"Part mismatch");
  total+=size;guard(total<64000000&&size<24000000,"size");
  var start=local+30+u(local+26)+u(local+28);
  guard(start+l(ptr+20)<=directory,"Truncated part");
  parts[name]=[start,l(ptr+20),method,size,l(ptr+16)];ptr+=46+n+u(ptr+30)+u(ptr+32);
 }
 guard(ptr===end,"Incomplete directory");
 return function(name){
  guard(name in parts,"missing "+name);
  var p=parts[name],raw=b.slice(p[0],p[0]+p[1]),a=p[2]===8?inflate(raw,p[3]):raw;
  var crc=-1;for(var i=0;i<a.length;i++){crc^=a[i];for(var k=0;k<8;k++)crc=crc&1?(crc>>>1)^0xedb88320:crc>>>1;}
  guard(a.length===p[3]&&((~crc)>>>0)===p[4],"CRC");
  var xml=utf(a);guard(!/<!DOCTYPE|<!ENTITY|macrosheet|intlmacro/i.test(xml),"unsafe XML");return xml;
 };
}
function readFileData(q){
 if(q.csv!==undefined)return {rows:parseCSV(q.csv)};
 var read=archive(q.data),types=read("[Content_Types].xml"),wb=read("xl/workbook.xml"),rels=read("xl/_rels/workbook.xml.rels");
 guard(/spreadsheetml|macroEnabled/.test(types)&&/worksheet/.test(rels)&&/workbook/.test(wb),"OPC");
 function decode(s){return s.replace(/&(#x[\da-f]+|#\d+|amp|lt|gt|quot|apos);/gi,function(_,v){
  if(v[0]!=="#")return {amp:"&",lt:"<",gt:">",apos:"'",quot:'"'}[v];
  var x=v[1]==="x"?parseInt(v.slice(2),16):+v.slice(1);return x<=65535?String.fromCharCode(x):String.fromCharCode(55296+((x-65536)>>10),56320+(x&1023));
 });}
 function texts(s){var x="";s.replace(/<t(?:\s[^>]*)?>([\s\S]*?)<\/t>/g,function(_,v){x+=decode(v);});return x;}
 var strings=[],rows=[],width=0,dateStyles=[],custom=dict();
 if(types.indexOf("styles")>=0){
  var styles=read("xl/styles.xml"),xf=/<cellXfs[^>]*>([\s\S]*?)<\/cellXfs>/.exec(styles);
  styles.replace(/<numFmt\s([^>]*)>/g,function(_,attrs){
   var id=/numFmtId="(\d+)"/.exec(attrs),code=/formatCode="([^"]*)"/.exec(attrs);
   if(id&&code&&/[ymdhs]/i.test(code[1].replace(/&quot;.*?&quot;/g,"")))custom[id[1]]=true;
  });
  if(xf)xf[1].replace(/<xf\b([^>]*)>/g,function(_,attrs){var id=/numFmtId="(\d+)"/.exec(attrs),k=id?+id[1]:0;dateStyles.push(!!custom[k]||k>=14&&k<=22||k>=45&&k<=47);});
 }
 if(types.indexOf("sharedStrings")>=0)read("xl/sharedStrings.xml").replace(/<si>([\s\S]*?)<\/si>/g,function(_,s){guard(strings.length<2000000,"Shared string limit");strings.push(texts(s));});
 // Worksheet order comes from workbook.xml. Refuse external or ambiguous targets.
 function attr(tag,name){var m=new RegExp('(?:^|\\s)'+name+'="([^"]*)"').exec(tag);return m?m[1]:"";}
 var sheets=wb.match(/<sheet\s[^>]*>/g)||[],first=sheets.filter(function(tag){return !attr(tag,"state")||attr(tag,"state")==="visible";})[0];
 var rid=first&&attr(first,"r:id"),links=(rels.match(/<Relationship\s[^>]*>/g)||[]).filter(function(tag){return attr(tag,"Id")===rid;});
 guard(rid&&links.length===1&&/\/worksheet$/.test(attr(links[0],"Type"))&&attr(links[0],"TargetMode")!=="External","worksheet relationship");
 var target=attr(links[0],"Target").replace(/^\/xl\//,"");
 guard(/^worksheets\/[a-zA-Z0-9_-]+\.xml$/.test(target),"worksheet target");
 var xml=read("xl/"+target);
 guard(/<sheetData[ >]/.test(xml),"worksheet");
 xml.replace(/<c\b([^>]*?)(?:\/>|>([\s\S]*?)<\/c>)/g,function(_,attrs,body){
  if(!body)return;
  var ref=/\br="([A-Z]+)(\d+)"/.exec(attrs),type=/\bt="(\w+)"/.exec(attrs),v=/<v>([\s\S]*?)<\/v>/.exec(body);
  guard(ref&&body.indexOf("<f")<0,"only literal cells");
  var j=0;ref[1].split("").forEach(function(c){j=j*26+c.charCodeAt(0)-64;});
  var i=+ref[2];guard(i>=1&&i<=200000&&j<=512&&Math.max(rows.length,i)*Math.max(width,j)<=2000000,"dimensions");width=Math.max(width,j);
  if(!rows[i-1])rows[i-1]=[];
  type=type?type[1]:"n";v=v?decode(v[1]):null;
  var style=/\bs="(\d+)"/.exec(attrs);
  rows[i-1][j-1]=style&&dateStyles[+style[1]]&&type==="n"&&v!==null?{date:+v+(/date1904="(1|true)"/.test(wb)?1462:0)}:type==="inlineStr"?texts(body):type==="s"?strings[+v]:type==="b"?v==="1":type==="e"?{error:v}:type==="n"&&v!==null?+v:v;
 });
 guard(rows.length*width<=2000000,"dimensions");
 for(var i=0;i<rows.length;i++){if(!rows[i])rows[i]=[];rows[i].length=width;}
 return {rows:rows,epoch:/date1904="(1|true)"/.test(wb)};
}
