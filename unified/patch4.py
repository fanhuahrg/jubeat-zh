from pathlib import Path
p=Path('unified/v4.py')
s=p.read_text(encoding='utf8')
s=s.replace('paint(im,b.filter(ImageFilter.MaxFilter(r*2+1)).filter(ImageFilter.GaussianBlur(.52)),clr)',"""halo=b.copy()
  for dx in range(-r,r+1):
   for dy in range(-r,r+1):
    if dx*dx+dy*dy<=r*r+.5:
     offset=Image.new('L',im.size);offset.paste(b,(dx,dy));halo=ImageChops.lighter(halo,offset)
  paint(im,halo.filter(ImageFilter.GaussianBlur(.52)),clr)""")
s=s.replace('if not left:x=cx-line.shape[1]//2','''if not left:x=cx-line.shape[1]//2
  if i==0:x=121-line.shape[1]
  if i==1:x=5
  if 144<=i<=147:
   line=typeset('人游玩。',25,430,212,158);x=53''')
s=s.replace(' return effect(t,m,a,style)',""" out=effect(t,m,a,style)
 if 144<=i<=147:out.paste(t.crop((0,0,50,h)),(0,0))
 return out""")
s=s.replace('a[21:58,26:168]','a[26:48,26:168]').replace('a[12:25,17:75]=a[12:25,16:17]','a[13:27,17:75]=a[13:27,16:17]').replace('45,18,11','45,20,11')
s=s.replace('a[2:34,22:556]','a[3:33,37:542]').replace('a[20:41,25:322]=a[20:41,23:24]','a[19:41,25:322]=a[19:41,33:34] if False else [0,30,38,255]').replace('a[19:41,33:34] if False else ','')
s=s.replace('a[3:34,36:545]=a[3:34,539:540]',"""a[3:33,36:545]=np.linspace(a[3:33,33],a[3:33,582],509,axis=1).round().astype('uint8')""")
s=s.replace("a[6:23,27:92]=0;glow", """a[6:23,27:92]=0
   if i==100:a[6:23,10:28]=np.asarray(original(ref[99]))[6:23,10:28]
   glow""")
s=s.replace("out.paste((0,0,0,0),(0,98,w,h));place","a[98:]=a[98:,0:1];out.paste(Image.fromarray(a[98:]),(0,98));place")
s=s.replace("out=t.copy();out.paste((0,0,0,0),(0,0,w,29));place(out,s,31,18,13,217,480,glow=(cyan,1.43,4));return out","""for y in range(30):
   a[y]=a[30]
   a[y,:,3]=np.uint8(a[30,:,3].astype(float)*np.exp((y-30)/9))
  out=Image.fromarray(a)
  head=Image.new('RGBA',t.size);place(head,s,31,18,13,217,480,glow=(cyan,1.48,4))
  out.alpha_composite(head.crop((0,0,w,32)));return out""")
s=s.replace("for y in range(26,48):\n   a[y,41:148]=a[y,39:40]", """yy,xx=np.indices(a.shape[:2]);rho=((xx-94.)/71)**2+((yy-36.)/22.5)**2
  area=(rho<.76)&(yy>=24)&(yy<=49)
  for y,x in zip(*np.where(area)):
   shade=np.array([75,14,63,77] if i==63 else [75,60,15,77],float)
   shade[:3]+=np.array([74,4,63] if i==63 else [74,61,3])*rho[y,x]
   shade[3]+=53*rho[y,x]**2
   a[y,x]=shade""")
s=s.replace('if i==57 else 43','if i==57 else 43')
start=s.index('   for y in range(start,h-6):');end=s.index('   out=Image.fromarray(a)',start)
s=s[:start]+"""   # Rebuild a smooth background from clean margins while keeping the header.
   grad(a,9,200,start-1,h-7)
"""+s[end:]
s=s.replace('if i==60:\n   out.paste((0,0,0,0),(139,0,w,h));',"""if i==60:
   for x in range(139,w):
    a[:,x]=a[:,138];a[:,x,3]=a[:,138,3]*np.exp((138-x)/6)
   out=Image.fromarray(a);""")
s=s.replace('out.paste((0,0,0,0),(0,0,196,h));out.paste((0,0,0,0),(303,0,w,h));',"""for x in list(range(196))+list(range(303,w)):
    edge=196 if x<196 else 302
    a[:,x]=a[:,edge];a[:,x,3]=a[:,edge,3]*np.exp(-abs(edge-x)/6)
   out=Image.fromarray(a);""")
s=s.replace(' if i==163:', ' if i==163:').replace("('按键！',372,59","('按键！',356,59")
s=s.replace("except Exception as e:print('failed',i,e)","except Exception as e:raise RuntimeError(i) from e")
p.write_text(s,encoding='utf8')
p=Path('unified/v4.tsv')
s=p.read_text(encoding='utf8').replace('得分达到|700000 分以上','得分达到|700000 分').replace('即可立即|开始游戏。','即可直接|开始游戏。').replace('活动期','活动期间').replace('游玩乐曲积攒|jwatt，来解读|消息吧！','游玩乐曲|积攒 jwatt，|解读消息吧！')
p.write_text(s,encoding='utf8')
