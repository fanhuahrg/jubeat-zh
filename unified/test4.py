from v4 import *
import csv
with zipfile.ZipFile('jubeat-zh-v4.zip') as full,zipfile.ZipFile('jubeat-delta-v4.zip') as delta:
 assert set(delta.namelist())=={ref[i] for i in tr}
 assert set(delta.namelist()).isdisjoint(prev.namelist())
 assert set(full.namelist())==set(prev.namelist())|set(delta.namelist())
 assert all(full.read(k)==prev.read(k) for k in prev.namelist())
 for k in delta.namelist():
  assert full.read(k)==delta.read(k)
  t=original(k);im=load(delta.read(k))
  assert t.size==im.size and t.tobytes()!=im.tobytes()
 for i,box in [(24,(0,0,100,40)),(35,(0,0,50,60)),(60,(0,0,136,80)),(62,(198,0,302,72)),(150,(0,59,172,98)),(69,(548,0,612,48))]+[(n,(0,0,44,72)) for n in range(140,144)]+[(n,(0,0,50,64)) for n in range(144,148)]+[(n,(0,32,380,100)) for n in range(181,188)]+[(n,(257,42,293,74)) for n in range(196,199)]:
  if original(ref[i]).crop(box).tobytes()!=load(full.read(ref[i])).crop(box).tobytes():print("diff",i)
 print('v4',len(full.namelist()),len(delta.namelist()),collections.Counter(k.split('/')[1] for k in delta.namelist()))
with open(root/'v4-paths.tsv','w',encoding='utf-8-sig',newline='') as f:
 wr=csv.writer(f,delimiter='\t')
 for i in sorted(tr):wr.writerow([i,ref[i],*tr[i]])
out=Image.new('RGB',(1040,822),'#161922')
d=ImageDraw.Draw(out)
f=ImageFont.truetype('NotoSansSC-VF.ttf',16);f.set_variation_by_axes([570])
for j in range(2):
 x=j*520
 d.rectangle((x+12,12,x+508,56),fill='#242b36')
 d.text((x+33,22),['JA     日文原版','ZH     简体中文'][j],fill=['#c6d0e0','#70e5c4'][j],font=f)
 for ids,y in [([183],119),([27],219),([148],320),([82],423),([144,155],523),([171,317],647),([60,63],775)]:
  for l,i in enumerate(ids):
   a=original(ref[i]) if not j else Image.open(root/'zh'/ref[i])
   if i==82:a=a.crop((0,13,424,120))
   offset=260 if len(ids)==1 else [189,416][l] if i in [144,155] else [138,387][l] if i in (60,63) else [146,374][l]
   out.paste(a,(x+offset-a.width//2,y-a.height//2),a)
 for y in [176,265,375,481,562,728]:d.line((x+16,y,x+503,y),fill='#323747')
out.save(root/'preview-v4.png')

