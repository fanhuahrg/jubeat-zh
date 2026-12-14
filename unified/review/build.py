"""Build the self-contained local V5 proofreader from verified game resources."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import base64, csv, json, re
here=Path(__file__).resolve().parent
root=here.parents[1]
labels=dict(line.split(' ',1) for line in """achievement 成就
all_tune_result 全曲结算
card_entry 刷卡与登录
coin_info 投币提示
continue 续玩
demo 待机演示
difficulty_select 难度选择
emblem 徽章
game 游戏模式
game_over 游戏结束
get_item 获取物品
information 公告
jubility JUBILITY
jukebox 待机曲目
light_chat 快捷聊天
local_matching_select 店内匹配
logo 游戏标志
music_bar 乐曲栏
navi 向导
panel 操作按键
password_matching 密码匹配
play 游玩
player_information 玩家资料
recommend 推荐
result 单曲结算
select_genre 曲风选择
smc_mm 选曲菜单
smc_sm 选曲设置
stamp 集章
step_transition 流程提示
street 街区活动
system 系统提示
total_result 总成绩
total_reward 结算奖励
total_score_ranking 总分排名
tutorial 教程
warning 注意事项""".splitlines())
def category(path):
    name=re.sub(r'^tex_l44(?:avby|av)?_', '',path.split('/')[1])
    return next(v for k,v in labels.items() if name==k or name.startswith(k+'_'))
def digest(b):
    return sha256(b).hexdigest()
def js(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
pics={}
def pic(data):
    key=digest(data)
    if key not in pics:
        pics[key]=base64.b64encode(data).decode()
    return key
rows=[]
with ZipFile(root/'d3.zip') as orig, ZipFile(root/'jubeat-zh-v5.zip') as zh, (root/'jubeat-inventory-v5.csv').open(encoding='utf-8-sig',newline='') as f:
    table=csv.reader(f)
    next(table)
    for line,path,w,h,batch,ja,cn,ref,parent,sha in table:
        if not path.endswith('.png'): continue
        a=pic(orig.read(path))
        assert a==sha
        b=pic(zh.read(path)) if cn else ''
        rows.append(dict(row=int(line),path=path,w=int(w),h=int(h),batch=batch,ja=ja.replace('|','\n'),cn=cn.replace('|','\n'),group=category(path),original=a,translated=b,parent=parent))
    assert len(rows)==3632 and len(set(x['path'] for x in rows))==len(rows)
    assert {x['path'] for x in rows if x['cn']}==set(zh.namelist())
rows.sort(key=lambda x:(list(labels.values()).index(x['group']),x['row']))
template=(here/'template.html').read_text(encoding='utf-8')
output=root/'jubeat-review-v5.html'
html=template.replace('/*DATA*/',js(rows)).replace('/*PICS*/',js(pics))
output.write_text(html,encoding='utf-8')
print(output,len(rows),len(pics),output.stat().st_size)
