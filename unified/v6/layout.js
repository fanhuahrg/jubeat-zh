async ({n,src,prev,cn,credits})=>{
const load=async url=>{let i=new Image();i.src=url;await i.decode();return i};
const a=await load(src),b=await load(prev),W=a.width,H=a.height;
const canvas=(w,h)=>{let t=document.createElement('canvas');t.width=w;t.height=h;return t.getContext('2d',{willReadFrequently:true})}
const g=canvas(W,H);g.drawImage(a,0,0);const source=g.getImageData(0,0,W,H).data
const pix=(x,y)=>source.slice((y*W+x)*4,(y*W+x)*4+4),mix=(a,b,f)=>Array.from(a,(v,i)=>v*(1-f)+b[i]*f);
function patch(x,y,w,h,get){
 let d=g.getImageData(x,y,w,h);
 for(let j=0;j<h;j++)for(let i=0;i<w;i++)d.data.set(get(x+i,y+j,i/w,j/h),4*(j*w+i));
 g.putImageData(d,x,y)
}
const flat=(x,y,w,h,c)=>patch(x,y,w,h,()=>c);
const horiz=(x,y,w,h,l=x-1,r=x+w)=>patch(x,y,w,h,(X,Y,f)=>mix(pix(l,Y),pix(r,Y),f));
const vert=(x,y,w,h,t=y-1,u=y+h)=>patch(x,y,w,h,(X,Y,f,v)=>mix(pix(X,t),pix(X,u),v));
function copy(img,sx,sy,w,h,x=sx,y=sy){g.clearRect(x,y,w,h);g.drawImage(img,sx,sy,w,h,x,y,w,h)}
function keep(){copy(b,0,0,W,H)}
function blank(){g.clearRect(0,0,W,H)}
function glow(x,y,w,h,color,r,op=1){
 g.save();g.shadowColor=color;g.shadowBlur=r;g.shadowOffsetX=W*2;
 g.globalAlpha=op;g.fillStyle=color;g.fillRect(x-W*2,y,w,h);g.restore()
}
const aqua='#16faff',white='#fffafa';
function label(text,x,y,size,max,opts={}){
 const {align='center',color=white,shine=aqua,r=size*.3,weight=500,ls=.06*size,stroke=0,outline='#57343c',shade=false,rot=0,skew=0}=opts;
 let S=4,tw=Math.ceil(max+size*3+8),th=Math.ceil(size*4+18),c=canvas(tw*S,th*S);
 c.scale(S,S);c.font=weight+' '+size+'px "Microsoft YaHei","Microsoft YaHei UI",sans-serif';c.textBaseline='alphabetic';
 c.letterSpacing=ls+'px';let m=c.measureText(text);let w=Math.min(m.width,max);
 c.translate(tw/2,th/2);c.transform(1,0,skew,1,0,0);c.lineJoin='round';
 let xx=-w/2+ls*.35, yy=(m.actualBoundingBoxAscent-m.actualBoundingBoxDescent)/2;
 if(stroke){c.lineWidth=stroke;c.strokeStyle=outline;c.strokeText(text,xx,yy,w)}
 let fill=color;
 if(Array.isArray(color)){fill=c.createLinearGradient(0,-size/2,0,size/2);fill.addColorStop(0,color[0]);fill.addColorStop(1,color[1])}
 c.fillStyle=fill;c.fillText(text,xx,yy,w);
 g.save();g.translate(x+(align==='left'?w/2:align==='right'?-w/2:0),y);g.rotate(rot);
 g.imageSmoothingQuality='high';
 function cast(col,blur,dy=0,alpha=1){g.save();g.shadowColor=col;g.shadowBlur=blur;g.shadowOffsetY=dy;g.shadowOffsetX=2000;g.globalAlpha=alpha;g.rotate(-rot);g.translate(-2000,0);g.rotate(rot);g.drawImage(c.canvas,-tw/2,-th/2,tw,th);g.restore()}
 if(shade)cast(shade[0],shade[1],shade[2],shade[3]??1);
 if(shine){cast(shine,r*2,0,.75);cast(shine,r,0,.84);cast(shine,r*.52,0,.58)}
 g.drawImage(c.canvas,-tw/2,-th/2,tw,th);g.restore();
}
let lines=cn.split('|');
function item(){switch(n){
case 203:
 patch(0,40,100,20,(x,y)=>[25,252,255,Math.min(90,pix(x,39)[3])*Math.exp(-(y-39)/2.4)]);
 label(cn,50,46,10,85,{r:3,weight:600,ls:1.4});break;
case 264:case 1880:case 3081:
 blank();label('元',12,12,14,17,{shine:'#28f578',r:4,weight:650});break;
case 275:
 patch(5,60,138,25,(x,y,u,v)=>mix(pix(x,60-Math.round((y-60)*.66)),pix(x,85),v**5));
 label('六出花',74,72,16,125,{shine:'#27d5ec',ls:5,r:4});break;
case 326:case 330:case 334:case 397:case 401:case 405:{
 const x=[334,405].includes(n)?110:[330,401].includes(n)?108:84;
 g.clearRect(x,0,W-x,H);
 if(x===108)patch(100,0,35,80,(X,Y)=>pix(133-X,Y));else patch(x,0,46,80,(X,Y)=>pix(2*(x===110?93:66)-X,Y));
 label(cn,x===110?178:168,40,15,x===110?121:161,{r:8,ls:1.1});
 break}
case 382:
 keep();horiz(198,265,376,35,193,576);
 copy(a,207,266,34,29,264,266);
 label('请点击 NEXT 按键。',304,280,20,226,{align:'left',ls:1.2,r:4});break;
case 384:
 keep();horiz(264,74,400,41,255,677);
 label(lines[0],427,94,26,361,{weight:700,r:5});break;
case 385:
 horiz(80,22,607,85,69,687);
 label('本次特别开放',196,53,19,145,{align:'left',r:4});
 label('PREMIUM jbox！',343,53,26,228,{align:'left',r:4});
 label(lines[1],384,85,15,590,{ls:1.15,r:3});break;
case 390:
 horiz(31,26,141,78,29,173);
 lines.forEach((s,i)=>label(s,39,37.5+i*18,11,125,{align:'left',shine:i===3?'#efa654':'#19dde4',color:i===3?'#ffce82':white,r:2.4}));break;
case 398:
 horiz(95,12,580,36);
 label(cn,384,30,16,608,{color:'#fffde1',shine:false,ls:1.3,shade:['#001b3b',1,1]});break;
case 436:
 patch(104,174,293,49,(x,y,u,v)=>mix(pix(x,172),[38,30,0,255],Math.min(1,v*3)));
 label('恭喜！',255,207,24,167,{shine:'#ffad22',ls:5,weight:650,r:9});break;
case 595:
 patch(35,33,60,16,(x,y)=>[28,146,151,56+Math.abs(41-y)*3]);
 label(cn,65,41,12.5,58,{r:4,ls:1});break;
case 602:
 blank();copy(a,196,0,107,72);patch(181,0,15,72,(x,y,u)=>[23,217,224,pix(196,y)[3]*u]);patch(303,0,15,72,(x,y,u)=>[23,217,224,pix(302,y)[3]*(1-u)]);
 label('和大家一起玩',101,37,22,167,{ls:3,skew:-.1,r:6});
 label('吧！',333,37,22,49,{skew:-.1,r:6});break;
case 704:
 vert(3,50,174,85,49,135);
 label(cn,90,91,18,146,{ls:4,r:9,shade:['#19ffffab',12,11]});break;
case 709:
 g.clearRect(0,0,W,25);g.clearRect(0,40,W,24);
 label(lines[0],75,12,10,125,{ls:3.5,weight:600,r:2});label(lines[1],75,52,10,125,{ls:3.5,weight:600,r:2});break;
case 721:case 1345:case 1479:
 blank();label(cn,W/2,H/2,n===1479?41:45,W-54,{ls:11,r:15,weight:500,shade:['#0fecefa0',14,17]});break;
case 722:
 horiz(40,3,500,30,34,548);
 label('要继续哪段对话？',52,16,18,214,{align:'left',r:7,shade:['#00323f',4,3]});
 label('请选择一项，然后点击 NEXT 按键。',234,17,14,300,{align:'left',r:6,shade:['#00323f',4,3]});break;
case 858:case 898:case 1048:{
 const h=n===858?50:n===898?29:40;
 patch(300-Math.floor(h/2),58,h,13,(x,y,u)=>mix(pix(299-Math.floor(h/2),y),pix(301+Math.floor(h/2),y),u));
 label(cn,300,64,9.5,h-2,{weight:600,ls:1,r:3.2});break}
case 1415:case 1416:case 1417:{
 let left=n===1416?33:27;
 patch(left,5,92-left,19,(x,y)=>[180,243,255,Math.round(3+70*Math.pow(Math.abs((y-14)/10),3))]);
 label(cn.replace('|',''),(left+91)/2,14,13.5,89-left,{weight:650,ls:.8,r:3.5});break}
case 1442:case 1445:case 1463:
 blank();label(cn,cn.includes('！')?64:60,H/2,n===1463?23:19,103,{weight:650,ls:3,color:['#f0f0f0','#ffffff'],shine:'#66ebf8',r:4,shade:['#000b',4,2]});break;
case 1453:case 1454:case 1455:case 1460:
 if(n===1460)g.clearRect(0,36,120,36);else blank();
 label(cn,60,n===1460?54:18,18,102,{weight:700,ls:3,shine:false,color:['#ffffff','#dbedf3'],stroke:2,outline:'#293943',shade:['#0009',3,2]});break;
case 1510:case 1511:case 1512:case 1513:
 g.clearRect(44,0,736,72);
 label(cn,49,35,15.2,543,{align:'left',r:5.7,ls:1.35});break;
case 1529:
 patch(19,18,83,18,(x,y)=>[60,0,68,168+Math.pow(Math.abs(y-26)/10,2)*15]);label(cn,60,26,12,77,{weight:600,r:4,shine:'#fd40ff'});break;
case 1534:
 horiz(283,10,196,44,282,479);
 label(cn,382,39,21,167,{ls:4,r:7});break;
case 1643:{
 const basic=[255,0,0,128],hot='#ff741e',p='#eb517f';
 flat(5,15,69,19,[255,110,25,255]);flat(5,37,84,15,basic);flat(101,7,55,18,basic);
 flat(136,64,17,13,basic);flat(30,88,100,26,basic);flat(9,124,138,19,basic);
 const L=(t,x,y,s,w,color)=>label(t,x,y,s,w,{color,shine:false,ls:.35,weight:650});
 L('PJ 对战',39,24,12,61,'#922226');L('下个奖励',43,44,11,70,p);L('获得点赞',126,17,10,51,p);
 L('赞',146,71,8,13,p);L('道具',81,101,20,68,'#ff364c44');L('距领取还差',33,134,8.4,48,hot);L('赞',111,134,9,17,hot);break}
case 1668:
 blank();[...'点赞！'].forEach((c,i)=>label(c,[33,67,105][i],[28,20,31][i],23,28,{weight:700,stroke:9,outline:'#ff8d53',shine:false,rot:[-.29,-.04,.29][i]}));break;
case 1736:case 1737:case 1738:
 horiz(97,7,590,66,94,689);
 label(lines[0],384,26,21,645,{r:4,ls:1.5});
 label('点击右下角的',334,55,15,118,{align:'right',ls:1.25,r:3});
 copy(a,256,41,36,30,337,41);
 label('即可进入选曲界面。',379,55,15,169,{align:'left',ls:1.25,r:3});break;
case 2132:
 flat(3,2,138,17,pix(1,9));label(cn,72,10,13,131,{weight:550,ls:1.8,shine:false});break;
case 2186:{
 horiz(58,71,85,58,53,148);
 for(let i=0;i<10;i++)for(let j=0;j<8;j++){
 let x=52+i*10,y=73+10*j;
 if(y>=132||x>=142||y<130-i*10)continue;
 g.fillStyle='rgba(255,255,255,.135)';g.fillRect(x,y,8,8)}
 label(cn,100,100,18,114,{weight:600,shine:false,shade:['#bf1678',4,2],ls:1.3});break}
case 2218:
 horiz(43,74,114,53,42,158);
 g.save();g.beginPath();g.rect(43,74,114,53);g.clip();g.strokeStyle='#ffefde40';g.lineWidth=1.45;
 for(let [w,h] of [[49,49],[25,49],[49,25]]){g.beginPath();g.ellipse(100,100,w,h,0,0,2*Math.PI);g.stroke()}
 g.beginPath();g.moveTo(51,100);g.lineTo(149,100);g.moveTo(100,51);g.lineTo(100,149);g.stroke();g.restore();
 lines.forEach((t,i)=>label(t,100,90+i*21,17,103,{weight:600,shine:false,shade:['#9a313b',4,1]}));break;
case 2222:
 patch(49,60,101,84,(x,y,t)=>mix(pix(47,y),pix(152,y),t));
 label(cn,100,101,17,98,{shine:false,shade:['#3a5a6a',3,2],ls:1.5});break;
case 2239:case 2240:case 2241:case 2242:case 2243:
 patch(36,68,44,25,(x,y)=>pix(199-x,y));
 label(cn,39,77,12.2,48,{align:'left',weight:600,shine:false,shade:['#337138',2,1]});break;
case 2246:case 2247:case 2248:
 keep();vert(49,124,103,24,123,149);
 label('排行榜',100,136,15.5,88,{ls:2.5,weight:600,shine:false,shade:['#1a97ae',3,1]});
 if(n===2248){horiz(46,51,109,24);label('点赞数',100,63,16.8,95,{ls:2,r:3})}
 break;
case 2348:
 blank();lines.forEach((t,i)=>label(t,i?63:60,12+16*i,12.7,110,{ls:1.25,r:3.5}));break;
case 2444:
 keep();copy(a,244,87,451,60);horiz(248,96,432,50,241,687);
 label('长按',315,108,14.5,31,{align:'left',color:'#ffcc76',shine:'#ecad59',r:3});
 label('右上角带有标记的分类按键，',348,108,15,298,{align:'left',r:3});
 label('即可查看该分类中已通关的谱面数量。',315,130,15,346,{align:'left',r:3});break;
case 2529:
 blank();lines.forEach((t,i)=>label(t,5,i?50.5:6.5,9,71,{align:'left',weight:650,ls:1.6,r:2.1}));break;
case 2688:
 patch(0,0,W,33,(x,y)=>[31,251,255,pix(x,33)[3]*Math.pow(y/33,3)]);label(cn,150,20,15,254,{skew:-.14,ls:1,r:4.5});break;
case 2700:
 flat(41,117,119,41,[0,30,38,255]);lines.forEach((t,i)=>label(t,i?103:100,129+i*18,13.5,111,{r:3}));break;
case 2812:case 2814:case 2815:
 keep();
 copy(b,0,105,W,259,0,20);g.fillStyle='white';g.fillRect(0,279,W,193);
 g.fillStyle='#9d8e9b';g.fillRect(91,303,586,1);
 credits.forEach((t,i)=>label(t,384,[334,367,398,430][i],i===0?21:17.3,696,{color:i?'#28202a':'#802858',weight:i?500:700,shine:false,ls:.6}));break;
case 3207:case 3305:case 3208:case 3306:{
 let arrow=H===160;
 horiz(9,arrow?39:12,182,arrow?52:53,9,190);
 if(arrow)patch(63,82,75,10,(x,y,u,v)=>mix([0,30,38,255],pix(x,92),Math.pow(v,3)*Math.max(0,1-Math.pow((x-100)/37,4))));
 g.save();g.beginPath();g.rect(0,arrow?40:14,200,arrow?78:50);g.clip();
 lines.forEach((t,i)=>label(t,100,(arrow?54:30)+i*18,13.1,171,{r:6,ls:.4}));break}
case 3254:case 3352:
 patch(23,22,75,31,(x,y)=>{
 let q=pix(x,y);if((x>=73&&y>=37&&x<86)||(x>=67&&y>49&&x<81))return q;
 if(x>=76&&x<86&&y<=37){if(y>=34||y<=23)return q;return x<78||x>=84?[179,149,95,206]:[0,0,0,128]}
 if(x>=64&&y>42&&q[0]>q[2]+18)return q;
 return [0,0,0,128]});
 label('换手机前',48,31,10.4,46,{weight:650,r:3,ls:.5});
 label('请记下！',49,45,12.3,46,{weight:650,r:3,ls:.4});break;
case 3277:case 3375:
 patch(30,18,116,78,(x,y,u,v)=>mix(mix(pix(6,y),pix(151,y),.19+u*.74),mix(pix(x,17),pix(x,96),v),.7));
 lines.forEach((t,i)=>label(t,37,40+i*18,14,104,{align:'left',r:6,shade:['#092a3a',5,4]}));break;
case 3467:
 horiz(33,59,111,40,4,154);
 lines.forEach((t,i)=>label(t,39,71+i*18,13,103,{align:'left',r:5,ls:.84}));break;
case 3470:
 patch(6,66,148,64,(x,y,t)=>mix(pix(3,y),pix(156,y),Math.min(1,t*1.5)));
 label(lines[0],80,83,14,130,{r:5,ls:1.4});
 label(lines[1],83,107,14.5,135,{shine:'#00e644',r:6,ls:.62});break;
case 3580:
 horiz(39,31,281,36,32,332);
 horiz(57,67,269,25,58,332);
 label(lines[0],178,50,23,286,{color:'#ffd284',shine:'#ffa831',r:5,skew:-.16});
 label(lines[1],62,78,12.2,264,{align:'left',r:4.5,skew:-.1,ls:.6});break;
default:
 if(n<572||n>581)throw Error(n);
 patch(170,195,331,113,(x,y)=>[...pix(350,130).slice(0,3),Math.round(pix(x,188)[3]+(pix(x,318)[3]-pix(x,188)[3])*(y-188)/130)]);
 const fill=['#effdce','#effdce','#baffd2','#eafffb','#daf1ff','#e3dbff','#f1d5ff','#ffdffa','#ffca68','#ffffba'][n-572];
 const shine=['#91e000','#91e000','#54ea6f','#33f8f4','#56aaff','#9163ff','#da7aff','#ff6bdf','#ff8d00','#fff419'][n-572];
 label(lines[0],201,216,19,190,{align:'left',color:fill,shine,ls:1.7,r:6,shade:['#000c',5,6]});
 label(lines[1],201,258,42,254,{align:'left',weight:700,color:fill,shine,ls:4,r:9,shade:['#000e',5,11]})
}}
item();
let dst=g.getImageData(0,0,W,H);
for(let y=0;y<H;y++)for(let x=0;x<W;x++){
 let i=(y*W+x)*4+3;
 if((x===0||y===0||x===W-1||y===H-1)&&source[i]<128)dst.data[i]=Math.min(source[i],dst.data[i]);
}
g.putImageData(dst,0,0);
return g.canvas.toDataURL().split(',')[1]
}
