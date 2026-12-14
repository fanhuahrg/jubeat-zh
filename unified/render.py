from design import *
from PIL import ImageFilter
from pathlib import Path
from functools import lru_cache
root=Path('unified')
texts=[s.split('\t') for s in (root/'text.tsv').read_text(encoding='utf8').splitlines()]
assert len(texts)==len(rows)
extras={}
paths=json.load(open(root/'next.json'))
for line in (root/'more.tsv').read_text(encoding='utf8').splitlines():
 n,ja,zh=line.split('\t')
 extras[len(rows)]=int(n)
 rows.append([paths[int(n)]])
 texts.append((ja,zh))
def difficulty(i,im):
 n=extras[i]
 col=[(101,255,177),(255,241,134),(244,170,255)][n//2]
 a=np.array(im)
 y=32-n%2
 # Preserve logo and its shadow, remove the coloured kana below the logo.
 sub=a[y:]
 sub[sub[:,:,:3].max(2)>0]=0
 out=Image.fromarray(a)
 m=typeset(texts[i][1].split('|')[1],10,520,80,42)
 label=Image.new('RGBA',(m.shape[1],10),col)
 label.putalpha(Image.fromarray((255*m).astype('uint8')))
 out.alpha_composite(label,((im.width-label.width)//2,y))
 return out
def features(m,i):
 im=Image.fromarray(np.rint(m*255).astype('uint8'))
 def blur(s,dx=0,dy=0):
  t=im.filter(ImageFilter.GaussianBlur(s))
  if dx or dy:
   f=Image.new('L',im.size);f.paste(t,(dx,dy));t=f
  return np.asarray(t,dtype='float64')/255
 a=blur(.7);b=blur(1.6);c=blur(3.2);d=blur(5.5)
 fields=[a,b,c,d,blur(9),a*a,b*b,c*c,d*d,a*b,b*c]
 if i==61:fields.extend([blur(14),blur(19),blur(24)])
 if i in (0,3,6,7,8,9,10,11,12,13,14,15,36,45,50,53,55,60,62,70,74,78,79,80,83,84):
  for s,x,y in [(2,0,2),(3,0,4),(4,0,6),(5,0,8),(5,4,5),(4,6,6),(4,3,3)]:
   w=blur(s,x,y);fields.extend([w,w*a,w*c])
 return np.stack([m,m*m]+[f*(1-m) for f in fields],2).reshape(m.size,-1)
def effect(im,ink,new,i):
 a=np.asarray(im,dtype='float64')/255;a[:,:,:3]*=a[:,:,3:]
 x=features(ink,i)
 coeff=np.linalg.solve(x.T@x+np.eye(x.shape[1])*.15,x.T@a.reshape(-1,4))
 val=(features(new,i)@coeff).reshape(a.shape).clip(0,1)
 val[:,:,3]=np.maximum(val[:,:,3],new)
 val[:,:,:3]/=np.maximum(val[:,:,3:],.001)
 val[val[:,:,3]<.008]=0
 return Image.fromarray(np.rint(val.clip(0,1)*255).astype('uint8'))
@lru_cache(None)
def font(w):
 f=ImageFont.truetype('NotoSansSC-VF.ttf',100)
 f.set_variation_by_axes([w])
 return f
def typeset(line,height,weight,limit,target):
 f=font(weight)
 # spacing only between CJK characters
 sp=max(0,min(16,(target/height*92-f.getlength(line))/max(len(line)-1,1)))
 a=Image.new('L',(int(f.getlength(line)+len(line)*18+100),200))
 d=ImageDraw.Draw(a);x=10
 for c in line:
  d.text((x,0),c,255,font=f);x+=f.getlength(c)+(sp if ord(c)>127 else 0)
 a=a.crop(a.getbbox())
 w=round(a.width*height/92)
 if not any('\u4e00'<=c<='\u9fff' for c in line):w=round(a.width*height/a.height)
 w=min(w,limit,round(max(target, w*.91)))
 return np.asarray(a.resize((w,height),Image.Resampling.LANCZOS),dtype=float)/255
left={1,2,4,5,15,40,41,42,48,54,61,63,65,73,79,81,82}|set(range(16,23))
def render(i,im):
 nxt=extras.get(i,-1)
 if 0<=nxt<=5:return difficulty(i,im)
 style={6:71,16:71,17:53,23:61,31:62,36:84,45:53,46:53,47:53,48:53,76:43,77:43,81:43,83:37,87:53}.get(nxt,i)
 ink=mask(im,style);boxes=bands(ink)
 if i==77:boxes=[boxes[j] for j in (0,2,3,5)]
 txt=texts[i][1].split('|')
 assert len(boxes)==len(txt),(i,boxes)
 new=np.zeros_like(ink);W,H=im.size
 weight=480
 if i in [0,3,4,15,35,40,41,42,44,48,54,56,57,58,59,64,65,66,71,72,81,82] or 23<=i<=34:weight=410
 if i in [36,45,50,53,60,62,68,73,74,75,76,77,78,79] or 16<=i<=22:weight=590
 if i in [1,2,5,13,14,63]:weight=540
 if i in [11,12,55,80,84]:weight=430
 if nxt in (16,24,39,43,80):left.add(i)
 if nxt in (6,12,16,18,44,50,51,70,77,80,82,84,86):weight=415
 if nxt in (17,31,39,40,41,42,45,46,47,48,87):weight=565
 if i in [36,45,50,53,60,70,79]:weight=505
 if i in (37,38,39,46,47,51,52,67,69):weight=535
 for j,((l,t,r,u),line) in enumerate(zip(boxes,txt)):
  height=u-t
  if nxt==19 and j==0:height=18
  if nxt==84:height=21
  if 23<=i<=34:height=12
  if i in (16,17,18,19,20,21,22):height=10
  if i in (56,57,58,59):height=16
  if i in (40,41,42,48,65,66):height=14
  if i in (73,54):height=16
  if i in (37,38,39,46,47,51,52,67,69):height=20
  if i in (6,7,8,9,10,12):height=22
  if i==15:height=13
  if i in (13,14):height=13
  if i in (1,2):height=10
  c=round((l+r)/2)
  margin=3 if W<200 else 8
  limit=(W-l-margin if i in left else r-margin if i in [77,84] else 2*min(c,W-c)-2*margin)
  lineimg=typeset(line,height,weight,limit,r-l)
  n=lineimg.shape[1]
  x=l if i in left else r-n if i in [77,84] else c-n//2
  y=round((t+u-height)/2)
  new[y:y+height,x:x+n]=lineimg
  if i==77 and j in (0,2):
   start=x if j else x+round(n*6/11)
   new[u+2,start:x+n]=.73
   if j==0:split=start
 if i==77:
  gold=(np.indices(ink.shape)[0]>=60)&(np.indices(ink.shape)[0]<=82)
  gold[:34,144:]=True
  ngold=gold.copy();ngold[:34]=False;ngold[:34,split:]=True
  out=Image.new('RGBA',im.size)
  for a,b in [(gold,ngold),(~gold,~ngold)]:
   part=Image.fromarray(np.asarray(im)*a[:,:,None])
   out.alpha_composite(effect(part,ink*a,new*b,i))
 else:out=effect(im,ink,new,style)
 if i in [27,28,29]:
  y1,y2=(0,24) if i==27 else (40,H)
  out.paste(im.crop((0,y1,W,y2)),(0,y1))
 return out
def compare():
 for a,b in [(0,35),(35,60),(60,85),(85,108),(108,131)]:
  width=[400,650,650,650,650][[0,35,60,85,108].index(a)]
  out=Image.new('RGB',(2*width+28,sum(original(k).height+4 for k,*_ in rows[a:b])),'#242a34')
  y=2
  for i in range(a,b):
   k=rows[i][0];im=original(k);cn=Image.open(root/'zh'/k)
   ImageDraw.Draw(out).text((1,y),str(i),'#e3c57b')
   for j,t in enumerate([im,cn]):out.paste(t,(28+j*width,y),t)
   y+=im.height+4
  out.save(root/f'pair{a}.png')
if __name__=='__main__':
 for i,(k,*_) in enumerate(rows):
  f=root/'zh'/k;f.parent.mkdir(exist_ok=True,parents=True)
  render(i,original(k)).save(f)
 compare()
