from base import *
import numpy as np
print(ImageFont.truetype('NotoSansSC-VF.ttf',60).get_variation_axes())
b=Image.new('RGB',(760,520),'#191f2a')
for i,x,y in [(0,0,0),(4,300,0),(6,0,48),(15,300,48),(16,500,48),(23,500,76),(77,0,130),(79,380,130),(61,0,250),(74,420,250),(75,420,325),(76,580,325),(84,0,400),(13,480,400)]:
 im=original(rows[i][0]);b.paste(im,(x,y),im)
 print(i,[(v,n) for v,n in collections.Counter(c for c in im.get_flattened_data() if c[3]>30).most_common(4)])
b.resize((1520,1040)).save('unified/raw.png')
