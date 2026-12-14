from groups import *
from PIL import ImageChops
v3={}
for line in (root/'v3.tsv').read_text(encoding='utf8').splitlines():
 code,ja,cn=line.split('\t')
 v3[code]=(ja,cn)
for n in range(15,21):
 label='TARGET MUSIC ('+('PICK UP' if n<18 else 'COMMON')+')'
 num=str((n%3+1)*10)
 v3['S'+str(n)]=(label+'対象入り '+num+'曲達成！|あそべる楽曲が増えました！',label+' 已收录 '+num+' 首！|新增了可游玩的乐曲！')
def path(code):
 return {'M':keys,'H':hi,'S':sm}[code[0]][int(code[1:])]
def layer(size,s,h,cx,cy,limit,w=490,target=None):
 m=typeset(s,h,w,limit,target or round(h*len(s)*1.14));x=round(cx-m.shape[1]/2);y=round(cy-h/2)
 assert x>=0 and y>=0 and x+m.shape[1]<=size[0] and y+h<=size[1],(s,x,y,m.shape)
 b=Image.new('L',size);b.paste(Image.fromarray(np.uint8(m*255+.5)),(x,y));return b
def paint(im,b,col=(255,255,255),opacity=1):
 fg=Image.new('RGBA',im.size,col);fg.putalpha(b.point(lambda a:a*opacity));im.alpha_composite(fg)
def light(im,b,colour=(25,252,255),strength=.65,radius=1.65):
 paint(im,b.filter(ImageFilter.GaussianBlur(radius)),colour,strength);paint(im,b)
def bar(im,s):
 a=Image.new('RGBA',im.size,'black');b=layer(im.size,s,12,72,10,132,485,104)
 paint(a,b);return a
def flat(im,code,lines):
 n=int(code[1:]); W,H=im.size
 if code=='M253':
  im2=Image.new('RGBA',im.size);b=layer(im.size,lines[0],12,23,16,41,670);light(im2,b,(0,235,103),1.6,2.1);return im2
 ink=mask(im,71 if code=='M255' else 1);bb=bands(ink)
 assert len(lines)==len(bb),(code,bb)
 new=np.zeros_like(ink)
 for j,((l,t,r,u),s) in enumerate(zip(bb,lines)):
  wt=465;h=u-t
  if code.startswith('S') and n<=20:
   h=20
   if j==0 and n>=15:
    b=layer(im.size,s.split(' 已')[0]+' 已收录',13,166,19,240,430,225)
    b=ImageChops.lighter(b,layer(im.size,s.split('已收录 ')[1],18,316,17,82,470))
    new+=np.asarray(b)/255;continue
  if code.startswith('M') and n in (219,220,223,224,226,227,242):wt=555;h=14
  if code.startswith('S') and n>=43:wt=550
  if code=='M203' and j<2:continue
  start=code in ('S43','S44','S45','S46','M255')
  limit=W-l-4 if start else min(W-6,2*min((l+r)//2,W-(l+r)//2)-4)
  m=typeset(s,h,wt,limit,r-l);x=l if start else round((l+r-m.shape[1])/2);y=round((t+u-h)/2);new[y:y+h,x:x+m.shape[1]]=m
 out=effect(im,ink,new,1)
 if code=='M203':out.paste(im.crop((0,0,W,70)),(0,0))
 return out
def panel(im,n,lines):
 a=np.array(im);b=Image.new('RGBA',im.size)
 if n in [30,31,40,41]:
  a[95:]=a[95:,0:1];b=Image.fromarray(a)
  for j,s in enumerate(lines):
   m=layer(im.size,s,15,80,112+22*j,128,530,88)
   paint(b,m.filter(ImageFilter.GaussianBlur(2)),(0,0,0),.7);paint(b,m)
  return b
 if n in [36,37]:b.paste(im.crop((0,25,120,46)),(0,25))
 for (l,t,r,u),s in zip(bands(a[:,:,3]/255),lines,strict=True):
  m=layer(im.size,s,u-t,(l+r)/2,(t+u)/2,109,635 if n>=35 else 510,r-l)
  sh=m.filter(ImageFilter.GaussianBlur(4 if n!=25 else 7))
  if n in [36,37]:sh.paste(0,(0,25,120,46))
  paint(b,sh,(0,0,0),.3 if n>30 else .58)
  col=np.array(im);col[:,:,:3]=np.max(a[:,:,:3].astype(float)*a[:,:,3:]/255,axis=1,keepdims=True);col[:,:,3]=np.asarray(m)
  b.alpha_composite(Image.fromarray(col))
 return b
@lru_cache(None)
def frame():
 arr=np.stack([np.asarray(original(keys[i])) for i in range(142,200) if original(keys[i]).size==(196,192)])
 return np.take_along_axis(arr,arr[:,:,:,3].argmin(0)[None,:,:,None],axis=0)[0]
def boxed(im,code,lines):
 n=int(code[1:]);a=np.array(im);w,h=im.size
 if 190<=n<=199:
  a[48:130,36:160]=frame()[48:130,36:160]
  b=Image.fromarray(a)
  for j,s in enumerate(lines):
   ht=16 if n==190 else 17
   light(b,layer(im.size,s,ht,98,89+(j-(len(lines)-1)/2)*23,109,460,95))
  return b
 if n==250:
  a[:13,6:48]=a[:13,2:3];b=Image.fromarray(a);paint(b,layer(im.size,'长按',11,27,6.5,34,530),(0,0,0));return b
 if n in (138,139,140,141):
  top=a[49,22:137].astype(float);bot=a[110,22:137].astype(float)
  for y in range(50,110):a[y,22:137]=np.rint(top+(bot-top)*(y-49)/61)
  b=Image.fromarray(a)
  for j,s in enumerate(lines):light(b,layer(im.size,s,12,78,65+14*j,108,530),strength=.91)
  return b
 if n==114:
  a[121:146,50:150]=a[121:146,48:49];b=Image.fromarray(a);light(b,layer(im.size,lines[0],11,100,134,106,520));return b
 if n==47:
  a[10:76,200:590]=a[10:76,90:91];b=Image.fromarray(a)
  for j,s in enumerate(lines):light(b,layer(im.size,s,21 if j==0 else 17,390,30+29*j,450,545))
  return b
 a[9:65,14:150]=a[9:65,12:13];b=Image.fromarray(a)
 for j,s in enumerate(lines):
  m=typeset(s,11,520,123,115);x=21 if n==248 else 80-m.shape[1]//2
  ink=Image.new('L',im.size);ink.paste(Image.fromarray(np.uint8(m*255)),(x,[14,31,47][j] if n==248 else [19,39][j]));light(b,ink)
 return b
def button(im,n,lines):
 a=np.asarray(im);W,H=im.size
 ys=[100] if len(lines)==1 else [90,111]
 if n==79:ys=[90,110]
 if n==81:ys=[78,99,122]
 if 100<=n<=104:ys=[77]
 if 106<=n<=109:ys=[64]
 if n in (47,84,86,88,105):ys=ys[1:];lines=lines[1:]
 m=np.zeros((H,W),bool);b=Image.new('L',im.size)
 for j,(s,y) in enumerate(zip(lines,ys,strict=True)):
  h=16 if j==0 else 12
  if y==111 and n!=79:h=12
  if n==79:h=16
  if n==81:h=[13,16,12][j]
  if 100<=n<=104:h=12
  if n==105:h=11
  x=100 if not 100<=n<=104 else 62
  ht=10 if h>=15 else 8
  m[y-ht:y+ht+1,37:163]=True
  if n==105:m[:104]=False
  b=ImageChops.lighter(b,layer(im.size,s,h,x,y,121 if x==100 else 48,465,104 if h>=15 else 60))
 white=(a[:,:,:3].min(2)>194)&(a[:,:,3]>214)&m
 hole=Image.fromarray(np.uint8(white)*255).filter(ImageFilter.MaxFilter(9))
 hole=np.array(hole)>0
 hole[:,:36]=False;hole[:,164:]=False
 if n in (47,84,86,88):hole[:101]=False
 if n==105:hole[:104]=False
 if n in (106,107,108,109):hole[76:]=False
 y,x=np.where(hole)
 v=a.astype(float);v[hole]=0
 # Interpolate from unprinted adjacent pixels, then relax only in the label region.
 for xx in set(x):
  ok=np.where(~hole[:,xx])[0];bad=np.where(hole[:,xx])[0]
  for c in range(4):v[bad,xx,c]=np.interp(bad,ok,a[ok,xx,c])
 for _ in range(100):
  v[y,x]=(v[y-1,x]+v[y+1,x]+v[y,x-1]+v[y,x+1])*.25
 if 100<=n<=104:
  v[66:88,36:85]=np.asarray(original(keys[99]))[66:88,36:85]
 if n==71:
  for yy in range(77,123):
   if yy in range(97,103):v[yy,64:136]=a[yy,54]
   else:
    v[yy,64:97]=a[yy,57];v[yy,97:103]=a[yy,47];v[yy,103:136]=a[yy,143]
 if n in (73,79):
  # Restore the fine globe lines across the previous label.
  for yy in range(77,124):
   for xx in range(46,154):
    if n==73 and not hole[yy,xx]:continue
    dx=xx-(100 if n==73 else 97);dy=yy-(99.5 if n==73 else 95.5)
    d=min(abs((dx*dx+dy*dy)**.5-49.5),abs(dx),abs(((dx*1.87)**2+dy*dy)**.5-49.5)*.6,abs(dy) if abs(dx)<49 else 100,abs((dx*dx+(dy*1.89)**2)**.5-49.5)*.6)
    v[yy,xx]=a[yy,44]+np.array([0,29,32,12])*max(0,min(1,1.45-d))
 out=Image.fromarray(np.uint8(np.rint(v)))
 color=tuple(int(t) for t in a[0,0,:3]);color=tuple(255 if t>200 else max(0,t-86) for t in color)
 paint(out,b.filter(ImageFilter.GaussianBlur(2.5)),color,.78);paint(out,b)
 if n in (47,84,86,88,105):out.paste(im.crop((0,0,200,104 if n==105 else 101)),(0,0))
 if 106<=n<=109:out.paste(im.crop((0,76,200,200)),(0,76))
 return out
def custom(im,n,lines):
 a=np.array(im)
 if n==115:
  for y in range(10,25):
   side=a[y,15].copy()
   side[0]=max(0,int(side[2])-39);side[1]=int(side[2])-8
   a[y,15:65]=side
  out=Image.fromarray(a)
  m=layer(im.size,lines[0],11,40,17.5,52,630)
  paint(out,m.filter(ImageFilter.GaussianBlur(1.15)),(134,233,50),.67);paint(out,m,(224,255,117))
 if n==208:
  a[:,0:89]=0;a[9:23,96:130]=[0,0,0,255]
  out=Image.fromarray(a)
  for x,w,s in zip([54,115],[54,32],lines):paint(out,layer(im.size,s,9,x,15.5,w,570),(255,248,239))
 if n==251:
  a[32:75,24:136]=a[32:75,20:21]
  out=Image.fromarray(a)
  for j,s in enumerate(lines):paint(out,layer(im.size,s,12,80,48+16*j,102,610))
 if n in (252,254):
  a[23:110,14:116]=a[23:110,12:13]
  out=Image.fromarray(a)
  for j,s in enumerate(lines):
   if j<2:
    b=layer(im.size,s,13,65,35+j*16,94,610)
    paint(out,b.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.5)))
    paint(out,b,(26,26,26))
   else:paint(out,layer(im.size,s,10,65,(76 if n==252 else 81)+(j-2)*13,98,575))
 if n==256:
  # Recreate the gradient only inside the caption area. Keep the chevron.
  for y in range(38,125):
   for x in range(29,157):
    w=(y-37)/88
    base=a[37,x]*(1-w)+a[124,x]*w
    if x<36:base=base*(x-29)/7+a[y,x].astype(float)*(36-x)/7
    a[y,x]=np.uint8(base+.5)
  out=Image.fromarray(a)
  for j,s in enumerate(lines):
   m=layer(im.size,s,15 if j!=1 else 14,89,60+20*j,110,485)
   paint(out,m.filter(ImageFilter.GaussianBlur(4.5)),(0,195,198),1.35)
   light(out,m,(0,201,211),1.2,1.45)
 return out

def generate(code):
 im=original(path(code));n=int(code[1:]);lines=v3[code][1].split('|')
 if code[0]=='H':return bar(im,lines[0])
 if code[0]=='S':
  if 25<=n<=41:return panel(im,n,lines)
  if n==47:return boxed(im,code,lines)
  return flat(im,code,lines)
 if n in (115,208,251,252,254,256):return custom(im,n,lines)
 if n<114:return button(im,n,lines)
 if n<200 or n in (248,249,250):return boxed(im,code,lines)
 return flat(im,code,lines)
def photo(codes,title,cols=4,step=205):
 y=0;pics=[]
 for start in range(0,len(codes),cols):
  line=codes[start:start+cols];hh=max(original(path(c)).height for c in line)
  for j,c in enumerate(line):
   im=original(path(c));cn=Image.open(root/'zh'/path(c))
   pics.append((j*(step*2+40),y,c,im,cn))
  y+=hh+5
 out=Image.new('RGB',(cols*(step*2+40),y),'#242a34')
 for x,y,c,im,cn in pics:
  ImageDraw.Draw(out).text((x,y),c,'#eed278')
  out.paste(im,(x+35,y),im);out.paste(cn,(x+35+step,y),cn)
 out.save(root/(title+'.png'))
if __name__=='__main__':
 for c in v3:
  f=root/'zh'/path(c);f.parent.mkdir(exist_ok=True,parents=True);generate(c).save(f)
 photo([c for c in v3 if c.startswith('H')],'v3hi',3,150)
 photo([c for c in v3 if c.startswith('M') and int(c[1:])<114],'v3buttons',3,202)
 photo([c for c in v3 if c.startswith('M') and int(c[1:])>=114],'v3menu',3,202)
 photo([c for c in v3 if c.startswith('S') and int(c[1:])<25],'v3reward',1,440)
 photo([c for c in v3 if c.startswith('S') and 25<=int(c[1:])<43],'v3panel',3,165)
 photo([c for c in v3 if c.startswith('S') and 43<=int(c[1:])<=47],'v3tips',1,770)


