from groups import *
for group,ns in [(hi,[1,5,78,90]),(keys,[2,3,6,7,71,72,81,82,105,106,138,190,193,200,203,205,218,242,248,253]),(sm,[0,4,15,25,35,43,47])]:
 for n in ns:
  k=group[n];im=original(k);print(n,im.size,im.getextrema()[3],im.getpixel((0,0)),str(sheet[k][2])[:24],bands(mask(im,1))[:3])
a=[2,3,6,7,18,47,58,71,72,73,74,75,76,77,78,79,80,81,82,84,99,100,105,106,107,108,109,111,112,113,114,138,190,193,198]
grid([keys[n] for n in a],'buttons',5,236,204)
