from pathlib import Path
p=Path('unified/render.py')
s=p.read_text()
s=s.replace('def features',"""extras={}
paths=json.load(open(root/'next.json'))
for line in (root/'more.tsv').read_text(encoding='utf8').splitlines():
 n,ja,zh=line.split('\\t')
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
def features""")
s=s.replace('ink=mask(im,i);boxes=bands(ink)',"""nxt=extras.get(i,-1)
 if 0<=nxt<=5:return difficulty(i,im)
 style={6:71,16:71,17:53,23:61,31:62,36:84,45:53,46:53,47:53,48:53,76:43,77:43,81:43,83:37,87:53}.get(nxt,i)
 ink=mask(im,style);boxes=bands(ink)""")
s=s.replace('effect(im,ink,new,i)','effect(im,ink,new,style)').replace('def effect(im,ink,new,style)','def effect(im,ink,new,i)')
s=s.replace('for j,((l,t,r,u),line)',"""if nxt in (16,24,39,43,80):left.add(i)
 if nxt in (6,12,16,18,44,50,51,70,77,80,82,84,86):weight=415
 if nxt in (17,31,39,40,41,42,45,46,47,48,87):weight=565
 if i in [36,45,50,53,60,70,79]:weight=505
 if i in (37,38,39,46,47,51,52,67,69):weight=535
 for j,((l,t,r,u),line)""")
s=s.replace('height=u-t','height=u-t\\n  if nxt==19 and j==0:height=18\\n  if nxt==84:height=21'.replace('\\n','\n'))
s=s.replace('(60,85)]','(60,85),(85,108),(108,131)]').replace('[400,650,650][[0,35,60]', '[400,650,650,650,650][[0,35,60,85,108]')
p.write_text(s)
