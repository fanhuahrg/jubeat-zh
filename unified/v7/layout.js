async ({n,src,prev,cn,donor})=>{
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
 if(shine){if(opts.fog)cast(shine,r*3.4,3,.83);cast(shine,r*2,0,.75);cast(shine,r,0,.84);cast(shine,r*.52,0,.58)}
 g.drawImage(c.canvas,-tw/2,-th/2,tw,th);g.restore();
}
let lines=cn.split('|');

const clamp=v=>Math.min(1,Math.max(0,v)),smooth=v=>clamp(v)**2*(3-2*clamp(v));
let ref;
if(donor){
 const other=await load(donor),buf=canvas(W,H);buf.drawImage(other,0,0);
 const rd=buf.getImageData(0,0,W,H).data;ref=(x,y)=>rd.slice((y*W+x)*4,(y*W+x)*4+4)
}
switch(n){
case 326:case 397:
 // Same roundel and same glow falloff as the short caption at row 330.
 patch(78,0,222,80,(x,y)=>{
  const w=smooth((x-78)/5),p=ref(x,y);
  return mix(pix(x,y),[...p.slice(0,3),p[3]*(1-smooth((x-96)/9))],w)
 });
 label(cn,169,39.5,15,160,{ls:1.15,r:7.8,fog:true,shade:['#11babe9b',13,6]});
 break;
case 595:
 // Preserve the native bubble contour. Reconstruct the inner shade by distance to it.
 patch(30,30,71,21,(x,y)=>{
  let r=Math.hypot((x-65)/46,(y-40)/13.4),edge=smooth((r-.70)/.25);
  return mix([32,115+10*r,120+10*r,51+26*r*r],pix(x,y),edge)
 });
 label(cn,65,40,12.5,56,{r:4,ls:1.05,color:'#f6f4fa'});
 break;
case 602:
 // Extend the logo halo from the last clean columns. Keep the wordmark intact.
 patch(0,0,W,H,(x,y)=>{
  if(x>=196&&x<=302)return pix(x,y);
  const p=pix(x<196?196:302,y),d=x<196?196-x:x-302;
  return [p[0],p[1],p[2],p[3]*Math.exp(-d*.17)]
 });
 label('和大家一起玩',102,37,22.5,170,{ls:3.0,r:7.3,skew:-.11,fog:true});
 label('吧！',332,37,22.5,53,{ls:2,r:7.3,skew:-.11,fog:true});break;
case 1460:
 g.clearRect(0,43,120,29);
 label('设置',60,53.5,18.8,86,{weight:650,ls:2.6,color:['#202020','#626262'],shine:false,shade:['#0006',2,1]});break;
case 2218:
 // Other genre uses exactly this globe. Centre repair uses its clear equator and axis.
 patch(0,0,W,H,(x,y)=>{
  if(x<77||x>123||y<88||y>112)return ref(x,y);
  let q=ref(69,y);
  if(x>=99&&x<=101){
   let v=mix(ref(x,87),ref(x,113),(y-87)/26);
   q=mix(q,v,.9)
  }
  return q
 });
 lines.forEach((t,i)=>label(t,100,90+21*i,17.5,90,{weight:500,ls:2,shine:false,shade:['#ba2834',4,1]}));break;
case 2222:
 // Use unprinted parts from both instances of the same grey gradient.
 patch(0,0,W,H,(x,y)=>{
  if(y<88||y>111)return ref(x,y);
  if(x<=58||x>=143)return pix(x,y);
  const q=mix(ref(x,87),ref(x,112),(y-87)/25);
  const fidelity=mix(pix(56,y),pix(144,y),(x-56)/88);
  return mix(q,fidelity,.12)
 });
 label(cn,100,100,17.8,114,{ls:1.2,shine:false,shade:['#335d6877',2,1]});break;
case 3277:case 3375:case 3467:{
 // Preserve the arrow. Recreate the sloping glass gradient, including its translucent shadow.
 const short=n===3467, top=short?57:11, bottom=short?100:104;
 patch(22,Math.max(0,top-12),138,Math.min(H,bottom+16)-Math.max(0,top-12),(x,y)=>{
  let q=pix(x,y),f=smooth((x-(short?29:24))/(short?11:10));
  if(y<top||y>bottom+1){
   let a0=pix(134,y)[3],a1=pix(150,y)[3];
   return mix(q,[0,0,0,Math.max(0,(y<top?Math.min(a0,a1):a1))],f*(1-smooth((x-144)/11)))
  }
  const v=clamp((y-top-1)/(bottom-top-1)),u=clamp((x+v*37)/121);
  let px=mix([139,173,183,147],[108,152,164,116],u);
  px=mix(px,[px[0]-24,px[1]-18,px[2]-16,px[3]-17],v);
  if(y===top)px=mix([200,216,221,189],[195,212,218,171],u);
  if(y===bottom+1)px=mix([44,59,63,182],[27,43,48,169],u);
  return mix(q,px,f*(1-smooth((x-142)/14)))
 });
 if(short){
  label(lines[0],37,70.5,13,107,{align:'left',r:5.6,ls:1.2,fog:true});
  label(lines[1],37,89.5,13.5,108,{align:'left',r:5.6,ls:1,fog:true})
 }else{
  lines.forEach((t,i)=>label(t,36,40+18.2*i,14.2,109,{align:'left',r:5.6,ls:.72,fog:true,shade:['#06243184',7,5]}))
 }
 break}
case 3207:case 3305:
 // Keep the actual arrow from the source including its glow, soften the text removal above it.
 patch(8,31,184,68,(x,y)=>{
  const p=pix(x,y),w=smooth((x-8)/10)*smooth((192-x)/10);
  const background=y<39?[0,0,0,0]:pix(12,y);
  const arrow=smooth((y-84)/10)*smooth((39-Math.abs(x-100))/16);
  return mix(p,background,w*(1-Math.max(arrow,smooth((y-94)/5))))
 });
 label(lines[0],100,55,13.4,169,{r:5.2,ls:.26,fog:true});
 label(lines[1],100,73.5,13.45,151,{r:5.2,ls:.48,fog:true});break;
case 3254:case 3352:
 keep();
 // The bottom of the handset display is blank above the gold hinge.
 for(let y=34;y<=35;y++)copy(b,76,33,10,1,76,y);
 flat(76,36,10,1,[171,140,87,202]);
 break;
case 2812:case 2814:case 2815:
 keep();flat(42,309,684,46,[255,255,255,255]);
 label(lines.find(l=>l.includes('贴图汉化')),384,334,21,696,{color:'#802858',weight:700,shine:false,ls:.6});break;
default:throw Error('No layout for '+n)
}
let dst=g.getImageData(0,0,W,H);
for(let y=0;y<H;y++)for(let x=0;x<W;x++){
 let i=(y*W+x)*4+3;
 if((x===0||y===0||x===W-1||y===H-1)&&source[i]<128)dst.data[i]=Math.min(source[i],dst.data[i]);
}
g.putImageData(dst,0,0);
return g.canvas.toDataURL().split(',')[1]
}
