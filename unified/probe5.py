from inspect5 import *
import csv
data=list(csv.reader(open('jubeat-inventory-v5.csv',encoding='utf-8-sig')))[1:]
print('untranslated ja text',[(r[1],r[5]) for r in data if not r[6] and re.search('[ぁ-ヿ]',r[5])][:30])
print('stale',set(k.relative_to(root/'zh').as_posix() for k in (root/'zh').rglob('*.png'))-set(zipfile.ZipFile('jubeat-zh-v5.zip').namelist()))
print('duplicates',len(set(r[1] for r in data)),len(data))
print([s[:300] for s in h.splitlines() if ('未' in s or '缺' in s or '汉化图' in s or '图像' in s) and len(s)<2000][:12])
print([(k,original(uu[k]).size) for k in [347,1657]])
from qa5 import proof
proof([188,399,547,865],'last',1080)
