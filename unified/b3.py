from render import *
old=zipfile.ZipFile('jubeat-zh-v2.zip')
sheet=json.load(open(root/'sheet.json'))
todo=[k for k in sheet if k.endswith('.png') and k not in old.namelist()]
if __name__=='__main__':
 print(collections.Counter(k.split('/')[1] for k in todo if sheet[k][2] not in [None,'/']).most_common(24))
 print(collections.Counter(k.split('/')[1] for k in todo if 'ja/' in k).most_common(24))
keys=[k for k in todo if 'smc_mm_text_ja/' in k and original(k).width>5]
def grid(keys,name,cols=3,w=380,h=46):
 b=Image.new('RGB',(w*cols,((len(keys)+cols-1)//cols)*h),'#303641')
 for i,k in enumerate(keys):
  t=original(k);t.thumbnail((w-34,h-2));x=i%cols*w;y=i//cols*h;ImageDraw.Draw(b).text((x,y),str(i),'#ee7');b.paste(t,(x+30,y),t)
 b.save(root/(name+'.png'))
if __name__=='__main__':
 print(len(keys));grid(keys,'mm')
