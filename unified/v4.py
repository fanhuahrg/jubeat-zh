from index4 import *
white=(234,255,255)
cyan=(16,216,221)
def place(im,s,x,y,h,limit,weight=460,col=white,align='l',glow=None,stroke=None,target=None):
 m=typeset(s,h,weight,limit,target or round(h*len(s)*1.15));b=Image.new('L',im.size)
 if align=='c':x-=m.shape[1]//2
 if align=='r':x-=m.shape[1]
 y=round(y-h/2)
 assert x>=0 and x+m.shape[1]<=im.width and y>=0 and y+h<=im.height,(s,x,y,h)
 b.paste(Image.fromarray(np.uint8(m*255+.5)),(x,y))
 if stroke:
  clr,r=stroke
  halo=b.copy()
  for dx in range(-r,r+1):
   for dy in range(-r,r+1):
    if dx*dx+dy*dy<=r*r+.5:
     offset=Image.new('L',im.size);offset.paste(b,(dx,dy));halo=ImageChops.lighter(halo,offset)
  paint(im,halo.filter(ImageFilter.GaussianBlur(.52)),clr)
 if glow:
  clr,strength,r=glow
  paint(im,b.filter(ImageFilter.GaussianBlur(r)),clr,strength)
  paint(im,b.filter(ImageFilter.GaussianBlur(1)),clr,strength*.51)
 paint(im,b,col)
 return b
def simple(i,t,lines):
 w,h=t.size
 style=71 if i in (0,1,2,3,22,40,66,70,72,73,98,195,309) else 53 if i in (144,145,146,147,148,149,152,159) else 62 if i==155 else 61 if i==151 else 1
 m=mask(t,style)
 if i in (151,155):m=mask(t,61 if i==151 else 62)
 bb=bands(m)
 if len(bb)!=len(lines):raise ValueError((i,bb,lines))
 a=np.zeros_like(m)
 for j,((l,y,r,u),s) in enumerate(zip(bb,lines)):
  left=77<=i<=119 or i in (66,162,195,309) or 188<=i<=194
  ht=u-y
  if 77<=i<=119 and i!=98:ht=16
  if i in (27,74,132):ht=[24,16][j]
  if 144<=i<=147:ht=25
  if i==36 and j==0:ht=19
  if i in (28,29,75,76):ht=14
  if 181<=i<=187:ht=14
  if i==195:ht=11
  if i in (151,155):ht=12 if i==151 else 14
  if 199<=i<=205:ht=16
  weight=435 if i in (0,1,2,3,40,70,72,73,144,145,146,147,158,309) else 535 if 301<=i<=308 or i in (151,155,159) else 475
  x=40 if 77<=i<=119 and i!=98 else l
  cx=round((l+r)*.5)
  limit=w-x-4 if left else 2*min(w-cx,cx)-6
  if i==309:limit=99
  line=typeset(s,ht,weight,limit,r-l)
  if not left:x=cx-line.shape[1]//2
  if i==0:x=121-line.shape[1]
  if i==1:x=5
  if 144<=i<=147:
   line=typeset('人游玩。',25,430,212,158);x=53
  ty=round((y+u-ht)/2)
  if 144<=i<=147:ty=18
  a[ty:ty+ht,x:x+line.shape[1]]=line
 out=effect(t,m,a,style)
 if 144<=i<=147:
  out.paste(t.crop((0,0,50,h)),(0,0))
  for x in range(50,58):
   col=np.asarray(t)[:,49].copy();col[:,3]=np.uint8(col[:,3].astype(float)*(58-x)/9)
   out.alpha_composite(Image.fromarray(col[:,None,:]),(x,0))
 if i==151:out.putalpha(out.getchannel('A').point(lambda v:0 if v<6 else v))
 return out
def grad(a,x0,x1,y0,y1):
 # Linear interpolation of clean rows at top and bottom of a label.
 a[y0+1:y1,x0:x1]=np.rint(np.linspace(a[y0,x0:x1],a[y1,x0:x1],y1-y0+1)[1:-1])
def templ(i,t,lines):
 w,h=t.size;a=np.array(t);s=lines[0]
 if i in [13,14,15]:
  a[4:33,6:470]=[0,0,0,128];out=Image.fromarray(a)
  place(out,s,12,18,12,456,415,(255,255,255),stroke=((0,0,0),1));return out
 if i==24:
  out=t.copy();out.paste((0,0,0,0),(0,40,100,60))
  place(out,s,50,46,9,90,590,align='c',glow=(cyan,.7,1.5));return out
 if i==32:
  a[26:48,26:168]=[233,229,157,255];out=Image.fromarray(a);place(out,s,98,38,14,148,470,(20,62,89),'c');return out
 if i in (34,37,38,57,58,67,68,69,154) or 171<=i<=180:
  if i==34:
   grad(a,99,680,22,108);out=Image.fromarray(a)
   place(out,'本次特别开放',272,55,17,188,530,align='r',glow=(cyan,.7,2))
   place(out,'PREMIUM jbox！',287,52,25,510,530,glow=(cyan,.65,2))
   place(out,lines[1],384,85,14,676,530,align='c',glow=(cyan,.65,2));return out
  if i in (37,38):
   if i==37:grad(a,24,168,23,136)
   else:grad(a,31,170,26,101)
   out=Image.fromarray(a)
   for j,row in enumerate(lines):
    place(out,row,30 if i==37 else 39,(42+j*20) if i==37 else (37+j*18),11 if i==37 else 10,135 if i==37 else 125,570,(255,208,126) if i==38 and j==3 else white,glow=(cyan,.63,1.55))
   return out
  if i in (57,58):
   start=46 if i==57 else 43
   # Rebuild a smooth background from clean margins while keeping the header.
   grad(a,9,200,start-1,h-7)
   out=Image.fromarray(a)
   for j,row in enumerate(lines[1:]):place(out,row,13,(54 if i==57 else 50)+16*j,10,185,475)
   return out
  if i in (67,68):grad(a,22,167,90,137);x=32 if i==67 else 40;ys=99 if i==67 else 100;step=13;ht=11
  if i==69:
   a[3:33,36:545]=np.linspace(a[3:33,33],a[3:33,582],509,axis=1).round().astype('uint8');out=Image.fromarray(a)
   place(out,'要继续哪段对话？',46,17,18,223,460,glow=(cyan,1.3,4))
   place(out,'请选择一项，然后点击 NEXT 按键。',257,18,13,279,530,glow=(cyan,.95,3));return out
  if i==154:grad(a,7,149,39,121);x=20;ys=62;step=18;ht=14
  if 171<=i<=180:
   grad(a,3,168,38,137);x=19 if i<=175 else 31;step=16 if len(lines)==4 else 18;ys=86-(len(lines)-1)*step//2;ht=11
  out=Image.fromarray(a)
  for j,row in enumerate(lines):
   place(out,row,x,ys+j*step,ht,w-x-10,475,glow=(cyan,1.32 if i>=154 else .67,3.5 if i>=154 else 1.75))
  return out
 if i in (35,140,141,142,143):
  cut=50 if i==35 else 44
  out=t.copy();out.paste((0,0,0,0),(cut,0,w,h))
  for j,row in enumerate(lines):
   place(out,row,54 if i==35 else 48,22+j*16 if i==35 else 38,12,390 if i==35 else 406,475,glow=(cyan,.7 if i==35 else 1.25,1.8 if i==35 else 3.8))
  return out
 if i in (41,59,65,99,100,101,133,156,157):
  x,y,ht,lim,clr={41:(45,20,11,60,(255,208,126)),59:(130,30,11,209,white),65:(84,18,10,132,(202,254,255)),99:(59,14,14,64,white),100:(60,14,14,64,white),101:(60,14,13,64,white),133:(173,30,18,285,white),156:(80,26,16,85,white),157:(60,27,11,79,white)}[i]
  glow=None
  if i==41:
   a[13:27,17:75]=a[13:27,16:17];glow=((255,208,126),.5,1.5)
  elif i==59:a[23:37,39:236]=a[23:37,34:35]
  elif i==65:a[11:26,17:151]=[0,32,34,77]
  elif i in (99,100,101):
   a[6:23,27:92]=0
   if i==100:a[6:23,10:28]=np.asarray(original(ref[99]))[6:23,10:28]
   glow=(cyan,.79,1.76)
  elif i==133:a[19:41,25:322]=[0,30,38,255]
  elif i==156:a[15:36,45:115]=a[15:36,40:41];glow=((213,17,255),1.6,3)
  elif i==157:a[18:36,20:101]=[45,0,48,168];glow=((229,17,255),1.32,2)
  out=Image.fromarray(a);place(out,''.join(lines),x,y,ht,lim,565 if i!=133 else 420,clr,'c',glow)
  return out
 if i in (60,62):
  out=t.copy()
  if i==60:
   for x in range(139,w):
    a[:,x]=a[:,138];a[:,x,3]=a[:,138,3]*np.exp((138-x)/6)
   out=Image.fromarray(a);place(out,'玩法介绍',146,45,19,107,455,glow=(cyan,1.3,4))
  else:
   out.paste((0,0,0,0),(0,0,196,h));out.paste((0,0,0,0),(303,0,w,h))
   place(out,'和大家一起玩',186,36,19,176,450,align='r',glow=(cyan,1.3,4));place(out,'吧！',307,36,19,56,450,glow=(cyan,1.3,4))
  return out
 if i in (63,64):
  # Estimate the inner fill of the speech bubble, leaving its curved outline.
  yy,xx=np.indices(a.shape[:2]);rho=((xx-94.)/71)**2+((yy-36.)/22.5)**2
  area=(rho<.76)&(yy>=24)&(yy<=49)
  for y,x in zip(*np.where(area)):
   shade=np.array([75,14,63,77] if i==63 else [75,60,15,77],float)
   shade[:3]+=np.array([74,4,63] if i==63 else [74,61,3])*rho[y,x]
   shade[3]+=53*rho[y,x]**2
   a[y,x]=shade
  out=Image.fromarray(a)
  place(out,s,94,37,15,105,510,align='c',glow=((255,9,214) if i==63 else (255,201,12),1.5,2.6));return out
 if i in (134,135,167):
  out=Image.new('RGBA',t.size);col={134:(43,139,228),135:(211,18,41),167:(255,130,70)}[i]
  if i!=167:place(out,s,w//2,15,20 if i==134 else 19,w-14,585,(255,255,255),'c',stroke=(col,3))
  else:
   for c,x,y,d in zip(s,[37,63,88],[27,21,26],[16,0,-17]):
    part=Image.new('RGBA',(54,50));place(part,c,27,25,21,36,710,(255,255,255),'c',stroke=(col,5))
    out.alpha_composite(part.rotate(d,Image.Resampling.BICUBIC),(x-27,y-25))
  return out
 if i==136:
  a[3:33,37:542]=a[3:33,551:552];out=Image.fromarray(a)
  for j,row in enumerate(lines):place(out,row,290,10+16*j,12,529,495,(43,139,228),'c')
  return out
 if i in (150,153):
  out=t.copy();out.paste((0,0,0,0),(0,0,w,59))
  place(out,s,86,46,11,155,475,align='c',glow=(cyan,1.2,3))
  if i==150:
   a[98:]=a[98:,0:1];out.paste(Image.fromarray(a[98:]),(0,98));place(out,lines[2],86,111,13,150,465,align='c',glow=(cyan,1.15,3))
  else:
   grad(a,8,165,60,120);out.paste(Image.fromarray(a[61:121]),(0,61))
   for j,row in enumerate(lines[1:]):place(out,row,86,79+23*j,15,146,490,align='c',glow=(cyan,1.35,3.8))
  return out
 if i==163:
  out=Image.new('RGBA',t.size)
  for row,x,lim,col in [('▼在',9,34,white),('CATEGORY SELECT',48,157,(255,208,126)),('中点击',212,48,white),('「收藏乐曲」',264,105,(255,208,126)),('按键！',356,59,white)]:
   place(out,row,x,10,14,lim,500,col,glow=(cyan,.62,1.65) if col==white else None)
  return out
 if 181<=i<=187:
  for y in range(30):
   a[y]=a[30]
   a[y,:,3]=np.uint8(a[30,:,3].astype(float)*np.exp((y-30)/9))
  out=Image.fromarray(a)
  head=Image.new('RGBA',t.size);place(head,s,31,18,13,217,480,glow=(cyan,1.48,4))
  out.alpha_composite(head.crop((0,0,w,32)));return out
 if 196<=i<=198:
  a[8:42,163:614]=a[8:42,120:121]
  a[42:74,140:257]=a[42:74,120:121];a[42:74,293:590]=a[42:74,120:121]
  out=Image.fromarray(a);place(out,s,384,26,20,546,460,align='c',glow=(cyan,.7,1.75))
  place(out,'点击右下角的',251,56,14,115,450,align='r',glow=(cyan,.7,1.75));place(out,'即可进入选曲界面。',302,56,14,269,450,glow=(cyan,.7,1.75));return out
 if i>=316:
  ar=np.stack([np.asarray(original(ref[n])) for n in (316,317)])
  a[41:135,15:159]=ar.min(0)[41:135,15:159]
  for y in range(42,134):
   row=a[y,8:164];valid=row[:,1]<26
   xx=np.arange(len(row));coeff=np.polyfit(xx[valid],row[valid],3)
   a[y,11:161]=np.rint(np.stack([np.polyval(c,xx[3:153]) for c in coeff.T],axis=1).clip(0,255))
  out=Image.fromarray(a)
  for j,row in enumerate(lines):place(out,row,24 if i==316 else 30,(60 if i==316 else 66)+18*j,11,132,355,(254,182,168))
  return out
 return simple(i,t,lines)
def draw4(i):
 t=original(ref[i]);out=templ(i,t,tr[i][1].split('|'))
 # The alpha of the new glow must not bleed into the original icon or dynamic counter.
 box={24:(0,0,100,40),35:(0,0,50,60),60:(0,0,136,80),62:(198,0,302,72),69:(548,0,612,48),150:(0,59,172,98)}.get(i)
 if 140<=i<=143:box=(0,0,44,72)
 if box:out.paste(t.crop(box),box[:2])
 return out
def generate4():
 for i,(_,cn) in tr.items():
  k=ref[i];f=root/'zh'/k;f.parent.mkdir(exist_ok=True,parents=True)
  try:draw4(i).save(f)
  except Exception as e:raise RuntimeError(i) from e
if __name__=='__main__':generate4()


