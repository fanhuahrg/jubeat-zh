from groups import *
grid([sm[n] for n in [4,6,9,10,14,15,18,25,26,30,35,36,37,38,40,41,43,44,45,46]],'smfull',2,465,68)
for n in [25,26,35,36,37,38,43,44,45,46]:
 im=original(sm[n]);print(n,im.size,im.getbbox(),im.getextrema(),bands(np.array(im)[:,:,3]/255))
for n in [200,201,205,206,207,209,210,215,218,219,220,223,224,226,227,242,253,255]:
 im=original(keys[n]);print(n,im.size,bands(mask(im,1)))
print([sheet[hi[n]][2] for n in (8,9,82,83,84,88,89,108,109,116)])
