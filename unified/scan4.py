from v3 import *
prev=zipfile.ZipFile('jubeat-zh-v3.zip')
pending=[k for k in todo if k not in prev.namelist() and original(k).width>5]
ref=[k for k in pending if sheet[k][2] not in (None,'/')]
if __name__=='__main__':
 print(len(ref),collections.Counter(k.split('/')[1].replace('tex_l44av_','') for k in ref))
 for j in range(0,len(ref),80):
  grid(ref[j:j+80],'scan4_'+str(j),4,260,49)
