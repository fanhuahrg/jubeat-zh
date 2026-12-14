from pathlib import Path
p=Path('unified/v4.py')
s=p.read_text(encoding='utf8').replace('if 144<=i<=147:out.paste(t.crop((0,0,50,h)),(0,0))',"""if 144<=i<=147:
  out.paste(t.crop((0,0,50,h)),(0,0))
  for x in range(50,58):
   col=np.asarray(t)[:,49].copy();col[:,3]=np.uint8(col[:,3].astype(float)*(58-x)/9)
   out.alpha_composite(Image.fromarray(col[:,None,:]),(x,0))
 if i==151:out.putalpha(out.getchannel('A').point(lambda v:0 if v<6 else v))""")
s=s.replace('   for x in range(50,58):','   for x in range(50,58):')
p.write_text(s,encoding='utf8')
p=Path('unified/package3.py')
s=p.read_text(encoding='utf8').replace('from v3 import *','from v4 import *').replace('import csv,hashlib,struct',"""basecount=len(rows)
for i,pair in tr.items():
 rows.append([ref[i]])
 texts.append(pair)
import csv,hashlib,struct""")
s=s.replace("assert not re.search('[ぁ-ヿ]',zh)","""allowed=zh.replace('「タ行」','').replace('「タ」','') if k in (ref[108],ref[116]) else zh
 assert not re.search('[ぁ-ヿ]',allowed),k""")
s=s.replace("'第三批' if j>=131","'第四批' if j>=basecount else '第三批' if j>=131").replace('==131+len(v3)','==basecount+len(tr)').replace("'第三批复用' if done","'第四批复用' if done[v][3]=='第四批' else '第三批复用' if done")
s=s.replace('-v3','-v4').replace('old.namelist()','prev.namelist()').replace('old.read(k)','prev.read(k)').replace("startswith('第三批')","startswith('第四批')").replace("第三批 · 全资源对照","第四批 · 全资源对照").replace('搜索“第三批”','搜索“第四批”“第三批”').replace('编号、译文或“第三批”','编号、译文或“第四批”')
s=s.replace("smc_mm_hierarchy:'选曲导航'","local_matching_select:'店内匹配',password_matching:'密码匹配',coin_info:'投币',jubility:'实力值',all_tune_result:'总结算',recommend:'推荐乐曲',smc_mm_hierarchy:'选曲导航'")
s=s.replace('items.sort(key=lambda x:',"""priority={ref[i]:n for n,i in enumerate([181,148,78,171,27,35,155,144,97,162,194])}
items.sort(key=lambda x:""").replace("startswith('第四批')),not bool(x[5])","startswith('第四批')),priority.get(x[0],100),not bool(x[5])")
Path('unified/package4.py').write_text(s,encoding='utf8')
