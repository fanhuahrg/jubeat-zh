from check import *
credits=json.loads((here/'contact.local.json').read_text(encoding='utf8'))
changes={n:r['suggestion'].strip().replace('\n','|') for n,r in feedback.items() if r['suggestion'].strip()}
changes.update({1643:'PJ 对战|下个奖励|获得点赞|赞|道具|距领取还差|赞',2246:'游玩次数|排行榜',2247:'下载次数|排行榜',2248:'点赞数|排行榜',1417:'社交音乐',3254:'换手机前|请记下！',3352:'换手机前|请记下！'})
for n in (2812,2814,2815):changes[n]=rows[n][6]+'|'+'|'.join(credits)
def target(n):return changes.get(n,rows[n][6])
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
  p=b.new_page(viewport=dict(width=1350,height=120))
  js=(here/'layout.js').read_text(encoding='utf8')
  seen={}
  for n in ids:
   z=rows[n];k=z[1]
   if z[9] not in seen:
    seen[z[9]]=base64.b64decode(p.evaluate(js,dict(n=n,src=uri(src.read(k)),prev=uri(base.read(k)),cn=target(n),credits=credits)))
   (work/f'{n}.png').write_bytes(seen[z[9]])
  render(p,True);b.close()
 print(len(seen),len(ids))
