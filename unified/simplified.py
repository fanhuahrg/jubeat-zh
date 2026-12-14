import ctypes,csv,glob,zipfile,collections,json,re
def simp(s):
 if not s:return s
 a=ctypes.create_unicode_buffer(len(s)*2+8)
 if not ctypes.windll.kernel32.LCMapStringEx('zh-CN',0x02000000,s,-1,a,len(a),None,None,0):raise ctypes.WinError()
 return a.value
if __name__=='__main__':
 data=list(csv.reader(open('jubeat-inventory-v4.csv',encoding='utf-8-sig')))[1:]
 for pos in (6,7):
  changes=[r for r in data if simp(r[pos])!=r[pos]]
  print(pos,len(changes),collections.Counter(c for r in changes for c in r[pos] if simp(c)!=c))
  print(''.join(sorted(set(c for r in data for c in r[pos] if ord(c)>0x3400))))
  for r in changes[:6]:print(r[0],r[pos])
 z=zipfile.ZipFile(glob.glob('*.xlsx')[0]);print(z.namelist()[:20])
 print(z.read('xl/worksheets/sheet1.xml')[:220]);print(z.read('xl/sharedStrings.xml')[:360])
