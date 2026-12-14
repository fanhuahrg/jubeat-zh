from check import *
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
 p=b.new_page(viewport=dict(width=1400,height=990))
 err=[]
 p.on('pageerror',lambda v:err.append(v))
 p.set_default_timeout(5000);p.goto((root/'jubeat-review-v6.html').as_uri(),timeout=25000)
 s=p.locator
 assert s('#total').inner_text()=='90'
 print(s('#title').inner_text(),s('#leftTitle').inner_text(),s('#zhTitle').inner_text(),s('#requested').inner_text())
 s('#swap').click()
 assert s('#leftTitle').inner_text()=='原图'
 s('#search').fill('2814')
 print(s('#pos').inner_text(),s('#title').inner_text(),s('#requested').inner_text())
 s('#swap').click()
 p.screenshot(path=str(work/'review.jpg'),quality=92)
 s('#suggest').fill('测试反馈')
 s('#exportBtn').click()
 with p.expect_download() as event:s('#download').click()
 a=json.loads(event.value.path().read_text(encoding='utf8'))
 print(a['format'],len(a['records']))
 rec=a['records'][0]
 assert rec['row']==2814 and rec['translationSha256']==hash((work/'2814.png').read_bytes())
 p.keyboard.press('Escape');s('#clear').click();s('#scope').select_option('translated')
 assert s('#total').inner_text()=='1136'
 s('#scope').select_option('all');assert s('#total').inner_text()=='3632'
 print(p.evaluate("""async()=>{let bad=[];for(const r of rows.filter(r=>r.old)){for(const h of [r.old,r.original,r.translated]){let im=new Image();im.src=imageSrc(h);await im.decode();if(im.naturalWidth!==r.w||im.naturalHeight!==r.h)bad.push(r.row)}}return bad}"""),err)
 b.close()
