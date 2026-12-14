from pathlib import Path
from simplified import *
from xml.etree import ElementTree as ET
import openpyxl,shutil
from xml.sax.saxutils import escape
root=Path('unified');backup=root/'backup'
edits=json.load(open(root/'book5/edits.json'))
def values(f):
 w=openpyxl.load_workbook(f,read_only=True)
 assert w.sheetnames==['Sheet1']
 data=list(w.active.iter_rows(max_row=3896,max_col=11,values_only=True));w.close()
 return data
def verify(a,b):
 assert len(a)==len(b)
 count=0
 for n,(r,q) in enumerate(zip(a,b),1):
  if r==q:continue
  assert r[:6]+r[7:]==q[:6]+q[7:] and [r[6],q[6]]==edits[str(n)],(n,r,q)
  count+=1
 assert count==136
src=backup/'jubeta翻译.xlsx';draft=root/'book5/draft.xlsx';out=root/'book5/verified.xlsx'
a=values(src);b=values(draft);verify(a,b)
# Preserve WPS custom XML, the original worksheet and styles. Only merge the edited shared strings.
with zipfile.ZipFile(src) as z:
 k='xl/sharedStrings.xml';ss=z.read(k).decode();xml=z.read('xl/worksheets/sheet1.xml')
 refs=collections.defaultdict(list);repl={}
 for c in ET.fromstring(xml).findall('.//{*}c'):
  if c.get('t')!='s':continue
  id=int(c.find('{*}v').text);addr=c.get('r');refs[id].append(addr)
  if addr.startswith('G') and addr[1:] in edits:repl[id]=b[int(addr[1:])-1][6]
 assert sum(len(refs[id]) for id in repl)==136 and all(all(t.startswith('G') for t in refs[id]) for id in repl)
 arr=list(re.finditer(r'<si>.*?</si>',ss,re.S))
 for id,t in sorted(repl.items(),reverse=True):
  item=arr[id];u=item[0]
  assert '<r>' not in u,u
  v=re.sub('(<t[^>]*>).*?(</t>)',lambda m:m[1]+escape(t)+m[2],u,flags=re.S)
  ss=ss[:item.start()]+v+ss[item.end():]
 with zipfile.ZipFile(out,'w') as dst:
  for it in z.infolist():dst.writestr(it,ss.encode() if it.filename==k else z.read(it))
verify(a,values(out));print('Excel: 136 edits verified')

