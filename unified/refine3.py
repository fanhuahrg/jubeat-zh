from pathlib import Path
p=Path('unified/v3.py')
s=p.read_text(encoding='utf8').replace('def generate(code):',Path('unified/custom.txt').read_text(encoding='utf8')+'\ndef generate(code):').replace(' if n<114:return button',' if n in (115,208,251,252,254,256):return custom(im,n,lines)\n if n<114:return button')
s=s.replace('dx=xx-99.5;dy=yy-99.5','dx=xx-(100 if n==73 else 97);dy=yy-(99.5 if n==73 else 95.5)').replace('dx*2','dx*1.87').replace('dy*2','dy*1.89').replace('**.5-50','**.5-49.5')
s=s.replace('if not hole[yy,xx]:continue','if n==73 and not hole[yy,xx]:continue').replace('for yy in range(79,122):','for yy in range(77,124):')
p.write_text(s,encoding='utf8')
