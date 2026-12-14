from groups import *
for n in (2,6,7,72,75,82,106,114,138,190,193,248,250,256):
 im=original(keys[n]);a=np.array(im)
 print(n,im.size,im.getextrema()[3],a[im.height//2,40:-40:12].tolist())
for n in [1,13,79,81,86,90,93,108,114,116,119,120]:print(n,hi[n].split('/')[-1],sheet[hi[n]][2])
grid([keys[i] for i in [138,139,140,141,248,249,250,251,252,254,256,208]],'other',4,214,166)
