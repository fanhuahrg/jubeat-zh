from simplified import *
from pathlib import Path
import shutil,io,openpyxl
r=Path('unified');bak=r/'backup'
def commit(f,b):
 if b==f.read_bytes():return
 if not (bak/f.name).exists():shutil.copyfile(f,bak/f.name)
 f.write_bytes(b);print(f.name)
d=json.load(open(r/'sheet.json'))
for v in d.values():v[2]=simp(v[2])
commit(r/'sheet.json',json.dumps(d).encode())
wb=openpyxl.load_workbook('jubeta翻译.xlsx',read_only=True)
for i,row in enumerate(wb.active.iter_rows(max_row=3896,max_col=7,values_only=True),1):
 if row[0]:assert d[row[0].replace(chr(92),'/')]==[i,row[5],row[6]],i
wb.close()
for f in Path('.').glob('jubeat-inventory*.csv'):
 if 'v5' in f.name:continue
 items=list(csv.reader(open(f,encoding='utf-8-sig')))
 for a in items[1:]:a[6]=simp(a[6]);a[7]=simp(a[7])
 out=io.StringIO(newline='');csv.writer(out).writerows(items);commit(f,out.getvalue().encode('utf-8-sig'))
for f in Path('.').glob('jubeat-*.html'):
 if 'v5' in f.name:continue
 s=f.read_text(encoding='utf8');m=re.search('const example=(.*);',s)
 if not m:continue
 p=json.loads(m[1])
 for a in p['rows']:a[3]=simp(a[3])
 s=s[:m.start(1)]+json.dumps(p,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+s[m.end(1):]
 commit(f,s.encode('utf8'))
f=Path('batch03/data.json');s=f.read_text(encoding='utf-8-sig')
for a in json.loads(s):
 if simp(a['zh'])!=a['zh']:s=s.replace(json.dumps(a['zh'],ensure_ascii=False),json.dumps(simp(a['zh']),ensure_ascii=False))
if s!=f.read_text(encoding='utf-8-sig'):commit(f,s.encode('utf-8-sig'))

