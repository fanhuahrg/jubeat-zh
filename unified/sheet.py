from base import *
from simplified import simp
import glob,openpyxl
w=openpyxl.load_workbook(glob.glob('*.xlsx')[0],read_only=True,data_only=True)
sheet={str(r[0]).replace(chr(92),'/'):[i,r[5],simp(r[6])] for i,r in enumerate(w.active.iter_rows(max_row=5000,values_only=True),1) if r[0]}
if __name__=='__main__':
 print(len(sheet),collections.Counter('blank' if not v[2] else 'slash' if v[2]=='/' else 'zh' for k,v in sheet.items() if k.endswith('.png')))
 for i,(k,*_) in enumerate(rows):print(i,sheet.get(k))
 json.dump(sheet,open('unified/sheet-current.json','w'))
