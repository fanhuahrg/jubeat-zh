from scan4 import *
def proof(ids,name,cols,step):
 ts=[]
 for i in ids:
  im=original(ref[i]);t=im.crop(im.getbbox());t.thumbnail((step-31,130));ts.append((i,t))
 out=Image.new('RGB',(cols*step,sum(max(t.height for i,t in ts[j:j+cols])+8 for j in range(0,len(ts),cols))),'#29323a')
 y=0
 for j in range(0,len(ts),cols):
  for m,(i,t) in enumerate(ts[j:j+cols]):
   ImageDraw.Draw(out).text((m*step,y),str(i),'yellow');out.paste(t,(m*step+29,y),t)
  y+=max(t.height for i,t in ts[j:j+cols])+8
 out.save(root/(name+'.png'))
if __name__=='__main__':
 proof(range(77,123),'nav4',3,399)
 proof([0,1,2,3,13,14,15,22,23,24,28,29,32,34,40,41,59,61,63,64,65,66,70,71,72,73,75,76,133,134,135,136,137,138,139,144,148,149,152,155,156,157,158,159,160,167,188,190,191,192,193,194,199,201,206,301,302,309],'raw4',2,560)
