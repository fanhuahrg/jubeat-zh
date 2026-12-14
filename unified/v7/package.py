from build import *
from xml.sax.saxutils import escape
import openpyxl,io,numpy as np,re
from PIL import Image
sys.path.insert(0,str(here.parent))
from simplified import simp
outzip=root/'jubeat-zh-v7.zip'
delta=root/'jubeat-delta-v7.zip'
complete=root/'d3-简体中文-v7.zip'
csvfile=root/'jubeat-inventory-v7.csv'
wb=root/'jubeta翻译-v7.xlsx'
zh={rows[n][1]:(work/f'{n}.png').read_bytes() for n in ids}
for n in ids:
 r=rows[n];k=r[1];data=zh[k]
 assert data!=base.read(k) and simp(target(n))==target(n),n
 img=Image.open(io.BytesIO(data)).convert('RGBA')
 assert img.size==tuple(map(int,r[2:4]))
 def alpha(im):return np.asarray(im)[:,:,3].astype(int)
 old=alpha(Image.open(io.BytesIO(src.read(k))).convert('RGBA'))
 new=alpha(img)
 assert old.min()==new.min() and new.max()>=200,(n,old.min(),new.min(),new.max())
 def edges(a):return np.concatenate([a[0],a[-1],a[:,0],a[:,-1]])
 assert np.all((edges(new)<128)|(edges(new)<=edges(old)+5)),n
 if n in warn:
  previous=np.array(Image.open(io.BytesIO(base.read(k))).convert('RGBA'))
  y,x=np.where(np.any(np.asarray(img)!=previous,axis=2))
  assert len(x) and x.min()>=585 and x.max()<615 and y.min()>=315 and y.max()<350,n
 if n in (3254,3352):assert np.asarray(img)[34:37,76:86,:3].max()<195,n
 if r[8] and r[8] in zh:assert zh[r[8]]==data
def archive(file,items):
 with zipfile.ZipFile(file,'w',zipfile.ZIP_DEFLATED) as o:
  for path,data in items:o.writestr(path,data)
 with zipfile.ZipFile(file) as o:assert not o.testzip()
archive(delta,zh.items())
archive(outzip,((k,zh[k] if k in zh else base.read(k)) for k in base.namelist()))
with zipfile.ZipFile(outzip) as z:
 archive(complete,((k,z.read(k) if k in z.NameToInfo else src.read(k)) for k in src.namelist()))
 assert len(z.namelist())==1136 and {k for k in z.namelist() if z.read(k)!=base.read(k)}==set(zh)
with zipfile.ZipFile(outzip) as z,zipfile.ZipFile(complete) as c:
 assert c.namelist()==src.namelist()
 for k in c.namelist():assert c.read(k)==(z.read(k) if k in z.NameToInfo else src.read(k))
with (root/'jubeat-inventory-v6.csv').open(encoding='utf-8-sig') as f:hdr=next(csv.reader(f))
with csvfile.open('w',encoding='utf-8-sig',newline='') as f:
 wr=csv.writer(f);wr.writerow(hdr)
 for n,r in rows.items():
  t=r.copy()
  if n in ids:t[4]='V7 批改' if n in feedback else ('V7 版本标注' if n in warn else 'V7 同图同步');t[6]=target(n)
  wr.writerow(t)
with (root/'jubeat-feedback-v7.csv').open('w',encoding='utf-8-sig',newline='') as f:
 wr=csv.writer(f);wr.writerow(['行号','相对路径','V6 译文','反馈','V7 译文','提交方式'])
 for n in ids:
  a=feedback.get(n,{})
  wr.writerow([n,rows[n][1],rows[n][6],a.get('suggestion') or a.get('note','启动页版本号更新为 V7' if n in warn else '同源地区贴图同步修正'),target(n),'反馈修订' if n in feedback else ('版本标注' if n in warn else '同图同步')])
# Retain existing workbook, macros, dimensions, style records and other columns.
with zipfile.ZipFile(root/'jubeta翻译-v6.xlsx') as old:
 sn='xl/worksheets/sheet1.xml';st='xl/sharedStrings.xml'
 xml=old.read(sn).decode();sst=old.read(st).decode()
 count=sst.count('<si>');extra={}
 for n,t in changes.items():
  t=t.replace('|','\n')
  index=extra.setdefault(t,count+len(extra))
  def update(m):
   style=int(m[1]);s={3:19,1:22}.get(style,style) if '\n' in t else style
   return f'<c r="G{n}" s="{s}" t="s"><v>{index}</v></c>'
  xml,num=re.subn(f'<c r="G{n}" s="([0-9]+)" t="s"><v>[0-9]+</v></c>',update,xml)
  assert num==1,(n,num)
  if '\n' in t:
   def height(m):
    oldht=re.search(' ht="([.0-9]+)"',m[0]);h=max(18*(1+t.count('\n')),float(oldht[1]) if oldht else 0)
    return re.sub(' (ht|customHeight)="[^"]+"','',m[0]).replace('<row ',f'<row ht="{h}" customHeight="1" ',1)
   xml,num=re.subn(f'<row [^>]*?r="{n}"[^>]*>',height,xml);assert num==1
 sst=sst.replace('</sst>',''.join('<si><t xml:space="preserve">'+escape(t)+'</t></si>' for t in extra)+'</sst>')
 sst=re.sub('uniqueCount="[0-9]+"',f'uniqueCount="{count+len(extra)}"',sst)
 archive(wb,((k,xml.encode() if k==sn else sst.encode() if k==st else old.read(k)) for k in old.namelist()))
def table(path):
 w=openpyxl.load_workbook(path,read_only=True)
 data=list(w.active.iter_rows(max_row=3896,max_col=11,values_only=True));w.close();return data
before=table(root/'jubeta翻译-v6.xlsx');after=table(wb)
for n,(r,t) in enumerate(zip(before,after,strict=True),1):
 assert r[:6]+r[7:]==t[:6]+t[7:]
 if n not in changes:assert r==t
 if n in rows and rows[n][6]:assert target(n).replace('|','\n')==t[6],n
print('Verified',len(rows),len(zh),'PNG',len(changes),'text revisions')
