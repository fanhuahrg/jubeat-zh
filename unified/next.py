from base import *
from pathlib import Path
s=json.load(open('unified/sheet.json'))
more=[k for k in s if k.endswith('.png') and k not in {r[0] for r in rows} and re.search('(difficulty_select|tutorial|game_over|total_reward|emblem|card_entry)_text_ja/',k) and original(k).width>5 and s[k][2]!='/']
b=Image.new('RGB',(1120,((len(more)+1)//2)*56),'#303640')
for i,k in enumerate(more):
 t=original(k);t.thumbnail((505,55));x=i%2*560;y=i//2*56;ImageDraw.Draw(b).text((x,y),str(i),'#ee7');b.paste(t,(x+32,y),t)
b.save('unified/next.png');json.dump(more,open('unified/next.json','w'))
