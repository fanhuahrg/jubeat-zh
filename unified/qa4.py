from v4 import *
def board(ids,title,cols,step,dual=True):
 pair=2 if dual else 1
 frames=[]
 for n in ids:
  orig=original(ref[n]);cn=Image.open(root/'zh'/ref[n])
  group=[]
  for t in ([orig,cn] if dual else [cn]):
   if 77<=n<=119 and n not in [98,99,100,101]:t=t.crop((25,26,424,104))
   t.thumbnail((step-2,198));group.append(t)
  frames.append((n,group))
 b=Image.new('RGB',(cols*(step*pair+30),sum(max(t[-1].height for _,t in frames[q:q+cols])+6 for q in range(0,len(frames),cols))),'#29303c')
 y=0
 for j in range(0,len(ids),cols):
  part=frames[j:j+cols]
  for p,(i,g) in enumerate(part):
   x=p*(step*pair+30);ImageDraw.Draw(b).text((x,y),str(i),'#edce88')
   for z,t in enumerate(g):b.paste(t,(x+29+step*z,y),t)
  y+=max(t[-1].height for _,t in part)+6
 b.save(root/(title+'.png'))
if __name__=='__main__':
 board([i for i in sorted(tr) if i<77],'early4',1,520)
 board(list(range(77,123)),'navdone4',3,377,False)
 board([i for i in sorted(tr) if 132<=i<=163],'match4',1,500)
 board([167,*range(171,181),316,317],'results4',3,179)
 board([i for i in sorted(tr) if 181<=i<=309],'genre4',1,436)
