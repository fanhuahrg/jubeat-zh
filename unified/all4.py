from index4 import *
v4zip=zipfile.ZipFile('jubeat-zh-v4.zip')
left4=[k for k in z.namelist() if k.endswith('.png') and k not in v4zip.namelist()]
uniq={}
for k in left4:
 im=original(k)
 if im.width>5 and im.height>5 and im.getbbox():uniq.setdefault(z.read(k),k)
uu=list(uniq.values())
if __name__=='__main__':
 print(len(uu));print(collections.Counter(k.split('/')[1].replace('tex_l44av','') for k in uu))
 for j in range(0,len(uu),240):grid(uu[j:j+240],'todo'+str(j),10,139,51)
