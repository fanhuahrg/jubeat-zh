from groups import *
for i in [10,12,13,14,15,18,25,30,31,35,36,37,38,40,41]:
 im=original(sm[i]);a=np.array(im);print(i,sheet[sm[i]][2],im.size,[(y,a[y,a[y,:,3].argmax()].tolist()) for y in range(5,im.height,6)] if i>=25 else '')
for i in [2,3,6,7,18,47,58,71,72,81,82,84,86,88,99,100,101,102,103,104,105,106,107,108,109,111,112,113,114,115,138,190,193,198,208,250]:
 im=original(keys[i]);a=np.array(im).astype(float);a[:,:35]=0;a[:,165:]=0;print(i,bands(np.where((a[:,:,:3].min(2)>210)&(a[:,:,3]>220),1,0))[:6])
