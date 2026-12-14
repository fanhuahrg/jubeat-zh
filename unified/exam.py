from groups import *
for i in (30,31,40,41):
 im=original(sm[i]);print(i,im.size,bands(mask(im,1)),im.getbbox())
for i in (47,84,105,114,138,139,140,141,190,193,194,195,196,197,198,199,248,249,250,255):
 im=original(keys[i]);a=np.array(im);print(i,im.size,bands(np.where((a[:,:,:3].min(2)>160)&(a[:,:,3]>135),1,0))[:6],im.getpixel((10,10)))
for i in (79,83,93,95,97,108,114,116):print(i,original(hi[i]).getextrema())
grid([keys[i] for i in (190,193,194,195,196,197,198,199)],'badge',4,230,196)
