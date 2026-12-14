from scan4 import *
ref=ref+[k for k in pending if 'result_text_ja' in k and k not in ref]
tr={int(t[0]):t[1:] for line in (root/'v4.tsv').read_text(encoding='utf8').splitlines() if (t:=line.split('\t'))}
for j in range(4):
 num=str(j+1)
 tr[140+j]=['NEXTパネルをタッチすると、'+num+'人でプレーを開始します。','点击 NEXT 按键，开始 '+num+' 人游戏。']
 tr[144+j]=[num+'人でプレーします。',num+' 人游玩。']
for j in range(7):
 for n in (181+j,199+j):tr[n]=list(v3['M'+str([76,72,79,80,77,78,75][j])])
 tr[181+j]=[s.replace('|','') for s in tr[181+j]]
for j,term in enumerate(('NO GRAY','ALL YELLOW','FULL COMBO','EXCELLENT')):
 tr[301+2*j]=[term+'を達成する','达成 '+term]
 tr[302+2*j]=[term+'を達成','已达成 '+term]
if __name__=='__main__':
 print(len(tr))
 for i in [13,24,32,34,35,37,38,41,57,58,59,60,62,63,64,65,67,68,69,99,100,101,133,136,140,150,153,154,156,157,163,171,172,179,196,316,317]:
  im=original(ref[i]);a=np.array(im);w,h=im.size
  print(i,im.size,im.getpixel((int(w*.1),int(h*.49))),bands(np.where((a[:,:,:3].min(2)>165)&(a[:,:,3]>145),1,0))[:6])
 for i in [59,60,62,63,64,65,99,100,101,133,156,157,196,140]:
  im=original(ref[i]);a=np.array(im);print(i,'x',bands((mask(im,1)>.48).T)[:12])

