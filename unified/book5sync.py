from pathlib import Path
from simplified import *
import openpyxl, math, unicodedata,sys
from xml.sax.saxutils import escape
root=Path('unified/book5')
source=root/'verified.xlsx'
def get(path):
 w=openpyxl.load_workbook(path,read_only=True)
 rows=list(w.active.iter_rows(max_row=3896,max_col=11,values_only=True));w.close();return rows
a=get(source)
data=list(csv.reader(open('jubeat-inventory-v5.csv',encoding='utf-8-sig')))[1:]
edits={}
for r in data:
 if not r[6]:continue
 n=int(r[0]);assert a[n-1][0].replace(chr(92),'/')==r[1]
 t=r[6].replace('|',chr(10));assert simp(t)==t
 if t!=a[n-1][6]:edits[n]=[a[n-1][6],t]
print('sync',len(edits))
if len(sys.argv)==1:
 json.dump(edits,open(root/'targets.json','w'))
 sys.exit()
def validate(f):
 b=get(f)
 for n,(p,q) in enumerate(zip(a,b,strict=True),1):
  if n not in edits:assert p==q,n
  else:assert p[:6]+p[7:]==q[:6]+q[7:] and q[6]==edits[n][1],(n,p,q)
 return b
b=validate(root/'draft.xlsx')
def height(s):
 return max(1,sum(math.ceil(sum(2 if unicodedata.east_asian_width(x) in 'FW' else 1 for x in line)/61) for line in s.splitlines()))
# Merge the artifact export into the protected template. Keep native filters and custom parts.
with zipfile.ZipFile(source) as z:
 ws='xl/worksheets/sheet1.xml';sty='xl/styles.xml';sst='xl/sharedStrings.xml'
 sheet=z.read(ws).decode();style=z.read(sty).decode();strings=z.read(sst).decode()
 sec=re.search(r'<cellXfs count="(\d+)">(.*?)</cellXfs>',style,re.S)
 old=re.findall(r'<xf\b[^>]*?/>|<xf\b[^>]*>.*?</xf>',sec[2],re.S)
 assert len(old)==int(sec[1])
 added={};seen=set();shared={};more=0
 def change(m):
  global more
  n=int(m[1])
  if n not in edits:return m[0]
  t=b[n-1][6];s=m[0];c=re.search(r'<c r="G\d+"[^>]*?/>|<c r="G\d+"[^>]*>.*?</c>',s)
  assert c and '<f>' not in c[0]
  seen.add(n);styMatch=re.search(' s="(\\d+)"',c[0]);id=int(styMatch[1]) if styMatch else 1
  count=height(t)
  if count>1:
   if 'wrapText="1"' not in old[id]:
    if id not in added:
     xf=old[id].replace('<alignment ','<alignment wrapText="1" ')
     if 'applyAlignment=' not in xf:xf=xf.replace('<xf ','<xf applyAlignment="1" ')
     assert 'wrapText=' in xf
     added[id]=(len(old)+len(added),xf)
    id=added[id][0]
  ref=shared.setdefault(t,len(shared)+strings.count('<si>'))
  if 't="s"' not in c[0]:more+=1
  v=f'<c r="G{n}" s="{id}" t="s"><v>{ref}</v></c>'
  s=s[:c.start()]+v+s[c.end():]
  if count>1:
   ht=max(count*17,float(u[1]) if (u:=re.search(' ht="([^"]+)"',s)) else 0)
   s=re.sub(r' (?:ht|customHeight)="[^"]*"','',s)
   s=s.replace('<row ',f'<row ht="{ht}" customHeight="1" ',1)
  return s
 sheet=re.sub(r'<row r="(\d+)"[^>]*>.*?</row>',change,sheet,flags=re.S)
 assert seen==set(edits)
 assert re.findall('<mergeCell ref="([^"]+)"',sheet)==['G2598:G2601','G2603:G2606']
 sheet=re.sub('<mergeCells .*?</mergeCells>','',sheet,flags=re.S)
 style=style[:sec.start()]+f'<cellXfs count="{len(old)+len(added)}">'+sec[2]+''.join(u[1] for u in added.values())+'</cellXfs>'+style[sec.end():]
 strings=re.sub('count="(\\d+)"',lambda m:'count="'+str(int(m[1])+more)+'"',strings,count=1)
 strings=re.sub('uniqueCount="(\\d+)"',lambda m:'uniqueCount="'+str(int(m[1])+len(shared))+'"',strings,count=1)
 strings=strings.replace('</sst>',''.join('<si><t xml:space="preserve">'+escape(t)+'</t></si>' for t in shared)+'</sst>')
 out=root/'merged.xlsx'
 with zipfile.ZipFile(out,'w') as dst:
  for it in z.infolist():
   dst.writestr(it,{ws:sheet.encode(),sty:style.encode(),sst:strings.encode()}.get(it.filename,z.read(it)))
validate(out)
with zipfile.ZipFile(out) as test:assert test.testzip() is None
print('verified',len(seen))

