from render import *
ids=[0,6,37,61,77,79,86,107,127]
b=Image.new('RGB',(1320,40+sum(original(rows[i][0]).height+14 for i in ids)),'#1b202a')
d=ImageDraw.Draw(b)
for j,label in enumerate(['日文原版','简体中文']):
 d.text((310+660*j,6),label,'#67e7d0',font=ImageFont.truetype('msyh.ttc',15))
y=40
for i in ids:
 k=rows[i][0];im=original(k);cn=Image.open(root/'zh'/k)
 d.line((0,y,1320,y),fill='#393e4a')
 for j,t in enumerate([im,cn]):b.paste(t,(330+660*j-t.width//2,y+7),t)
 y+=im.height+14
b.save('unified/preview.png')
