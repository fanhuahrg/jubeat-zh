import zipfile,io,json,re,base64,collections
from PIL import Image,ImageDraw,ImageFont
z=zipfile.ZipFile('d3.zip')
h=open('jubeat-live-85.html',encoding='utf8').read()
def get(n):return json.loads(re.search('const '+n+'=(.*);',h)[1])
rows=get('example')['rows']
p=get('pics')
def load(b):return Image.open(io.BytesIO(b)).convert('RGBA')
def original(k):return load(z.read(k))
if __name__=='__main__':
 print(collections.Counter(i.split('.')[-1] for i in z.namelist() if not i.endswith('/')).most_common(10))
 out=Image.new('RGB',(1100,85*45),'#303941')
 for i,(k,_,f,g,a,b) in enumerate(rows):
  try:im=original(k)
  except: print('missing',k);continue
  if z.read(k)!=base64.b64decode(p[a[0][1]].split(',')[1]):print('diff',i,im.size)
  for j,t in enumerate([im,load(base64.b64decode(p[b[0][1]].split(',')[1]))]):
   t.thumbnail((515,44));out.paste(t,(30+j*525,i*45),t)
  ImageDraw.Draw(out).text((1,i*45),str(i),'yellow')
 for n,(a,b) in enumerate([(0,35),(35,65),(65,85)]):out.crop((0,a*45,1100,b*45)).save('unified/check%d.png'%n)
