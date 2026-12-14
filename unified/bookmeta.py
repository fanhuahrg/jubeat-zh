from base import *
from simplified import simp
print([(a[0],a[3]) for a in rows if simp(a[3])!=a[3]])
from pathlib import Path
for k in ['unified/book5/draft.xlsx','unified/backup/jubeta翻译.xlsx']:
 z=zipfile.ZipFile(k);print(k,'customXml/item1.xml' in z.namelist(),z.read('xl/worksheets/sheet1.xml')[:330])
print(Path('batch03/data.json').read_text(encoding='utf-8-sig')[:270])
print([(a[0],a[3]) for a in rows if '譜' in str(a[3])])
