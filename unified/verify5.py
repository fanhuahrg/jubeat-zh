import csv,base64,json,hashlib,zipfile,re,openpyxl
from pathlib import Path
from simplified import simp
root=Path('unified')
def book(f):
 w=openpyxl.load_workbook(f,read_only=True)
 data=list(w.active.iter_rows(max_row=3896,max_col=11,values_only=True))
 w.close();return data
old=book(root/'backup/jubeta翻译.xlsx');current=book('jubeta翻译.xlsx')
assert all(a[:6]+a[7:]==b[:6]+b[7:] for a,b in zip(old,current,strict=True))
assert all(simp(x[6])==x[6] for x in current)
source=zipfile.ZipFile('d3.zip');target=zipfile.ZipFile('d3-简体中文.zip')
prev=zipfile.ZipFile('jubeat-zh-v4.zip');patch=zipfile.ZipFile('jubeat-zh-v5.zip');delta=zipfile.ZipFile('jubeat-delta-v5.zip')
assert all(not f.testzip() for f in [patch,delta,target])
assert set(patch.namelist())==set(delta.namelist())|set(prev.namelist())=={p.relative_to(root/'zh').as_posix() for p in (root/'zh').rglob('*.png')}
assert len(patch.namelist())==1136 and len(delta.namelist())==632
assert target.namelist()==source.namelist()
table=list(csv.reader(open('jubeat-inventory-v5.csv',encoding='utf-8-sig')))[1:]
html=Path('jubeat-v5.html').read_text(encoding='utf8')
def get(k):return json.loads(re.search('const '+k+'=(.*);',html)[1])
pics=get('pics');items={k:r for k,*r in get('example')['rows']};draft=get('draft')
assert len(items)==3632 and len(table)==3762 and set(draft)==set(patch.namelist())
def embedded(s):return base64.b64decode(pics[s[0][1]].split(',')[1])
for n,k,w,h,st,ja,zh,ref,parent,sha in table:
 assert k==current[int(n)-1][0].replace(chr(92),'/')
 assert simp(ref)==ref and simp(zh)==zh
 original=source.read(k);dst=target.read(k)
 assert hashlib.sha256(original).hexdigest()==sha
 if k in items:
  num,f,g,a,b=items[k];assert int(num)==int(n) and embedded(a)==original and bool(b)==bool(zh)
  if b:
   assert zh.replace('|',chr(10))==current[int(n)-1][6],k
   assert g==zh.replace('|',' ') and embedded(b)==dst==patch.read(k)==(root/'zh'/k).read_bytes()
   assert dst==(prev if k in prev.namelist() else delta).read(k)
   assert not re.search('[ぁ-ヿ]',zh.replace('「タ行」','').replace('「タ」',''))
  else:assert st.startswith('保留') and dst==original and g==st
 else:assert st=='格式元数据' and dst==original
assert sum(x[4]=='格式元数据' for x in table)==130
print('OK',len(table),len(items),len(draft),len(delta.namelist()))
for p in ['jubeat-zh-v5.zip','jubeat-delta-v5.zip','d3-简体中文.zip','jubeat-v5.html','jubeat-inventory-v5.csv','jubeta翻译.xlsx']:
 print(p,hashlib.sha256(Path(p).read_bytes()).hexdigest())

