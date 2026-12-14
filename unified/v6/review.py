from build import *
from importlib.util import module_from_spec, spec_from_file_location
# Share V5's gallery categories, without running its packaging stage.
srcCode=(here.parent/'review/build.py').read_text(encoding='utf-8').split('rows=[]')[0]
helpers={'__file__':str(here.parent/'review/build.py')}
exec(srcCode,helpers)
pic,js,category=[helpers[s] for s in ('pic','js','category')]
pics=helpers['pics']
items=[]
with zipfile.ZipFile(root/'jubeat-zh-v6.zip') as zh,(root/'jubeat-inventory-v6.csv').open(encoding='utf-8-sig') as f:
 rr=csv.reader(f);next(rr)
 for line,path,w,h,batch,ja,cn,ref,parent,sha in rr:
  if not path.endswith('.png'):continue
  original=pic(src.read(path))
  assert original==sha
  i=int(line)
  row=dict(row=i,path=path,w=int(w),h=int(h),batch=batch,ja=ja.replace('|','\n'),cn=cn.replace('|','\n'),group=category(path),original=original,translated=pic(zh.read(path)) if cn else '',parent=parent)
  if i in ids:
   old=feedback.get(i,{})
   row.update(old=pic(base.read(path)),oldText=rows[i][6].replace('|','\n'),reason=old.get('note') or ('建议译文：'+old['suggestion'] if old else '与反馈中的日版贴图相同，已同步修订'))
  items.append(row)
items.sort(key=lambda x:(not x.get('old'),x['row']))
assert sum('old' in r for r in items)==90 and len(items)==3632
h=(here.parent/'review/template.html').read_text(encoding='utf8')
h=h.replace('V5','V6').replace('jubeat-review-v5/1','jubeat-review-v6/1').replace('jubeat.proof.v5.1','jubeat.proof.v6.1')
h=h.replace('<option value="translated">','<option value="changed">本次修订</option><option value="translated">').replace("['translated','kept','all']","['changed','translated','kept','all']")
h=h.replace("a==='all'||(a==='translated')===!!r.cn","a==='changed'?!!r.old:a==='all'||(a==='translated')===!!r.cn")
h=h.replace('<span class="lang">JA</span><h3>原图</h3>','<button class="link" id="swap">切换</button><h3 id="leftTitle">原图</h3>')
h=h.replace('<small>原文</small><p id="ja"','<small id="previous">原文</small><p id="ja"')
h=h.replace('<section class="box edit">','<div id="requested" style="border-left:3px solid #6c90ff;padding:8px 12px;margin:0 0 12px;background:#e7edfb;white-space:pre-wrap;overflow-wrap:anywhere"></div><section class="box edit">')
h=h.replace('function display(){',"""
let showOld=true;
function leftPanel(){
 const r=current,old=showOld&&r.old;
 $('swap').hidden=!r.old;
 $('swap').textContent=old?'看原图':'看 V5';
 $('before').src=imageSrc(old?r.old:r.original);
 $('leftTitle').textContent=$('viewA').textContent=document.querySelector('label[for=mix]').textContent=old?'V5 旧图':'原图';
 $('ja').textContent=old?r.oldText:(r.ja||'请对照原图');
 $('previous').textContent=old?'上版简中译文':'原文';
 $('requested').hidden=!r.reason;
 $('requested').textContent='上次反馈　'+(r.reason||'');
}
$('swap').onclick=()=>{showOld=!showOld;leftPanel()};
function display(){""").replace("$('cnLabel').textContent=r.cn?", "leftPanel();$('cnLabel').textContent=r.cn?")
h=h.replace("'简中译图'","'V6 译图'").replace('r.row,r.path,r.ja,r.cn,r.batch','r.row,r.path,r.ja,r.cn,r.batch,r.reason,r.oldText')
h=h.replace('/*DATA*/',js(items)).replace('/*PICS*/',js(pics))
(root/'jubeat-review-v6.html').write_text(h,encoding='utf8')
print('review',len(items),len(pics))
