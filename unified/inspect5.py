from all4 import *
def view(ids,n,W=1150):
 xx=yy=bottom=0;stack=[]
 for i in ids:
  t=original(uu[i]);w,h=t.size
  if xx+w+28>W:xx=0;yy=bottom
  stack.append((xx,yy,i,t));bottom=max(bottom,yy+h+17);xx+=w+8
 o=Image.new('RGB',(max(W,max(t.width for x,y,i,t in stack)),bottom),(46,52,61))
 for x,y,i,t in stack:
  ImageDraw.Draw(o).text((x,y),f'{i} {t.width}x{t.height}',fill='yellow')
  o.paste(t,(x,y+15),t)
 o.save(root/(n+'.png'))
if __name__=='__main__':
 for j,ids in enumerate([[0,1,2,3,65,75,105,*range(121,139)], [*range(139,175),*range(261,270),277,280,*range(311,319),347,397], [*range(406,480,8),407,*range(415,480,8),486,487,495,503,510,511,520,529,538,545,546,556,557,566,576,586,594,619,627,644,652,661,670,679,690],[700,708,716,724,732,740,748,756,764,772,780,789,798,807,816,827,836,844,853,864,976,*range(1042,1058),1174,1229],[1537,*range(1653,1657),1668,1669,1670], [*range(1688,1698),1701,1708,1714,1715,*range(1716,1735),1745,1746,1767,1768,1771,1780,1884],[1772,1773,1774,1775],[*range(2037,2060)], [*range(2095,2125)], [*range(2130,2148),2175,2204,2330,2331]]):view(ids,'ins'+str(j))
 for i,k in enumerate(uu):
  if sheet[k][2] and sheet[k][2]!='/':print(i,sheet[k][2])
