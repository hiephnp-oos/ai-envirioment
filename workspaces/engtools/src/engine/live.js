// Fixed formula templates. Only checked integer sizes enter formula strings.
function liveSpec(n,count){
 guard(typeof n==="number"&&n===Math.floor(n)&&n>=1&&n<=10&&typeof count==="number"&&count===Math.floor(count)&&count>=2&&count<=100000,T("Check the subgroup size and row count."));
 var first=38,last=first+count-1,individual=n===1,lookup="MAX(2,$A$3)";
 var data="N5:INDEX(N5:W5,1,$A$3)",valid="COUNT("+data+")=$A$3";
 var formulas=[
  "=ROW()-37",
  individual?"=IF(ISNUMBER(N5),N5,NA())":"=IF("+valid+",AVERAGE("+data+"),NA())",
  "=$G$3","=C38-$D$3*G38/($AA$1*SQRT($A$3))","=C38+$D$3*G38/($AA$1*SQRT($A$3))",
  individual?'=IF(A38=1,"",ABS(B38-B37))':"=IF("+valid+",MAX("+data+")-MIN("+data+"),NA())",
  "=$J$3","=MAX(0,G38*(1-$D$3*$AA$2/$AA$1))","=G38*(1+$D$3*$AA$2/$AA$1)"
 ];
 function rule(value,center,low,high,start){
  var run="INDEX("+value+":"+value+",ROW()-8):"+value+"38";
  return '=IF(OR('+value+'38<'+low+'38,'+value+'38>'+high+'38),"R1",IF(A38<'+start+',"",IF(OR(MIN('+run+')>'+center+'38,MAX('+run+')<'+center+'38),"R2","")))';
 }
 formulas.push(rule("B","C","D","E",9),individual?'=IF(A38=1,"",'+rule("F","G","H","I",10).slice(1)+')':rule("F","G","H","I",9));
 return {formulas:formulas,center:"=AVERAGE(B38:B"+last+")",range:"=AVERAGE(F"+(individual?39:38)+":F"+last+")",
  d2:"=INDEX(AC1:AC9,"+lookup+"-1)",d3:"=INDEX(AD1:AD9,"+lookup+"-1)",constants:rangeD.slice(2),
  markX:'=IF(J38<>"",B38,NA())',markR:'=IF(K38<>"",F38,NA())'};
}
