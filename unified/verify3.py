from v3 import *
from collections import Counter
out=Image.new('RGB',(1040,785),'#151922')
d=ImageDraw.Draw(out)
f=ImageFont.truetype('NotoSansSC-VF.ttf',16);f.set_variation_by_axes([570])
for j in range(2):
 x=j*520
 d.rectangle((x+12,12,x+508,57),fill='#242933')
 d.text((x+33,23),['JA     日文原版','ZH     简体中文'][j],fill=['#c6d0e0','#70e5c4'][j],font=f)
 for codes,y in [(['M78','M109'],161),(['H87','H114'],271),(['M199','M256'],390),(['S4'],525),(['S15'],605),(['M215','M205','M209'],681),(['S45'],746)]:
  for k,c in enumerate(codes):
   t=original(path(c)) if j==0 else Image.open(root/'zh'/path(c))
   out.paste(t,(x+round(470*(k+.5)/len(codes))+25-t.width//2,y-t.height//2),t)
 for y in (293,488,649,712):d.line((x+15,y,x+505,y),fill='#303644')
out.save(root/'preview-v3.png')
with zipfile.ZipFile('jubeat-zh-v3.zip') as all3,zipfile.ZipFile('jubeat-delta-v3.zip') as delta:
 assert not set(old.namelist())&set(delta.namelist())
 assert set(all3.namelist())==set(old.namelist())|set(delta.namelist())
 assert all(delta.read(k)==all3.read(k) for k in delta.namelist())
 print(Counter(k.split('/')[1] for k in delta.namelist()))
 for k in delta.namelist():
  src=original(k);dst=load(delta.read(k));assert dst.size==src.size
  if src.getextrema()[3]==(255,255):assert dst.getextrema()[3]==(255,255)
 for code in ['M47','M84','M86','M88','M105','M106','M107','M108','M109']:
  k=path(code);base=original(k);dst=load(delta.read(k))
  area=(0,76,200,200) if int(code[1:])>=106 else (0,0,200,100)
  assert base.crop(area).tobytes()==dst.crop(area).tobytes(),code
