from pathlib import Path
p=Path('unified/v4.py')
s=p.read_text(encoding='utf8').replace('def generate4():',"""def draw4(i):
 t=original(ref[i]);out=templ(i,t,tr[i][1].split('|'))
 # The alpha of the new glow must not bleed into the original icon or dynamic counter.
 box={24:(0,0,100,40),35:(0,0,50,60),60:(0,0,136,80),62:(198,0,302,72),69:(548,0,612,48),150:(0,59,172,98)}.get(i)
 if 140<=i<=143:box=(0,0,44,72)
 if box:out.paste(t.crop(box),box[:2])
 return out
def generate4():""").replace("try:templ(i,original(k),cn.split('|')).save(f)","try:draw4(i).save(f)")
p.write_text(s,encoding='utf8')
p=Path('unified/verify4.py')
s=p.read_text(encoding='utf8').replace('(1040,822)','(1040,856)').replace('317],647','317],659').replace('63],775','63],801').replace('562,728','562,751')
p.write_text(s,encoding='utf8')
