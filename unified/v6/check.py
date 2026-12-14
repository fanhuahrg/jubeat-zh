from pathlib import Path
import hashlib,zipfile,csv,json,base64,sys
from playwright.sync_api import sync_playwright
here=Path(__file__).resolve().parent
root=here.parents[1]
work=here/'out'
work.mkdir(exist_ok=True)
src=zipfile.ZipFile(root/'d3.zip')
base=zipfile.ZipFile(root/'jubeat-zh-v5.zip')
rows={int(r[0]):r for r in list(csv.reader((root/'jubeat-inventory-v5.csv').open(encoding='utf-8-sig')))[1:]}
file=here/'revisions.json'
f=json.loads(file.read_text(encoding='utf-8-sig'))
feedback={x['row']:x for x in f['records']}
assert len(feedback)==len(f['records'])==88 and f['format']=='jubeat-review-v5/1'
def hash(b):return hashlib.sha256(b).hexdigest()
for n,rec in feedback.items():
 r=rows[n];k=r[1]
 assert rec['path']==k and hash(src.read(k))==r[9]==rec['sourceSha256'] and hash(base.read(k))==rec['translationSha256'] and rec['currentTranslation']==r[6].replace('|','\n')
ids=sorted(set(feedback)|{3207,3208})
def uri(b):return 'data:image/png;base64,'+base64.b64encode(b).decode()
def render(p,new=False):
 groups=[[203,264,275,326,330,334,390,595,602,704,709,721,722],[382,384,385,398,436,572],[858,898,1048,1345,1479,1415,1416,1417,1442,1445,1453,1454,1455,1460,1463,1510,1529,1534],[1643,1668,1736,2132,2186,2218,2222,2239,2240,2241,2242,2243,2246,2247,2248,2348],[2444,2529,2688,2700,3254,3277,3305,3306,3467,3470,3580],[2812,2814,2815]]
 for i,group in enumerate(groups):
  out='<style>*{margin:0}body{background:#282430;color:#fe7;font:16px monospace}section{display:grid;align-items:center;justify-items:center;grid-template-columns:55px 1fr 1fr;border-bottom:2px solid #999;background:#273341}section:nth-child(2n){background:#43394c}img{max-width:100%;max-height:290px;object-fit:contain}</style>'
  for n in group:
   r=rows[n];k=r[1];w,h=map(int,r[2:4]);imgs=[src.read(k),(work/f'{n}.png').read_bytes() if new else base.read(k)]
   out+='<section><div>'+str(n)+'</div>'+''.join(f'<img width="{min(640,w*2 if w<=190 else w)}" src="{uri(a)}">' for a in imgs)+'</section>'
  p.set_content(out);p.wait_for_load_state('load');p.screenshot(path=str(work/('after' if new else 'before'))+str(i)+'.jpg',quality=96,full_page=True)
if __name__=='__main__':
 print(len(feedback),len(ids))
 for n in [709,1643,2246,2247,2248,2444,3580,3254,3470,275,2814,2812]:print(n,feedback[n]['note'],feedback[n]['suggestion'],rows[n][6])
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
  p=b.new_page(viewport=dict(width=1350,height=120))
  render(p,len(sys.argv)>1);b.close()
