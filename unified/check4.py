from scan4 import *
nn=[0,1,2,3,13,14,15,22,23,24,27,28,29,32,34,35,36,37,38,40,41,57,58,59,60,61,62,63,64,65,*range(66,123),*range(132,164),167,*range(171,207),*range(301,310)]
for i in nn:
 k=ref[i];im=original(k);a=np.array(im);b=mask(im,1)
 print(i,im.size,str(sheet[k][2]).replace('\n','|'),bands(b) if i in (0,1,2,3,23,27,35,36,40,70,74,77,79,80,96,97,99,119,132,137,140,144,148,151,155,158,161,181,188,196,199,301,309) else '')
for j,ids in enumerate([[37,38,57,58,67,68,150,153,154,*range(171,181)],[27,35,36,60,62,69,74,132,140,151,161,162,163,181,189,195,196]]):
 grid([ref[i] for i in ids],'full4_'+str(j),3 if not j else 2,300 if not j else 575,181 if not j else 86)
