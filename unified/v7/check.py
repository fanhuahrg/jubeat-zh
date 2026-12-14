from pathlib import Path
import hashlib,zipfile,csv,json,base64,sys
from playwright.sync_api import sync_playwright
here=Path(__file__).resolve().parent
root=here.parents[1]
work=here/'out'
work.mkdir(exist_ok=True)
src=zipfile.ZipFile(root/'d3.zip')
base=zipfile.ZipFile(root/'jubeat-zh-v6.zip')
rows={int(r[0]):r for r in list(csv.reader((root/'jubeat-inventory-v6.csv').open(encoding='utf-8-sig')))[1:]}
file=here/'revisions.json'
f=json.loads(file.read_text(encoding='utf-8-sig'))
feedback={x['row']:x for x in f['records']}
assert len(feedback)==len(f['records'])==12 and f['format']=='jubeat-review-v6/1'
def hash(b):return hashlib.sha256(b).hexdigest()
for n,rec in feedback.items():
 r=rows[n];k=r[1]
 assert rec['path']==k and hash(src.read(k))==r[9]==rec['sourceSha256'] and hash(base.read(k))==rec['translationSha256'] and rec['currentTranslation']==r[6].replace('|','\n')
shas={rows[n][9] for n in feedback}
sync=[n for n,r in rows.items() if r[9] in shas and n not in feedback]
warn=[2812,2814,2815]
ids=sorted(set(feedback)|set(sync)|set(warn))
def uri(b):return 'data:image/png;base64,'+base64.b64encode(b).decode()
def render(p,new=False,bg='#262e38'):
 groups=[[326,595,602,1460],[2218,2222,3277,3305,3352,3467]]
 for i,group in enumerate(groups):
  out='<style>*{margin:0}body{background:'+bg+';color:#aaa;font:14px monospace}section{display:grid;align-items:center;justify-items:center;grid-template-columns:42px 1fr 1fr;border-bottom:1px solid #999;padding:6px 0}img{max-width:100%}</style>'
  for n in group:
   r=rows[n];k=r[1];w,h=map(int,r[2:4]);imgs=[src.read(k),(work/f'{n}.png').read_bytes() if new else base.read(k)]
   out+='<section><div>'+str(n)+'</div>'+''.join(f'<img width="{min(510,w*2)}" src="{uri(a)}">' for a in imgs)+'</section>'
  p.set_content(out);p.wait_for_load_state('load');p.screenshot(path=str(work/('after' if new else 'before'))+str(i)+'.jpg',quality=100,full_page=True)
if __name__=='__main__':
 print('verified',list(feedback),'sync',sync)
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
  p=b.new_page(viewport=dict(width=1440,height=50))
  render(p,len(sys.argv)>1);b.close()
