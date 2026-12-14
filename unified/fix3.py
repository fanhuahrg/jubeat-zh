from pathlib import Path
r=Path('unified')
p=r/'v3.py'
s=p.read_text(encoding='utf8').replace('50:130,42:155','48:130,36:160').replace('a[:13,6:44]','a[:13,6:48]').replace('s,u-t,(l+r)/2,(t+u)/2,109,510','s,u-t,(l+r)/2,(t+u)/2,109,635 if n>=35 else 510').replace('a[95:]=a[95:,0:1]','a[95:]=a[95:,0:1]').replace('155,19,240','166,19,240').replace('322,17,82','316,17,82')
s=s.replace(' out=Image.fromarray(np.uint8(np.rint(v)))',""" if 100<=n<=104:
  v[66:88,36:85]=np.asarray(original(keys[99]))[66:88,36:85]
 if n==71:
  for yy in range(77,123):
   if yy in range(97,103):v[yy,64:136]=a[yy,54]
   else:
    v[yy,64:97]=a[yy,57];v[yy,97:103]=a[yy,47];v[yy,103:136]=a[yy,143]
 if n in (73,79):
  # Restore the fine globe lines across the previous label.
  for yy in range(79,122):
   for xx in range(46,154):
    if not hole[yy,xx]:continue
    dx=xx-99.5;dy=yy-99.5
    d=min(abs((dx*dx+dy*dy)**.5-50),abs(dx),abs(((dx*2)**2+dy*dy)**.5-50)*.6,abs(dy),abs((dx*dx+(dy*2)**2)**.5-50)*.6)
    v[yy,xx]=a[yy,44]+np.array([0,29,32,12])*max(0,min(1,1.45-d))
 out=Image.fromarray(np.uint8(np.rint(v)))""")
p.write_text(s,encoding='utf8')
p=r/'v3.tsv'
s=p.read_text(encoding='utf8')
for t in ['按名称查找','按艺人查找','按版本查找','按曲风查找','按成绩查找','按等级查找']:s=s.replace(t,'查找')
s=s.replace('获得了首次游玩 jubeat festo|的纪念特典！','首次游玩 jubeat festo，|获得了纪念特典！').replace('切换|数字显示','数字显示|切换').replace('请点击按键进行输入。','请点击按键进行输入。')
p.write_text(s,encoding='utf8')
p=r/'package.py';s=p.read_text(encoding='utf8')
s=s.replace('from render import *','''from v3 import *
for code,pair in v3.items():
 rows.append([path(code)])
 texts.append(pair)''').replace("'重做' if j<85 else '新增'","'第三批' if j>=131 else '重做' if j<85 else '新增'").replace('assert len(done)==131','assert len(done)==131+len(v3)').replace("done[k]=(*done[v][:3],'复用',v)","done[k]=(*done[v][:3],'第三批复用' if done[v][3]=='第三批' else '复用',v)")
s=s.replace('jubeat-zh-v2','jubeat-zh-v3').replace('jubeat-inventory.csv','jubeat-inventory-v3.csv').replace('jubeat-v2.html','jubeat-v3.html')
s=s.replace("assert im.size==(w,ht) and src!=dst and im.getextrema()[3][0]==0","assert im.size==(w,ht) and src!=dst and im.getextrema()[3][0]==load(src).getextrema()[3][0], k")
s=s.replace("border=np.array(im)[:,:,3];assert max(border[0].max(),border[-1].max(),border[:,0].max(),border[:,-1].max())<128","""def edges(t):
     a=np.array(t)[:,:,3];return np.concatenate([a[0],a[-1],a[:,0],a[:,-1]]).astype(int)
    assert np.all((edges(im)<128)|(edges(im)<=edges(load(src))+5)),k""")
s=s.replace("example=dict(rows=items","""assert all(done[k][0]==old.read(k) for k in old.namelist())
with zipfile.ZipFile('jubeat-delta-v3.zip','w',zipfile.ZIP_DEFLATED) as delta:
 for k in done:
  if k not in old.namelist():delta.writestr(k,done[k][0])
with zipfile.ZipFile('jubeat-delta-v3.zip') as delta:
 assert not delta.testzip() and len(delta.namelist())==len(done)-len(old.namelist())
items.sort(key=lambda x:(not (x[0] in done and done[x[0]][3].startswith('第三批')),not bool(x[5])))
example=dict(rows=items""")
s=s.replace('统一版 · 全资源对照','第三批 · 全资源对照').replace('搜索“重做”','搜索“第三批”“重做”').replace("jukebox:'玩法演示'","smc_mm_hierarchy:'选曲导航',panel:'操作按键',jukebox:'玩法演示'").replace("Path('jubeat-v3.html')","""out=out.replace('size=30','size=24').replace('编号、译文、批次或行号','编号、译文或“第三批”')
Path('jubeat-v3.html')""")
(r/'package3.py').write_text(s,encoding='utf8')
