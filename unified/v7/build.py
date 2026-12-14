from check import *
changes={n:rows[n][6].replace('贴图汉化  V6','贴图汉化  V7') for n in warn}
def target(n):return changes.get(n,rows[n][6])
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
  p=b.new_page(viewport=dict(width=1080,height=100))
  js=(here/'layout.js').read_text(encoding='utf8')
  seen={}
  for n in ids:
   z=rows[n];k=z[1]
   donor={326:330,397:330,2218:2212,2222:2226}.get(n)
   if z[9] not in seen:
    seen[z[9]]=base64.b64decode(p.evaluate(js,dict(n=n,src=uri(src.read(k)),prev=uri(base.read(k)),cn=target(n),donor=uri(src.read(rows[donor][1])) if donor else None)))
   (work/f'{n}.png').write_bytes(seen[z[9]])
  render(p,True);b.close()
 print(len(seen),len(ids))
