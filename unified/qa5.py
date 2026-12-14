from inspect5 import *
def proof(ids,n,W=1100):
 xx=yy=bottom=0;stack=[]
 for i in ids:
  t=Image.open(root/'zh'/uu[i]).convert('RGBA');w,h=t.size
  if xx+w+5>W:xx=0;yy=bottom
  stack.append((xx,yy,i,t));bottom=max(bottom,yy+h+14);xx+=w+5
 o=Image.new('RGB',(W,bottom),(46,52,61))
 for x,y,i,t in stack:
  ImageDraw.Draw(o).text((x,y),str(i),fill='yellow')
  o.paste(t,(x,y+13),t)
 o.save(root/(n+'.png'))
if __name__=='__main__':
 import sys
 ids=[i for i,k in enumerate(uu) if (root/'zh'/k).exists()]
 if len(sys.argv)>1:proof([int(x) for x in sys.argv[1:]],'qc')
 else:
  for j in range(0,len(ids),32):proof(ids[j:j+32],'qc%d'%j,1620)

