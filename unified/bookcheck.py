from simplified import *
from pathlib import Path
import openpyxl
w=openpyxl.load_workbook('unified/backup/jubeta翻译.xlsx',read_only=True)
edits={}
for i,row in enumerate(w.active.iter_rows(max_row=3896,max_col=7,values_only=True),1):
 a=row[6]
 if a and a!=simp(a):edits[i]=[a,simp(a)]
print(len(edits))
json.dump(edits,open('unified/book5/edits.json','w'))
for f in Path('.').glob('*.html'):
 m=re.search(r'const example=(.*);',f.read_text(encoding='utf8'))
 if m:
  rr=json.loads(m[1])['rows'];print(f,len(rr),sum(simp(a[3])!=a[3] for a in rr))
for f in Path('.').glob('*.csv'):print(f,next(csv.reader(open(f,encoding='utf-8-sig'))))
