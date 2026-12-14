from v4 import *
from all4 import v4zip,uu
from simplified import simp
prev=v4zip
v5=json.load(open(root/'v5.json',encoding='utf8'))
assert len(v5)>=468
for k,(i,ja,zh) in v5.items():assert uu[i]==k and k not in prev.namelist()
retain={}
for i,k in enumerate(uu):
 if k in v5:continue
 status=('保留 · 日文排序索引' if 1253<=i<=1262 or 1336<=i<=1345 or 1432<=i<=1441 else
 '保留 · 艺名和版本标志' if 1263<=i<=1290 or 1302<=i<=1313 or 1346<=i<=1373 or 1384<=i<=1395 or 1452<=i<=1463 else
 '保留 · 标志和操作标识' if sheet[k][2] not in ('/',None) or i in [1230,503,577,586,602,611,636] else
 '保留 · 图形、符号或标识')
 retain[z.read(k)]=status
for code,pair in v3.items():
 rows.append([path(code)])
 texts.append(pair)
basecount=len(rows)
for i,pair in tr.items():
 rows.append([ref[i]])
 texts.append(pair)
v5start=len(rows)
for k,(i,ja,zh) in v5.items():
 rows.append([k]);texts.append((ja,zh))
import csv,hashlib,struct
sheet=json.load(open(root/'sheet.json'))
assets={};done={};same={};memo={};records=[];pics={}
def img(data):
 key=hashlib.sha256(data).hexdigest()
 if key not in assets:
  assets[key]='im'+str(len(assets))
  pics[assets[key]]='data:image/png;base64,'+base64.b64encode(data).decode()
 return assets[key]
for j,(k,*_) in enumerate(rows):
 src=z.read(k);dst=(root/'zh'/k).read_bytes()
 ja,zh=texts[j]
 assert memo.setdefault(ja.replace('|',''),zh.replace('|','').replace(' ',''))==zh.replace('|','').replace(' ',''),k
 assert same.setdefault(src,k)==k or done[same[src]][0]==dst
 if j<v5start:assert len(ja.split('|'))==len(zh.split('|'))
 assert zh and simp(zh)==zh,(k,zh)
 allowed=zh.replace('「タ行」','').replace('「タ」','') if k in (ref[108],ref[116]) else zh
 assert not re.search('[ぁ-ヿ]',allowed),k
 done[k]=(dst,ja,zh,'第五批' if j>=v5start else '第四批' if j>=basecount else '第三批' if j>=131 else '重做' if j<85 else '新增','')
assert len(done)==basecount+len(tr)+len(v5)
for k in z.namelist():
 if k.endswith('.png') and k not in done and (v:=same.get(z.read(k))):
  done[k]=(*done[v][:3],'第五批复用' if done[v][3]=='第五批' else '第四批复用' if done[v][3]=='第四批' else '第三批复用' if done[v][3]=='第三批' else '复用',v)
  f=root/'zh'/k;f.parent.mkdir(exist_ok=True,parents=True);f.write_bytes(done[k][0])
items=[]
with zipfile.ZipFile('jubeat-zh-v5.zip','w',zipfile.ZIP_DEFLATED) as out:
 for k in list(done)+[k for k in z.namelist() if not k.endswith('/') and k not in done]:
  src=z.read(k);idx,oldja,oldzh=sheet[k];w=ht=''
  if k.endswith('.png'):
   w,ht=struct.unpack('>II',src[16:24]);a=img(src);targets=[]
   if k in done:
    dst,ja,zh,status,parent=done[k]
    im=load(dst)
    assert im.size==(w,ht) and src!=dst and im.getextrema()[3][0]==load(src).getextrema()[3][0], k
    assert np.array(im)[:,:,3].max()>200
    def edges(t):
     a=np.array(t)[:,:,3];return np.concatenate([a[0],a[-1],a[:,0],a[:,-1]]).astype(int)
    assert np.all((edges(im)<128)|(edges(im)<=edges(load(src))+5)),k
    targets=[['内置汉化',img(dst)]]
    out.writestr(k,dst)
   else:
    ja=oldja or '';zh='';parent=''
    status=retain.get(src,'保留 · 空白或细线')
    if src not in retain:assert min(w,ht)<=5 or not load(src).getbbox(),k
   items.append([k,idx,ja.replace('|',' '),zh.replace('|',' ') if zh else status,[['原版资源',a]],targets])
  else:status='格式元数据';ja=zh=parent=''
  records.append([idx,k,w,ht,status,ja,zh,oldzh,parent,hashlib.sha256(src).hexdigest()])
with open('jubeat-inventory-v5.csv','w',encoding='utf-8-sig',newline='') as f:
 wr=csv.writer(f);wr.writerow(['原表行号','相对路径','宽','高','状态','原文（| 换行）','统一译文（| 换行）','原表参考','复用来源','原文件 SHA256']);wr.writerows(sorted(records))
assert len(items)==3632 and len(records)==3762
with zipfile.ZipFile('jubeat-zh-v5.zip') as f:
 assert not f.testzip() and set(f.namelist())==set(done)
 for k in f.namelist():assert f.read(k)==(root/'zh'/k).read_bytes()
assert all(done[k][0]==prev.read(k) for k in prev.namelist())
with zipfile.ZipFile('jubeat-delta-v5.zip','w',zipfile.ZIP_DEFLATED) as delta:
 for k in done:
  if k not in prev.namelist():delta.writestr(k,done[k][0])
with zipfile.ZipFile('jubeat-delta-v5.zip') as delta:
 assert not delta.testzip() and len(delta.namelist())==len(done)-len(prev.namelist())
priority={uu[i]:n for n,i in enumerate([1654,1537,163,2132,2039,2044,397,407,1658,2131,2051,2204,2136,105,0,277])}
items.sort(key=lambda x:(not (x[0] in done and done[x[0]][3].startswith('第五批')),priority.get(x[0],100),not bool(x[5])))
example=dict(rows=items,table='jubeat-inventory-v5.csv',sources=[['原版资源','d3.zip',len(items)],['内置汉化','jubeat-zh-v5.zip',len(done)]])
out=h
for name,value in [('draft',{k:d[3] for k,d in done.items()}),('example',example),('pics',pics)]:
 out=re.sub('const '+name+'=.*;',lambda m:'const '+name+'='+json.dumps(value,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+';',out,count=1)
out=out.replace('新增 35 张','V5 · 全资源对照').replace('待汉化 <span>','保留原图 <span>').replace('日文原版','原版资源').replace("location.protocol==='file:'&&await readScript('status')",'false').replace("'内置样图'","'离线对照'").replace('||syncOn));','||syncOn||!local));')
out=out.replace("card_entry:'刷卡与注册'","local_matching_select:'店内匹配',password_matching:'密码匹配',coin_info:'投币',jubility:'实力值',all_tune_result:'总结算',recommend:'推荐乐曲',smc_mm_hierarchy:'选曲导航',panel:'操作按键',jukebox:'玩法演示',card_entry_text_as:'刷卡与注册 · AS',card_entry:'刷卡与注册 · JA'").replace('本批译稿','处理方式').replace('表格原文','日文原文').replace("'<div class=\"sheet\"><span>表格译文</span>'+esc(x.g)","'<div class=\"sheet\"><span>'+(draft[x.k]?'统一译文':'原表参考')+'</span>'+esc(x.g)")
out=out.replace('表格按 A 列路径关联 F、G 列。保存 Excel 会更新文字，导出 PNG 后才会更新图片。双击 Start-50.cmd 可开启工程同步。单独打开 HTML 时可连接含 av、avby 等子目录的汉化文件夹。','已内置原包全部 PNG。保留原图包括图标、数字、占位、日语排序索引、艺名和游戏标识。连接目录后仅对照该目录的 PNG，断开即可恢复。搜索“第五批”“第四批”“第三批”“重做”“新增”或“复用”可筛选对应批次。').replace('，或运行 Start-50.cmd','').replace('搜索资源编号、译文或行号','搜索编号、译文、批次或行号').replace('名字','名字')
out=out.replace('同步开启时每 2 秒检查一次。按相对路径配对，重名时默认采用修改时间较新的贴图。压缩包使用包内时间。删除某个副本时，会显示其他来源的同名文件。','连接本地汉化目录后，每 2 秒按相对路径检查 PNG 变化。').replace('本次更新','目录更新')
out=out.replace("esc(x.id+'-'+l)","esc(x.k.split('/').pop().replace(/\\.png$/i,''))")
out=out.replace('size=30','size=24').replace('编号、译文、批次或行号','编号、译文或“第五批”')
out=out.replace('日文原文','原图文字或摘要').replace("'统一译文':'原表参考'","'统一译文':'保留说明'")
Path('jubeat-v5.html').write_text(out,encoding='utf8')
print(len(done),len(same),len(pics),collections.Counter(r[4] for r in records))

with zipfile.ZipFile('d3-简体中文.zip','w',zipfile.ZIP_DEFLATED) as dst:
 for k in z.namelist():dst.writestr(k,done[k][0] if k in done else z.read(k))
with zipfile.ZipFile('d3-简体中文.zip') as dst:
 assert dst.namelist()==z.namelist() and dst.testzip() is None
 for k in dst.namelist():assert dst.read(k)==(done[k][0] if k in done else z.read(k))
with open(root/'v5-paths.tsv','w',encoding='utf-8-sig',newline='') as f:
 wr=csv.writer(f,delimiter='\t')
 for k,(i,j,s) in v5.items():wr.writerow([i,k,j,s])

