from base import *
import numpy as np
def mask(im,i):
 r,g,b,a=np.asarray(im).astype('float32').transpose(2,0,1)/255
 if i in [4,37,38,39,43,46,47,49,51,52,67,69,71,72,81,82]:return a
 if i in (61,74,79):v=(b-.125*r)/.875
 elif i in (62,76,78):v=(g-(.435 if i==76 else .122)*b)/(1-(.435 if i==76 else .122))
 elif i==75:v=(r-.435*b)/.565
 elif i==77:v=np.minimum(r,b)
 else:v=(r-.106*b)/.894
 return np.clip(v*a,0,1)
def bands(m):
 runs=[]
 for y in np.where(m.max(1)>.44)[0].tolist():
  if not runs or runs[-1][1]<y:runs.append([y,y+1])
  else:runs[-1][1]=y+1
 return [(int(x.min()),t,int(x.max()+1),u) for t,u in runs if (x:=np.where(m[t:u].max(0)>.44)[0]).size]
if __name__=='__main__':
 for i,(k,*_) in enumerate(rows):
  im=original(k);m=mask(im,i);print(i,bands(m))
