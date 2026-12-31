// Original EngTools Ribbon geometry. Node + sharp are only needed to redraw PNGs.
// Keep pictograms optically aligned within a 28px live area on a 32px canvas.
const sharp = require('sharp'), path = require('path'), fs = require('fs')
const root = path.join(__dirname,'../src/ribbon/icons')
fs.mkdirSync(root,{recursive:true})
const ink='#547994', teal='#008679', jade='#0B9A7F', blue='#2875C9', indigo='#6057B9',
 orange='#C96B1D', red='#C34451', white='#FFFFFF', sky='#D9ECFF', mint='#CDF4E7',
 lilac='#E9E5FF', sand='#FFE6B9', ice='#EEF5FC', rose='#FFE1E4'
const rect=(x,y,w,h,f,r=2,s='none',sw=1.8)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" stroke="${s}" stroke-width="${sw}"/>`
const dot=(x,y,r,f,s='none',w=1.8)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" stroke="${s}" stroke-width="${w}"/>`
const line=(d,s=ink,w=2,f='none')=>`<path d="${d}" stroke="${s}" fill="${f}" stroke-width="${w}"/>`
const solid=(d,c)=>line(d,'none',0,c)
const group=(glyph,trans)=>`<g transform="${trans}">${glyph}</g>`
const tick=(x,y,c=white)=>line(`M${x} ${y}l3.7 3.8 7.7-8`,c,2.7)
const tooth=Array.from({length:8},(_,i)=>group(rect(13,2,6,6,ink,1.4),`rotate(${i*45} 16 16)`)).join('')
const gear=tooth+dot(16,16,11,ink)+dot(16,16,8.7,sky)+dot(16,16,4.6,white,ink,2)
const grid=rect(2,5,28,23,ice,3,blue)+line('M3 12H29 M3 20H29 M12 12V27 M21 12V27',blue,1.6)+rect(2,4,28,8,blue,2.5)+rect(3,9,26,3,blue,0)+rect(13,13,7,6,'#95C6F9',0)
const chart=rect(3,19,6,10,teal,1.3)+rect(13,14,6,15,teal,1.3)+rect(23,9,6,20,teal,1.3)+line('M3 13L12 6L18 9L28 2',ink,2.2)
const icons={
 menuRun:dot(16,16,14,teal)+line('M13 9.7L23 16L13 22.3Z',white,2.2,white),
 menuData:grid,
 menuAnalysis:rect(3,20,6,9,'#73BFBA',1.3)+rect(13,15,6,14,teal,1.3)+rect(23,11,6,18,blue,1.3)+line('M3 14L12 7L18 10L28 3M22 3H28V8',ink,2.25),
 menuQuality:line('M16 2.5Q22 6 28 6.5V14Q28 24 16 30Q4 24 4 14V6.5Q10 6 16 2.5Z',teal,2,mint)+line('M10 15L14.2 19.3L22.5 10.9',teal,3),
 menuEngineering:gear.replace(sky,sand).replace(white,orange),
 menuTemplates:rect(7,3,22,23,lilac,2.5,indigo)+rect(3,7,22,22,white,2.5,indigo)+rect(6,10.5,16,4,indigo,1)+rect(6,17,5,9,'#A69AEE',1)+line('M14 18H21 M14 22H21 M14 26H18',indigo,1.7),
 menuTools:line('M4 7H28 M4 16H28 M4 25H28',ink,2.4)+dot(11,7,3.8,sky,blue,2.2)+dot(22,16,3.8,mint,teal,2.2)+dot(13,25,3.8,sky,blue,2.2)
}
const plus=line('M16 9V23M9 16H23',white,3)
const badge=(glyph,color=teal)=>dot(23,23,8.8,color,white,1.5)+group(glyph,'translate(12 12) scale(.69)')
const arrow=line('M7 16H25M17 8L25 16L17 24',white,3)
const play=solid('M11 6L26 16L11 26Z',white)
const paper=(color=blue,bg=sky)=>line('M6 3H19L26 10V29H6Z',color,2.4,bg)+line('M19 3V10H26M11 15H20M11 20H18',color,2.2)
const folder=line('M3 8Q3 6 5 6H13L16 10H27Q29 10 29 12V26H3Z',orange,2.4,sand)+line('M3 14H29',orange,2)
const rows=(color=blue)=>rect(3,4,26,24,white,3,color,2.5)+line('M4 12H28M4 20H28M13 5V27',color,2.3)
const gauge=line('M4 24A13 13 0 1 1 28 24Z',ink,2.7,sky)+line('M16 20L23 10',blue,3)+dot(16,20,3.6,blue)
const shield=icons.menuQuality
const risk=line('M16 3L30 28H2Z',orange,2.4,sand)+line('M16 12V19',ink,3)+dot(16,24,1.6,ink)
const clip=rect(5,5,22,24,ice,2,ink,2.5)+rect(10,2,12,7,teal,2)+tick(10,18,teal)
const stacks=line('M2 10L16 3L30 10L16 17Z',indigo,2.4,lilac)+line('M3 17L16 23L29 17M3 23L16 29L29 23',indigo,2.5)
const lens=dot(13,13,9,sky,ink,3)+line('M20 20L28 28',ink,4)
const refresh=line('M26 13A11 11 0 1 0 26 21 M26 4V13H17',blue,3.4)
const arrows=line('M3 10H28L22 4M29 22H4L10 28',teal,3)
const bones=line('M3 16H28M6 6L13 16L6 26M16 6L23 16L16 26',ink,2.6)+dot(27,16,4,teal)
const question=dot(16,16,13,blue)+line('M11 12C11 4 24 6 21 13C20 16 16 15 16 19',white,2.8)+dot(16,24,1.7,white)
const split=line('M3 16H10L19 7H28M22 2L28 7L22 12 M10 16L19 25H28M22 20L28 25L22 30',blue,2.6)
const bookmark=line('M7 4H25V29L16 23L7 29Z',indigo,2.6,lilac)
const down=group(arrow,'rotate(90 16 16)')
const bolt=solid('M18 1L4 18H14L12 31L28 12H18Z',orange)
const cells=rect(3,3,11,15,blue)+rect(18,3,11,8,teal)+rect(3,21,11,8,teal)+rect(18,14,11,15,indigo)
const cycle=line('M7 8H23V24H7Z',ink,2.5)+dot(7,8,5,blue)+dot(23,8,5,teal)+dot(23,24,5,blue)+dot(7,24,5,teal)
const box=line('M3 9L16 3L29 9V23L16 29L3 23Z',orange,2.3,sand)+line('M3 9L16 15L29 9M16 15V29M10 6L23 12',orange,2)
Object.assign(icons,{
 newrun:dot(16,16,14,teal)+play,save:bookmark,preset:bookmark+badge(play),
 clean:line('M26 3L15 15M4 24L12 12L22 22L17 29H4Z',ink,2.6,sand)+line('M8 28L12 23',orange,2.6),
 combine:folder+badge(plus),combineOpen:rows()+badge(plus),split,compare:arrows,
 merge:line('M4 5L14 16H28M4 27L14 16M22 10L28 16L22 22',teal,3),
 stack:stacks,unstack:stacks+badge(arrow,blue),fill:rows(teal)+badge(down),
 rangePdf:rows(red)+badge(arrow,red),rangeCsv:rows(teal)+badge(arrow),
 pdf:paper(red,rose)+badge(down,red),csv:paper(teal,mint)+badge(down),
 spc:line('M3 5H29M3 27H29',red,2)+line('M2 19L10 11L17 20L24 9L30 15',blue,2.8)+dot(17,20,3,blue),
 update:refresh,capability:line('M2 26C11 26 9 6 16 6S21 26 30 26',teal,3)+line('M5 4V28M27 4V28',ink,2),
 samples:rect(3,3,26,26,indigo,6)+[[10,10],[22,10],[16,16],[10,22],[22,22]].map(([x,y])=>dot(x,y,2.4,white)).join(""),dashboard:cells,design:cycle,gage:gauge,pareto:rect(3,10,7,19,blue)+rect(13,17,7,12,blue)+rect(23,22,6,7,blue)+line('M5 19L16 8L28 4',orange,3),
 T17:question,T18:bones,fish:bones+badge(arrow),T19:paper(indigo,lilac)+badge(tick(10,16)),T20:shield+badge(plus),
 bom:box+badge(arrow,blue),tolerance:line('M3 9H29V23H3Z',ink,2.4,sand)+line('M9 10V16M16 10V19M23 10V16',ink,2.5),
 convert:arrows+dot(6,10,3,blue),spec:clip,oee:gauge+badge(plus,orange),
 T01:box,T02:lens+tick(7,13,teal),T03:paper(red,rose)+badge(line('M10 10L22 22M10 22L22 10',white,3),red),
 T04:line('M3 5H29V23H16L9 29V23H3Z',blue,2.6,sky)+line('M9 12H23M9 17H18',blue,2.5),
 T05:gauge,T06:chart,T07:paper(orange,sand)+badge(arrow,orange),T08:clip+badge(plus,blue),
 T09:paper(),T10:rect(3,6,26,22,lilac,2.5,indigo,2.4)+line('M3 13H29M10 3V9M22 3V9M9 19H13M15 23H22',indigo,2.8),
 T11:folder+badge(tick(10,16)),T12:risk,T13:icons.menuTools,T14:bolt,T15:paper()+badge(play),T16:rows()+badge(tick(10,16)),
 workflow:cycle+badge(play),settings:gear,help:question
})
Object.assign(icons,{
 findTools:lens,center:line('M16 8Q10 3 2 6V26Q10 23 16 28Q22 23 30 26V6Q22 3 16 8Z M16 8V28',teal,2.4,mint),
 favorites:line('M16 2L20 12L30 13L22 20L24 30L16 24L7 30L9 20L2 13L12 12Z',orange,2,sand),
 recent:dot(16,16,13,ice,ink,2.5)+line('M16 7V16L23 20',teal,3),
 groupA:rows(teal),groupB:folder,groupC:clip,groupD:chart,groupE:gauge,groupF:line('M3 4V22H10V12M4 8H28M23 4V22H17V12',teal,3),
 groupG:line('M2 25C13 25 10 6 16 6S19 25 30 25 M3 28H29',blue,2.5),groupH:shield,groupI:cycle
})
Object.assign(icons,{
 menuFiles:stacks,menuExport:paper()+badge(arrow),menuTools:question,
 goC01:rows()+badge(bolt,orange),goC05:risk,goC10:arrows,
 goD01:line('M26 5H6L17 16L6 27H26',teal,3),
 goD04:solid('M2 28V21H8V11H14V4H20V14H26V23H30V28Z',blue),
 goD07:[[5,24],[10,15],[15,20],[20,8],[26,12]].map(([x,y])=>dot(x,y,3,teal)).join(''),
 goG03:dot(11,16,9,sky,blue)+dot(21,16,9,'none',teal,3),
 goG10:line('M6 6V23M16 9V28M26 2V18',ink,2)+rect(2,10,8,9,teal)+rect(12,13,8,11,blue)+rect(22,5,8,9,teal),
 goG13:line('M3 28L29 4',blue,3)+dot(6,17,3,teal)+dot(20,20,3,teal)+dot(19,6,3,teal)
})
async function main(){
 const xml=fs.readFileSync(path.join(root,'../customUI14.xml'),'utf8')
 const large=new Set(Array.from(xml.matchAll(/<(?:button|menu) id="(\w+)"[^>]*size="large"/g), m=>m[1]))
 for(const [id,body] of Object.entries(icons)){
  if(!xml.includes('id="'+id+'"'))continue
  const px=large.has(id)?32:16
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 32 32" stroke-linejoin="round" stroke-linecap="round">${body}</svg>`
  await sharp(Buffer.from(svg)).resize(px,px).png().toFile(path.join(root,id+'.png'))
 }
 console.log('Ribbon icons refreshed')
}
main().catch(e=>{console.error(e);process.exitCode=1})
