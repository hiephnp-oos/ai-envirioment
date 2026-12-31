function sampleData(kind,seed){
 guard(typeof seed==="number"&&seed>0&&seed<2147483647&&seed===Math.floor(seed),T("Check design size and seed."));
 function random(){seed=seed*16807%2147483647;return seed/2147483647;}
 function normal(){return Math.sqrt(-2*Math.log(random()))*Math.cos(2*Math.PI*random());}
 function rnd(x){return Math.round(x*1000)/1000;}
 var a=[],i,j,k;
 switch(kind){
 case "xr":
  a.push(["X1","X2","X3","X4","X5"]);
  for(i=1;i<=30;i++){
   var row=[];for(j=0;j<5;j++)row.push(rnd(100+normal()+(i===24?5:0)));
   a.push(row);
  }
  break;
 case "imr":
  a.push(["Sequence","Measurement"]);
  for(i=1;i<=100;i++)a.push([i,i===100?112:rnd(100+normal())]);
  break;
 case "gage":
  for(i=1;i<=10;i++)for(j=1;j<=3;j++)for(k=1;k<=3;k++)a.push([i,String.fromCharCode(64+j),k,rnd(50+i*.5+(j-2)*.04+.06*normal())]);
  for(i=a.length-1;i>0;i--){j=Math.floor(random()*(i+1));var temp=a[i];a[i]=a[j];a[j]=temp;}
  a.unshift(["Part","Operator","Trial","Measurement"]);break;
 case "capability":
  a.push(["Sequence","Measurement","LSL","USL","Target"]);
  for(i=1;i<=125;i++)a.push([i,rnd(100+.95*normal()),96,104,100]);break;
 case "pareto":
  a.push(["Category","Count"]);
  ["Scratch","Burr","Dimension","Dent","Crack","Stain"].forEach(function(category,idx){a.push([category,Math.round((90+40*random())/(idx+1))]);});break;
 case "oee":
  a.push(["Planned","Down","Ideal","Total","Good"]);
  for(i=0;i<20;i++){var total=320+Math.floor(random()*50);a.push([480,20+Math.floor(random()*40),60,total,total-Math.floor(random()*18)]);}break;
 default:throw Error(T("Unsupported command."));
 }
 return {rows:a};
}
