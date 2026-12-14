from base import *
import numpy as np,glob,openpyxl
wb=openpyxl.load_workbook(glob.glob('*.xlsx')[0],read_only=True,data_only=True)
for sh in wb:
 print(sh.title,sh.max_row,sh.max_column)
 for j,r in enumerate(sh.values):
  if j<2 or (j<3500 and len(r)>6 and r[6] and j%23==0):print(j+1,r[:7])
  if j>4000:break
for i,(k,*_) in enumerate(rows):
 im=original(k);a=np.array(im); core=a[:,:,3]>155
 y,x=np.where(core); colors=collections.Counter(im.getdata());print(i,k.split('/')[-1][:-7],im.size,(min(x).item(),min(y).item(),max(x).item(),max(y).item()),a[y,x,:3].mean(axis=0).astype(int).tolist(),colors.most_common(2)[1][0],im.getbbox())
