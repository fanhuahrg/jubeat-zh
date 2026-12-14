from scan4 import *
more4=[k for k in pending if k not in ref and any(t in k for t in ('player_information_ja/','result_text_ja/','matching','navi/','select_genre/','continue/','light_chat/'))]
grid(more4,'rest4',6,172,40);print(len(more4))
for i in (0,2,13,22,24,27,28,34,40,57,59,60,62,66,70,72,73,74,75,77,98,120,133,134,135,137,140,144,150,151,155,158,159,160,163,171,181,188,195,196,199,206,301,309):
 im=original(ref[i]);print(i,im.getbbox(),im.getextrema()[3],collections.Counter(c for c in im.get_flattened_data() if c[3]>220).most_common(1),bands(mask(im,1))[:3])
