from all4 import *
from v4 import place,cyan,white,grad
from simplified import simp
from PIL import ImageChops
W=(255,255,255);B=(0,0,0);gold=(255,201,113);ice=(195,227,230)
gl=(cyan,.82,2.1);strong=(cyan,1.3,4);warm=((255,150,50),.9,2.1)
new={};build=__name__=='__main__'
def start(i):
 global o,w,h0,idx,src
 idx=i;src=original(uu[i]);o=src.copy();w,h0=o.size
def fill(x,y,r,b,c=(0,0,0,0)):o.paste(c,(x,y,r,b))
def strip(x,y,r,b,side=None):
 a=np.array(o)
 if side is None:grad(a,x,r,y-1,b)
 elif type(side)==int:a[y:b,x:r]=a[y:b,side:side+1]
 else:a[y:b,x:r]=np.rint(np.linspace(a[y:b,side[0]],a[y:b,side[1]],r-x,axis=1))
 o.paste(Image.fromarray(a))
def put(s,x,y,size,lim,col=white,glow=gl,align='c',wt=485,stroke=None):
 if build:place(o,s,x,y,size,lim,wt,col,align,glow,stroke)
def line(s,y,ht,lim=None,x=None,**kw):put(s,w//2 if x is None else x,y,ht,lim or w-4,**kw)
def block(s,y,pitch,ht,lim=None,x=None,**kw):
 for j,t in enumerate(s.split('|')):line(t,y+pitch*j,ht,lim,x,**kw)
def save(ja,zh):
 if not build:return
 assert idx not in new and zh and not re.search('[ぁ-ヿ]',zh),(idx,zh)
 assert simp(zh)==zh,(idx,zh,simp(zh))
 k=uu[idx];new[idx]=[ja,zh]
 f=root/'zh'/k;f.parent.mkdir(exist_ok=True,parents=True);o.save(f)
def flat(i,ja,s,ht,col=white,glow=gl,wt=485):
 start(i);fill(0,0,w,h0);line(s,h0//2,ht,w-4,col=col,glow=glow,wt=wt);save(ja,s)
for i,name in enumerate(['EXCELLENT','FULL COMBO','NO GRAY','ALL YELLOW']):
 start(i);x=(316,326,291,326)[i];strip(x,142,x+97,185,x+98)
 put('达成！',x+46,167,18,82,W,gl,wt=540);save(name+'を達成！',name+' 达成！')
for i in (65,1174):flat(i,'円','日元',11,W,((40,239,111),1,2),590)
start(75);strip(4,62,144,85);line('六出花',73,15,122,col=W,glow=((36,175,235),1.5,2),wt=610);save('アルストロメリア','六出花')
start(105)
# Recover the parchment around the lettering from neighbouring clean rows.
for x,y,r,b in [(231,87,424,110),(239,132,341,150),(7,233,438,252),(65,254,390,276)]:strip(x,y,r,b)
brown=(99,60,32)
put('巴比伦的旅人们',326,98,15,184,brown,None,wt=425)
put('限时 jbox',245,141,10,90,brown,None,'l')
line('开启限时 PREMIUM jbox（10 连），或首次单抽限时 PREMIUM jbox，',242,11,424,col=brown,glow=None)
put('必得',137,263,15,33,(233,120,5),None,'r',710);put('上图中的 1 个 EMBLEM 部件。',141,263,12,260,brown,None,'l')
save('バビロニアの旅人たち｜期間限定 jbox｜期間限定PREMIUM jbox(10回)、または初回の期間限定PREMIUM jbox(1回)で上記EMBLEMの中から必ず1パーツGETできます。','巴比伦的旅人们 · 限时 jbox|开启限时 PREMIUM jbox（10 连），或首次单抽限时 PREMIUM jbox，|必得上图中的 1 个 EMBLEM 部件。')
start(121);fill(0,34,w,h0);block('限时 jbox|需使用 PASELI|支付。',45,16,13,101,14,align='l');save('期間限定jboxはPASELIを使用します。','限时 jbox 需使用 PASELI 支付。')
start(122);strip(23,26,160,63);strip(50,83,130,112,(49,131));line('限时 jbox',45,15,125,col=W,glow=strong,wt=650);line('已结束',101,11,105,glow=None);save('期間限定jbox|終了','限时 jbox|已结束')
for i,j,s in [(123,'出現率UP EMBLEM LIST','概率提升的 EMBLEM'),(127,'ご利用条件等','使用条款等'),(131,'EMBLEM出現割合','EMBLEM 出现概率')]:
 start(i);cut=113 if i==131 else 85;fill(cut,0,w,h0);o.paste(src.crop((cut-68,0,cut-40,80)).transpose(Image.Transpose.FLIP_LEFT_RIGHT),(cut,0));put(s,189 if i==131 else 170,40,14,145 if i==131 else 167,W,(cyan,1.65,8));save(j,s)
start(124);strip(232,22,530,45,(228,532));line('点击 BACK 按键返回 jbox 选择界面。',31,12,416);save('BACKパネルを押すとjbox選択画面へ戻ります。','点击 BACK 按键返回 jbox 选择界面。')
start(125)
for y,s in [(130,'概率提升的 EMBLEM'),(200,'普通 EMBLEM')]:
 strip(42,y-7,166,y+8,39);put(s,161,y,10,119,white,None,'r')
strip(27,281,174,371,25)
s='同一稀有度内的各款|EMBLEM 出现概率相同。|普通 EMBLEM 从所有款式中|抽取，也包括本次出现概率|提升的款式。'
block('|'.join(s.split('|')[:2]),293,13,10,143,34,glow=None,align='l');block('|'.join(s.split('|')[2:]),331,13,10,143,34,glow=None,align='l')
save('出現率UP EMBLEM｜通常 EMBLEM｜レアリティ内の各EMBLEMの出現割合は均一です。通常EMBLEMは、出現率UP EMBLEMを含めた全種類から排出されます。','概率提升的 EMBLEM|普通 EMBLEM|'+s)
start(126);fill(0,0,198,h0);fill(211,0,w,h0);put('首次单抽限时 PREMIUM jbox 时，',196,10,10,191,align='r');put('必得 1 个带有此图标的 EMBLEM 部件。',213,10,10,263,align='l')
save('初回の期間限定PREMIUM jbox(1回)では、Pアイコンがついたものの中から必ず1パーツGETできます。','首次单抽限时 PREMIUM jbox 时，必得 1 个带有 P 图标的 EMBLEM 部件。')
start(128);fill(0,0,w,224)
s='限时 jbox 使用说明|· 限时 jbox 中可购买的 EMBLEM 部件（以下简称“物品”）由科乐美街机游戏株式会社（以下简称“本公司”）销售。|  如对物品有疑问，请联系 KONAMI 客服中心。|· 物品仅可用于 jubeat 系列街机游戏及相关网络服务（以下简称“相关内容”）。|· 在购买页面点击 NEXT 按键即完成支付。付款后，恕不接受因个人原因提出的退货或退款申请。|· 本公司可能暂停或终止提供与物品或相关内容有关的服务。|  如你丢失与物品关联的游戏数据，将无法恢复使用该物品。|  如因上述原因无法使用物品，你无权向本公司提出任何索赔。|依据《特定商业交易法》公示的信息'
for j,t in enumerate(s.split('|')):put(t,16 if not t.startswith(' ') else 27,24 if j==0 else 209 if j==8 else 34+j*19,19 if j in [0,8] else 12,705,white,None,'l',420)
save('期間限定jbox ご利用案内｜アイテムの販売・利用範囲・決済・返品・サービス終了とデータ紛失について｜特定商取引法に基づく表示',s)
flat(129,'期間限定jboxをご利用いただくには、ご利用規約に同意いただく必要があります。','使用限时 jbox 前，请先同意使用条款。',15,gold,None,640)
flat(130,'パネルをもう一度押して閉じる','再次点击按键关闭',14,gold,None,560)
start(132);strip(50,21,491,79,47);s='购买时，系统会从你的 PASELI 余额中自动扣款。|付款完成后，商品将立即发放。|本商品限时销售，销售时间以顶部横幅为准。|鉴于本服务的性质，使用后无法取消或解除交易。'
block(s,29,14,10,434,59,align='l',glow=None);save('商品購入時のお支払いと即時提供、期間限定販売、キャンセル・解除不可について',s)
start(135);fill(0,0,w,18);line('概率提升',10,11,111);save('出現率UP EMBLEM LIST','概率提升的 EMBLEM')
flat(136,'EMBLEM出現割合','EMBLEM 出现概率',12);flat(137,'ご利用条件等','使用条款等',12)
start(162)
strip(433,27,479,49)
put('是什么',456,41,12,42,W,gl)
for x,y,r,b,side in [(257,64,512,96,246),(136,199,639,248,118),(241,263,596,296,616)]:strip(x,y,r,b,side)
line('－代表你的专属标志－',84,15,275);line('组合不同部件，打造自己的原创 EMBLEM 吧！',210,13,493);line('开启 jbox 即可获得部件。',233,13,495);put('请点击 NEXT 按键。',394,280,18,309)
save('EMBLEMとは？｜あなたを象徴するもの｜パーツを組み合わせてオリジナルのEMBLEMを作成しましょう。パーツはjboxをオープンすると手に入れることができます。NEXTパネルをタッチしてください','EMBLEM 是什么|代表你的专属标志|组合不同部件，打造自己的原创 EMBLEM 吧！|开启 jbox 即可获得部件。|请点击 NEXT 按键。')
start(163);strip(245,77,681,117,210);strip(274,142,698,192);strip(297,195,703,233)
put('送给你的特别礼物！',464,96,23,397,W,gl,wt=650)
put('每个 jbox 内含 1 个 EMBLEM 部件。',281,157,12,414,align='l');put('游玩 jubeat 积攒 jbox 点数，即可开启。',281,177,12,414,align='l')
put('NORMAL 和 PREMIUM',299,212,12,149,gold,gl,'l',580);put('可获得的部件稀有度不同。',453,212,12,241,align='l')
save('あなたにスペシャルプレゼント！｜jboxには、EMBLEMパーツが1個入っています。jubeatをプレーしてjbox pieceをためることでオープンできます。NORMALとPREMIUMがあり、手に入るパーツのレアリティが異なります。','送给你的特别礼物！|每个 jbox 内含 1 个 EMBLEM 部件。|游玩 jubeat 积攒 jbox 点数，即可开启。|NORMAL 和 PREMIUM 可获得的部件稀有度不同。')
start(164);strip(130,13,640,48,(119,647));line('要返回 jbox 选择界面，请点击 BACK 按键。',30,14,543,glow=None);save('jbox選択画面へ戻る場合は、BACKパネルを押してください。','要返回 jbox 选择界面，请点击 BACK 按键。')
start(165);strip(22,123,142,146,19);line('无法选择。',134,13,117,glow=None);save('選択できません。','无法选择。')
for i,(ja,s) in enumerate([('他のjboxをオープンする','开启其他|jbox'),('もう一度同じjboxをオープンする','再次开启|同一个|jbox'),('いずれかのパネルを選択してNEXTパネルをタッチしてください。','请选择任一按键，|然后点击|NEXT 按键。'),('ご利用条件に同意します','同意|使用条款'),('ご利用条件に同意しません','不同意|使用条款'),('期間限定PREMIUM jboxをオープンする','开启限时|PREMIUM jbox'),('期間限定PREMIUM jboxをオープンする','开启限时|PREMIUM jbox'),('期間限定COIN jboxをオープンする','开启限时|COIN jbox')],166):
 start(i);fill(0,0,w,h0);dy=16 if i==168 else 19
 block(s,h0//2-dy*s.count('|')/2,dy,12 if i==168 else 14 if i>=171 else 16,w-8,glow=gl if i<171 else ((66,249,124),.94,2));save(ja,s)
start(277);strip(35,32,95,50,(34,95));put('乐动魔方',65,41,12,57,W,gl);save('ユビート','乐动魔方')
flat(280,'チュッチュ♪マチュピチュ','啾啾♪马丘比丘',11,W,None,420)
for i in [*range(311,319),1229,1780,1884]:
 start(i);fill(0,0,w,h0,src.getpixel((0,0)));ja,s={1229:('マーカー描画用','绘制音符标记用'),1780:('アリーナ期間','竞技场活动期'),1884:('住所','地址')}.get(i,('ヒント書き出し'+str(i-310),'导出提示 '+str(i-310)))
 line(s,h0//2,17 if i==1229 else 10,w-5,col=B,glow=None,wt=590);save(ja,s)

names="""スミス 史密斯
マリン 玛琳
メット 梅特
ガウ 加乌
カペリ 卡佩利
ハング 汉格
ストロー 斯特罗
ボニー 邦妮
サンバ 桑巴
ペタ 佩塔
チューリ 丘莉
トーピー 托比
ニグニグ 尼格尼格
ハロ 哈洛
ジェント 杰特
ツイニー 特维妮
ボブ 鲍勃
ポンパ 蓬帕
トラン 特兰
トラン 特兰
ツマブキ 旋钮君
バビロン 巴比伦
バビロン 巴比伦
セブン 塞文
セブン 塞文
セブン 塞文
コアコア 可可
コアコア 可可
コアコア 可可
ビュン 咻咻
ビュン 咻咻
ビュン 咻咻
ルナ 露娜
ソル 索尔
ランソウル 兰索尔
スミス 史密斯
スミス 史密斯
スミス 史密斯
スミスとコタロー 史密斯与小太郎
ミカガミ 水镜
ミリティクス 米利提克斯
コツコツ 嗒嗒
プリンピー 普琳比
ローラーボーイ 轮滑小子
ジャンピング　ジャック 弹跳杰克
アルモ 阿尔莫
トンガリ 尖尖
サン・ダル　ブラザーズ 凉鞋兄弟
プレイヤー 祈愿者
サム 萨姆
アイシー 艾希
トギー 托吉
ラミー 拉米
ポップクン 泡普君
ポップクン 泡普君
ランディー 兰迪
ドリー 多莉
コニー 柯妮
オトベア 音熊
オトベア 音熊
コンシェルジュ 向导""".splitlines()
minis=[i for i,k in enumerate(uu) if i>390 and 'CHARA_NAME_MINI' in k]
for i,pair in zip(minis,names,strict=True):
 ja,s=pair.split(' ')
 start(i-1);half=min(64,len(ja)*6+3);fill(300-half,56,300+half,72)
 put(s,300,64,9,half*2,W,gl,wt=575);save(ja,s)
 start(i);trans=not src.getpixel((0,0))[3];y=15 if i<510 or 690<=i<=771 or i==863 else 10
 fill(0,0,w,y+6,src.getpixel((0,0)));put(s,60,y,9,108,ice if trans else W,None if trans else gl,wt=595);save(ja,s)
stories="""398 Welcome to Ave.! 欢迎来到大道！
407 陽気なハミングが評判のMARINE。今日も明日も明後日も、浜辺でレッツハミング。 玛琳以欢快的哼唱|闻名。今天、明天、|后天，都来海边一起|哼歌吧！
415 METのそばにトラブルあり。自身もトラブルメーカーの自覚があるらしい。 梅特走到哪儿，|麻烦就跟到哪儿。|他好像也知道自己|是个麻烦制造者。
423 今は険しいGAUの表情だが普段はとっても優しい顔で笑ってくれる。 别看加乌现在一脸|严肃，平时他对你|笑起来可温柔了。
431 育てた花全てが同じ色になるCAPELI。今日もまた、花の世話に没頭している。 卡佩利种的花全是|同一种颜色。今天|也一心扑在照料|花草上。
439 怖がられないようにこっそりと笑顔の練習をするHUNG。表情はまだ硬い。 为了不吓到别人，|汉格偷偷练习微笑。|不过，表情还是|有点僵硬。
447 店番中のSTRAWはいつも揺れているが、これに釣られてお客さんがやってくる。 斯特罗看店时总是|摇来晃去。客人们|正是被这摇摆的|样子吸引来的。
455 なんでもできると思われているBONNYだが、ちょっぴり苦手なこともある。 大家都觉得邦妮|无所不能。其实她|也有些不太拿手|的事。
463 SUNVAの肉球はほかほかぷにぷに。地面をふみふみしながら、リベンジに燃えている。 桑巴的肉垫又暖|又软。它一边踩着|地面，一边卯足了|劲儿要扳回一局。
471 PETAからは歯車の軋む音がするが、このヒラヒラの中は絶対に見せてもらえない。 佩塔身上传来齿轮|吱嘎声，可它说什么|也不肯让人看看|飘带下面藏着什么。
479 TULIの趣味は写真を撮ること。ふわふわの毛がレンズにかかるのがたまにキズ。 丘莉喜欢拍照。|唯一的烦恼是，|蓬松的毛有时会|挡住镜头。
487 TOPEEが今一番ほしいものは、探検家見習いバッチ。スタンプ30個でもらえるらしい。 托比现在最想要|见习探险家徽章。|听说集齐30枚印章|就能拿到。
495 NIGNIGに「おはよう」というと「おやすみ」と返ってくる。一緒にいると眠くなる。 跟尼格尼格说早安，|它却回你一句晚安。|和它待在一起，|你也会犯困。
511 どんぶらこ is here. 随波漂来的家伙|到啦！
520 神出鬼没なTWINY。気づいたらいなくなってる。 特维妮神出鬼没，|一不留神就没了|踪影。
529 いつもポーカーフェイスのBOB。虫が出た時だけ大騒ぎするから面白い。 鲍勃总是面无表情，|唯独见到虫子时|会大呼小叫，|真有意思。
538 POMPAの体は伸縮自在。雨の日は何故かテンションが高い。 蓬帕的身体能自由|伸缩。不知为什么，|每到雨天就特别|兴奋。
594 SEVENが遊んだ後はキレイな虹がかかるらしい。 据说塞文玩过的|地方，会出现一道|美丽的彩虹。
619 CoreCoreが怒るとコラコラ！って言うんだって。 听说可可生气时|会嚷嚷：“喂喂，|不许这样！”
627 ご飯とパフェ食べたから超幸せ 吃完饭又吃了份|芭菲，太幸福啦！
644 BYUNが今日も元気に空を飛ぶ！ 咻咻今天也精神|十足地翱翔天际！
652 ひんやりクールでナイスなヤツ。 冰冰凉凉，酷劲|十足的好伙伴。
661 ひりひりホットでナイスなヤツ。 热辣滚烫，活力|十足的好伙伴。
670 クールでホットなベストコンビ。 又酷又火热的|最佳拍档。
679 KAC(2023)の曲を解禁できます！ 可解锁 KAC（2023）|的乐曲！
691 Welcome to beyond the Ave.! 欢迎来到|beyond the Ave.！
700 MIKAGAMIは雨の日に現れる。その表情は、見た人の心を映し出す鏡だという。 水镜在雨天出现。|据说它的表情就像|一面镜子，映照出|看它的人心中所想。
708 鋼の心臓を持つ戦士、MILITIX。その炎は誰がために燃えるのか。 拥有钢铁之心的|战士米利提克斯，|心中的火焰究竟|为谁而燃？
716 夜中にコツコツと音がしたら彼の仕事。靴のメンテナンスをしているらしい。 半夜听见嗒嗒声？|那是嗒嗒在工作。|听说他正在保养|鞋子。
724 PRINPYは甘えん坊。いつもご主人様のバレエシューズを盗んで困らせている。 普琳比最爱撒娇。|总是偷走主人的|芭蕾舞鞋，让主人|头疼不已。
732 今日も限界を超える爆走ROLLER-BOY！酔い止めの薬を飲んでいる。 轮滑小子今天也在|全速狂飙，挑战极限！|他可是提前吃了|晕车药的。
740 ジャンプ世界記録の保持者、JUMPING JACK！髪型のセットに2時間かけている。 弹跳杰克保持着|跳跃世界纪录！|光是打理发型就得|花上两个小时。
748 運命は、定められるものではない。ARMOは自らの道を切り開いていく。 命运并非早已注定。|阿尔莫要靠自己|开辟前进的道路。
756 TONGARIはブーツをみがいて街へ行く。トンガリ具合に強いこだわりがある。 尖尖擦亮靴子上街|去了。对鞋尖到底|有多尖，他可是|非常讲究的。
764 仲良し兄弟のサンダル。世界一周旅行をするのが夢。がんばって貯金している。 感情要好的凉鞋|兄弟梦想着环游|世界，正在努力|存钱。
772 あなたの世界がいつも穏やかでありますように 愿你的世界|永远安宁。
780 油をさすのも忘れて踊り続けよう 尽情跳舞吧，|跳到连上油这事|都忘掉！
789 ファッショニスタのICY。美味しさとオシャレさの両立にこだわっている。 时尚达人艾希|坚持要让美味与|时髦兼得。
798 トゲトゲボディを持つTOGYの目はいつでも風船にくぎづけ！ 浑身是刺的托吉，|眼睛总是紧盯着|气球不放！
807 LAMYの頭にくっついている浮き輪は広大な海原をともに旅する大事な友達。 拉米头上的游泳圈|是它的好朋友，|陪它一起遨游|辽阔的大海。
827 日光浴が大好きなLANDY。こんがりボディが魅力的。 兰迪最爱晒太阳。|一身小麦色的肌肤|格外迷人。
836 DOLYはいつでもアツアツ。麺の硬さは気分で変わる様子。 多莉总是热气腾腾。|面条是软是硬，|似乎全看心情。
844 あのコもCONYでこのコもCONY。CONYはどこまでも繋がっている。 那颗是柯妮，这颗|也是柯妮。柯妮们|一路相连，一直|延伸到远方。
864 CONCIERGEがあなたのbeyondライフをサポート。オススメの曲をご提案します。 向导陪你畅游|beyond 的世界，|为你推荐合适的|乐曲。"""
for row in stories.splitlines():
 n,story=row.split(' ',1);split=re.search(r' (?=[\u4e00-\u9fff])',story);ja,s=story[:split.start()],story[split.end():]
 start(int(n));fill(0,10,w,h0-10);block(s,h0//2-6.4*s.count('|'),12.8,10,w-13,7,align='l',glow=((54,228,240),.87,1.65),wt=460);save(ja,s)
for i,name in [(546,'beatmania IIDX'),(557,'SOUND VOLTEX'),(566,'DanceDanceRevolution'),(816,"pop’n music"),(853,'GITADORA')]:
 start(i);fill(0,10,w,h0-10);s='可解锁|'+name+'|的热门乐曲！';block(s,25,13,10,106,7,align='l');save(name+'で人気の楽曲が解禁できます！',s)

start(952);strip(272,61,326,79);put('收藏乐曲',300,70,10,46,W,((235,118,10),1.3,2));save('コレスキ？','收藏乐曲')
for i,ja,s in [(976,'このプレーで獲得したemo','本次游玩|获得的 emo'),(1042,'次の個人報酬まで','距下次个人奖励'),(1043,'あと','还差'),(1049,'称号','称号'),(1050,'称号パーツ','称号部件'),(1053,'ゆびベル','jubibell'),(1055,'マーカー','音符标记'),(1056,'楽曲','乐曲'),(1057,'プレー背景','游戏背景')]:
 start(i);x=28 if i>=1049 else 0;fill(x,0,w,h0,(255,0,0,128))
 block(s,h0//2-8*s.count('|'),16,10 if x or i==1042 else 13,w-x-2,(w+x)//2,col=(131,14,25) if x else (250,93,1) if i==976 else (255,151,151),glow=None);save(ja,s)
start(1046);fill(8,124,79,143,(255,0,0,128));put('获得还差',13,134,8,66,(255,119,5),None,'l');save('GETまであと','获得还差')
start(1537)
for box in [(42,29,685,81,35),(243,91,689,147,228),(92,238,633,273,83),(277,339,505,358,543)]:strip(*box)
put('长按分类按键与通关标记',360,54,23,592,W,(cyan,1.3,7),wt=570)
put('长按',267,109,14,32,gold,gl,'l',610);put('右上角带有标记的分类按键，',302,109,14,372,align='l');put('即可查看该分类中已通关的谱面数量。',267,130,14,412,align='l')
strip(494,180,542,191,486);put('通关谱面数',519,186,6,43,W,None)
put('标记颜色',217,255,15,86,gold,gl,wt=600);put('随该分类下所有谱面的通关状态而变化。',268,255,15,384,align='l');put('点击 NEXT 按键关闭说明',282,349,11,253,align='l')
save('カテゴリパネル長押し表示とクリアマークについて｜右上にマークがついているカテゴリパネルを長押しすると対象カテゴリ内のクリア譜面数が確認できます。カテゴリ内の全譜面クリア状況によってマークの色が変わります。NEXTパネルを押して説明を閉じる','长按分类按键与通关标记|长按右上角带有标记的分类按键，即可查看该分类中已通关的谱面数量。|标记颜色随该分类下所有谱面的通关状态而变化。|点击 NEXT 按键关闭说明')
for i in [1653,1654,1655,1656,1668,1669]:
 start(i);fc=i>=1668;one=i in (1655,1656)
 ys=[95,128,182,202,261] if fc else [67,100,177,None,232] if one else [64,97,173,192,240]
 if fc:
  ja='フルコンチャレンジ楽曲を'+('追加する' if i==1668 else '選びなおす')
  ja+='｜'+('チャレンジ楽曲をプレーすると、jwattが獲得できます。' if i==1668 else '現在追加されているフルコンチャレンジ楽曲はリセットされます。')+'追加した楽曲はこの1プレーのみ有効です。次のプレーからはリセットされます。追加対象楽曲は、e-amusementサイトの全収録楽曲ページで確認してください。曲数のパネルを選択してNEXTパネルをタッチしてください。'
  parts=['添加 FULL COMBO 挑战乐曲' if i==1668 else '重新选择 FULL COMBO 挑战乐曲','游玩挑战乐曲即可获得 jwatt。' if i==1668 else '当前已添加的 FULL COMBO 挑战乐曲将被重置。','添加的乐曲仅在本局有效，下次游玩时将重置。','可在 e-amusement 网站的全部收录乐曲页面查看可添加的乐曲。','请选择乐曲数量，然后点击 NEXT 按键。']
 else:
  ja='EXPERT OPTIONを追加する｜HAZARD / MATCHING'+(' / RANDOM' if i%2==0 else '')+('｜1TUNE目のみ' if not one else '')
  parts=['添加 EXPERT OPTION','可设置以下选项。','添加的选项仅在本局有效，下次游玩时将重置。','仅可在第 1 首时添加选项，从第 2 首起无法再添加。','请选择 EXPERT OPTION 按键，然后点击 NEXT 按键。']
 for j,(y,t) in enumerate(zip(ys,parts)):
  if not y:continue
  if j in [2,3]:
   strip(117,y-8,656,y+8,658);put(t,120,y,11,525,(255,105,116),None,'l',630)
  else:
   dy=[23,15,0,0,17][j];strip(35,y-dy,665,y+dy,32);line(t,y,[23,15,0,0,16][j],616,col=W,glow=strong if j==0 else gl)
 if not fc:parts.insert(2,'HAZARD / MATCHING'+(' / RANDOM' if i%2==0 else ''))
 if one:parts.pop(-2)
 save(ja,'|'.join(parts))
for i in range(1658,1668):
 start(i);j=(i-1658)%5;match=i>=1663
 level=['1、2、3','4、5、6','7、8','9、10','全部'][j]
 s='优先沿用当前筛选条件，|从'+('全部' if j==4 else '等级为 '+level+' 的')+'乐曲中|'+('优先选择可匹配的乐曲。' if match else '随机选择乐曲。')
 strip(76,193,285,243,(73,287));block(s,203,15,11,210,82,col=W,glow=warm if not match else ((55,177,255),1.1,2),align='l')
 save('現在の絞り込みを優先して'+('全' if j==4 else 'LEVEL:'+level+'の')+'楽曲の中から'+('マッチングを優先して' if match else 'ランダムに')+'選択します。',s)
flat(1670,'獲得済みアイテムは、BONUS TUNE GAUGEに変更されています。','已获得的物品会自动转换为 BONUS TUNE 能量。',9,white,None,400)
for i in range(1688,1698):
 start(i);n=i-1688 or 1
 if i in (1689,1697):
  fill(0,0,217,53);s='今日已全部完成' if i==1689 else '点亮数量不限！';put(s,110,27,21,200);save('本日分コンプリート' if i==1689 else '点灯制限ナシ！',s)
 else:
  fill(119,16,161,48);fill(190,16,214,48);put('还差',142,32,15,35);put('个',201,32,15,18);save('TODAY あと'+str(n)+'個','TODAY 还差 '+str(n)+' 个')
start(1701);fill(20,0,w,28);fill(20,40,w,h0)
for y,s in [(11,'乐曲'),(23,'乐曲（随机）'),(47,'称号')]:put(s,22,y,8,72,white,None,'l')
save('楽曲｜楽曲（ランダム）｜BONUS TUNE GAUGE｜称号','乐曲|乐曲（随机）|BONUS TUNE GAUGE|称号')
start(1708);fill(0,0,w,32);line('点亮★就能获得物品♪',20,14,232,glow=None);save('★を点けてアイテムGET♪','点亮★就能获得物品♪')
for i,ja,s in [(1714,'e-amusement passを使うとjubeatがもっと楽しくなります。','使用 e-amusement pass，|享受更多 jubeat 乐趣。'),(1715,'お手持ちの交通・流通系ICカードや電子マネー対応の携帯電話もe-amusement passとして使用できます。','交通卡、购物用 IC 卡，以及支持电子货币的手机，|也可作为 e-amusement pass 使用。')]:
 start(i);fill(0,0,w,h0);block(s,17 if i==1714 else 9,28 if i==1714 else 17,19 if i==1714 else 13,w-21);save(ja,s)
for i,(ja,s) in enumerate([('プレー結果を保存できます。','可以保存|游戏成绩。'),('EMBLEMを保存できます。','可以保存|EMBLEM。'),('Total jubilityを保存できます。','可以保存|总 jubility。'),('ゲーム内イベントに参加できます。','可以参加|游戏内活动。')],1716):
 start(i);strip(42,116,159,160,44);block(s,128,18,14,127);save(ja,s)
start(1720);strip(220,15,550,70,200);line('通信失败。',43,25,338,col=(239,38,52),glow=None);save('通信に失敗しました。','通信失败。')
for i,ja,s in [(1722,'称号','称号'),(1723,'称号パーツ','称号部件'),(1726,'ゆびベル','jubibell'),(1727,'jbox piece','jbox 点数'),(1729,'マーカー','音符标记'),(1731,'楽曲','乐曲'),(1733,'プレー背景','游戏背景')]:
 start(i);fill(0,43,w,h0);line(s,50,10,61,col=W,glow=(cyan,1.5,3),wt=590);save(ja,s)
flat(1745,'今回のプレーで獲得したアイテム','本次游玩获得的物品',15)
start(1746);fill(1,5,134,45,(41,41,41));block('持有单色部件时，|游玩指定乐曲|10 次',17,11,8,121,5,col=W,glow=None,align='l')
save('モノクロパーツを所持した状態で該当曲10回プレー','持有单色部件时，游玩指定乐曲 10 次')
for i,ja,s in [(1767,'早い','过早'),(1768,'遅い','过晚')]:
 start(i);strip(40,27,120,77,26);line(s,50,23,73,col=(255,118,0),glow=None,wt=560,stroke=((32,81,108),2));save(ja,s)
start(1771);fill(0,0,w,h0);put('带有此图标的乐曲',6,28,15,289,gold,None,'l',560);put('会出现长按标记。',6,52,15,326,align='l');put('选曲时请留意！',6,76,15,303,align='l')
save('ホールドマーカーはこのマークが付いている楽曲に出現します。選曲の参考にしてください！','带有此图标的乐曲|会出现长按标记。|选曲时请留意！')
start(1772);fill(298,234,480,292,W);put('替换用贴图',389,254,11,180,B,None);save('差し替え用テクスチャ','替换用贴图')
for i,loc in enumerate(['澳大利亚、新西兰及亚洲地区|（日本、中国大陆和韩国除外）','日本','韩国'],1773):
 start(i);fill(0,88,w,315,W);line('警告',131,19,135,col=B,glow=None,wt=775)
 s='本游戏仅限在'+loc+'销售和使用。|本游戏包含的全部作品（包括角色美术作品和音乐）、|商标及其他财产的相关权利归各自的权利人所有。|严禁在上述地区以外使用本游戏。'
 block(s,235-13*s.count('|'),26,17,683,col=B,glow=None,wt=409)
 save(['WARNING · Australia, New Zealand and Asia excluding Japan, mainland China and South Korea','警告・日本国内での使用及び販売に限定','WARNING · South Korea'][i-1773],'警告|'+s)

for i in [2037,2038,2095,2096]:
 start(i);fill(0,0,w,h0);first=i in [2037,2095];s='请投入' if first else '枚代币。'
 put(s,w-(13 if i==2095 else 6) if first else 14,26 if i>=2095 else 12,20 if i>=2095 else 18,w-10,white,strong if i>=2095 else gl,'r' if first else 'l');save('コインを' if first else '枚投入してください。',s)
for i,ja,s in [(2039,'e-amusement passをタッチしてください。','请将 e-amusement pass|靠近读卡区。'),(2040,'e-amusement passを使用せずにプレーします。','不使用 e-amusement pass|直接游玩。')]:
 start(i);y=56 if i==2039 else 30;strip(18,y-13,182,y+31,16);block(s,y,17,13,168,glow=strong);save(ja,s)
for i,ja,s in [(2041,'注意 連続した番号（0000、1111～9999）は登録できません。','注意　不能使用四位相同的数字（0000、1111 至 9999）。'),(2042,'注意 数字はランダムで表示されます。','注意　数字将随机排列。')]:
 start(i);fill(23,0,w,h0);put(s,26,12,13,396,align='l');save(ja,s)
for i in (2043,2059):
 start(i);fill(30,0,w,h0)
 s='为显示排行榜和游戏所需信息，你输入的玩家名可能会在|jubeat 游戏画面、本公司网站、电脑软件以及本集团的|e-amusement 相关手机应用中公开。|请勿输入姓名、电话号码、电子邮箱地址等可识别个人身份的信息。'
 block(s,27,22,13,587,33,align='l',wt=430)
 save('Entered player names are used for ranking and game play purposes. Please do not enter personal information.' if i==2043 else '入力されたプレーヤー名はランキングやゲームプレーに必要な表示のため公開される可能性があります。個人を特定できるものを入力しないようにお願いします。',s)
start(2044);fill(0,0,w,35);fill(79,35,393,61);fill(25,61,441,174)
s='e-amusement pass 使用说明|关于卡号（用户代码）|若 e-amusement pass 损坏或遗失，|或需将游戏数据转移至新卡、|更改密码等，|都需要提供卡号（用户代码）。|请务必提前记下卡号。'
for j,(t,y) in enumerate(zip(s.split('|'),[16,50,77,96,115,134,157])):line(t,y,[17,14,13,13,13,13,17][j],308 if j==1 else 402,col=gold if j==6 else white,glow=None if j==6 else gl,wt=585 if j in [0,6] else 470)
save('e-amusement passに関するご案内｜カードナンバー（ユーザーコード）について｜破損、紛失、データ引継ぎや暗証番号変更等の場合に必要となりますので必ずメモしておいてください。',s)
start(2045);strip(8,2,304,18,305);put('这张 e-amusement pass 的卡号（用户代码）',14,10,10,281,align='l');save('このe-amusement passのカードナンバー（ユーザーコード）','这张 e-amusement pass 的卡号（用户代码）')
start(2046);fill(0,0,w,h0);put('在 e-amusement 网站办理数据转移、更改密码等业务时，',14,13,11,470,align='l');put('需要提供卡号（用户代码），',14,27,11,180,align='l');put('请务必提前记下卡号。',183,27,11,274,gold,None,'l',590);save('e-amusementサイトにてデータ引継ぎ、暗証番号変更等のサービスをご利用いただく際にカードナンバー（ユーザーコード）が必要となりますので必ずメモしておいてください。','在 e-amusement 网站办理数据转移、更改密码等业务时，|需要提供卡号（用户代码），请务必提前记下卡号。')
start(2047);fill(7,0,139,24);put('e-amusement 网站',13,12,11,121,align='l');save('e-amusementサイト','e-amusement 网站')
start(2048);strip(24,24,99,51,(22,100));put('换手机前',54,30,10,63,wt=655);put('请记下！',52,43,12,67,wt=670);save('機種変更の前にメモ！','换手机前请记下！')
for i,ja,s in [(2049,'のデータ取得に失敗しました。EDIT譜面をプレーできない場合があります。','数据获取失败，可能无法游玩 EDIT 谱面。'),(2050,'はメンテナンス中です。ただいまEDIT譜面をプレーできません。','正在维护，暂时无法游玩 EDIT 谱面。')]:
 start(i);fill(149,0,w,h0);put(s,155,18,12,439,align='l');save('jubeat Lab.'+ja,'jubeat Lab. '+s)
start(2051);fill(0,0,w,178);fill(260,178,420,202);fill(29,202,650,241);fill(0,252,w,320)
s='为了让所有玩家都能愉快游玩，|请勿进行以下不当行为。|· 输入违反公序良俗的文字或言辞|· 诽谤或中伤其他玩家|· 故意切断电源、断开网络等，|  以逃避保存游戏成绩|· 其他妨碍游戏公平的行为|如本公司认定存在不当行为，可能会在未经你同意的情况下|采取修改或删除游戏数据等措施，敬请理解。|关于数据丢失|因线路故障等原因造成的数据丢失，|设置游戏机、e-amusement pass 售卡机等设备的店铺及本公司概不负责。|你同意以上内容吗？|请选择一项，然后点击 NEXT 按键。'
for j,(t,y) in enumerate(zip(s.split('|'),[15,37,62,78,94,110,126,148,164,189,210,227,275,303])):
 bullet=2<=j<=6;clr=gold if bullet or 9<=j<=11 else white
 put(t,181 if j==5 else 161 if bullet else 340,y,[15,15,12,12,12,12,12,11,11,13,12,12,23,11][j],375 if bullet else 151 if j==9 else 617,clr,None if clr==gold else gl,'l' if bullet else 'c',580 if j<7 or j in [9,12] else 475)
save('すべてのプレーヤーに楽しく遊んでいただくため、以下の不適切行為を禁止いたします。｜データ消失について｜上記内容に同意いただけますか？',s)
start(2052);fill(29,27,226,63,W);block('本店设有|PASELI 充值机。',36,16,13,191,34,align='l',glow=None,col=(0,181,85));save('このお店にはPASELIチャージ機があります。','本店设有|PASELI 充值机。')
for i in [2053,2054,2055]:
 start(i);name='CREDIT' if i==2053 else 'PASELI';s='使用 '+name+' 开始游戏'
 fill(28,103,296,126);line(s,115,16,253,col=W if i!=2055 else (151,181,182),glow=[warm,((45,246,136),1,2),gl][i-2053]);save(name+'を使用してスタート',s)
start(2056);fill(44,4,260,32,B);block('为电子货币 PASELI 充值后|即可选择此项。',11,14,11,205,47,align='l');save('電子マネー「PASELI」をチャージすると選択できるようになります。','为电子货币 PASELI 充值后|即可选择此项。')
start(2057);strip(29,21,146,99);block('使用 PASELI|更容易积攒|jbox 点数！',40,19,13,114,36,align='l',glow=strong);save('PASELIだとjbox pieceがたまりやすい！','使用 PASELI|更容易积攒|jbox 点数！')
start(2058);fill(0,0,w,h0);line('已注册新的 e-amusement pass。',17,14);line('首次游玩免费！',46,21,col=gold,glow=None,wt=570);save('e-amusement passを新規登録しました。初回プレーのため無料でスタートします。','已注册新的 e-amusement pass。|首次游玩免费！')
for i in range(2097,2109):
 start(i)
 if i<=2098:
  strip(6,6,482,33,5);s='在线更新已就绪。重启机台后即可完成更新。';put(s,13,19,12,458,W,None,'l',425,(B,1))
  ja='Ready for Online update. Update will be completed after restarting the machine.' if i==2097 else 'オンラインアップデートの準備が整いました。再起動するとバージョンアップが完了します。'
 else:
  n=(i-2099)//2;left=26 if n>=2 else 8
  strip(left,5,472,21,471);strip(5,24,474,51,475)
  title=['本地模式运行中','离线模式运行中','服务器维护中','需要确认 e-amusement 服务状态','正在检查网络连接'][n];body='暂时无法使用 e-amusement pass 和 e-amusement 服务。'
  if n==3:body+='|请联系店员重启机台。'
  put(title,left+1,13,11,430,W,None,'l',435,(B,1));block(body,31 if n==3 else 38,13,11,459,10,col=W,glow=None,align='l',wt=435,stroke=(B,1))
  ja=(['Local Mode','Offline Mode','Offline for server maintenance','Checking e-amusement availability','Checking network connection'][n] if i%2 else ['ローカルモードで運営中','オフラインモードで運営中','サーバーメンテナンス中','e-amusement 利用確認が必要です','ネットワーク接続状況確認中'][n]);s=title+'|'+body
 save(ja,s)
flat(2109,'e-amusement passを読み取り部分にタッチしてください。','请将 e-amusement pass 靠近读卡区。',20,W,strong)
flat(2110,'をタッチしてください。','请点击。',20,W,strong)
start(2111);strip(39,53,163,130);block('请投入|代币。',79,26,17,112,glow=strong);save('コインを投入してください。','请投入|代币。')
for i in [2112,2113,2114]:
 start(i);strip(12,47,755,113);ink=(1,56,69)
 if i==2112:
  put('本店即将打烊，将于',367,68,19,300,ink,None,'r',400);put('时',435,68,19,23,ink,None);put('分',508,68,19,23,ink,None)
  line('停止运行《jubeat beyond the Ave.》。',94,19,col=ink,glow=None,wt=410);save('閉店準備のため、　時　分にて「jubeat beyond the Ave.」の運営を終了いたします。','本店即将打烊，将于　时　分|停止运行《jubeat beyond the Ave.》。')
 else:
  s='本店即将打烊，《jubeat beyond the Ave.》已停止运行。' if i==2113 else '今日营业已结束，感谢光临。';line(s,80,20,col=ink,glow=None,wt=405)
  save('閉店準備のため、「jubeat beyond the Ave.」の運営を終了いたしました。' if i==2113 else '本日は閉店いたしました。御来店ありがとうございました。',s)
for i,(ja,s) in enumerate([('まもなく閉店いたします。※プレーをお控えください。','本店即将|打烊。|※ 请勿开始|新的游戏。'),('まもなく閉店いたします。※プレーできません。','本店即将|打烊。|※ 暂时无法游玩。'),('現在、どなたでもプレーできます。','目前所有|玩家均可|游玩。'),('現在開催中の期間限定jbox','正在开放的|限时 jbox'),('コインを入れずにまずはタッチ！','先别投币，|请先刷卡！'),('新規登録 初回プレー無料！','新用户注册|首次游玩|免费！'),('このお店にはPASELIチャージ機があります。','本店设有|PASELI 充值机。')],2115):
 start(i);a,b,x0,x1=[(30,128,8,150),(16,137,16,143),(16,137,16,143),(60,99,34,146),(35,79,11,147),(39,76,5,154),(63,128,9,150)][i-2115];strip(x0,a,x1,b)
 for j,t in enumerate(s.split('|')):
  y=[[47,71,99,115],[40,62,91],[60,80,100],[70,90],[49,67],[52,65,59],[83,106]][i-2115][j]
  ht=[[18,18,12,12],[17,17,11],[15]*3,[13,13],[14,14],[11,11,23],[14,14]][i-2115][j]
  put(t,89 if i==2118 else 114 if i==2120 and j==2 else 41 if i==2120 else 80,y,ht,69 if i==2120 else 102 if i==2118 else 125,W,strong if ht>12 else gl,wt=555)
 save(ja,s)
for i in (2122,2123):
 start(i);fill(114,0,w,h0);s='可用' if i==2122 else '不可用';put(s,148,36,14,61,W,((0,184,66) if i==2122 else (255,33,5),1.7,1.5),wt=735);save('PASELI 使用'+('可能' if i==2122 else '不可'),'PASELI '+s)
flat(2128,'制作・著作 株式会社コナミアーケードゲームス','制作及版权　科乐美街机游戏株式会社',9,(166,118,62),None)

def clean_card(x,y,r,b,sample=2130):
 o.paste(blankcard.crop((x,y,r,b)),(x,y))
for i in range(2130,2148):
 start(i)
 def card(s,y,ht=11,lim=220,x=190,col=W):put(s,x,y,ht,lim,col,warm,wt=475)
 if i==2130:
  strip(62,158,317,222);blankcard=o.copy()
  card('欢迎来到',179,20);card('jubeat beyond the Ave.',206,18,251);save('Welcome to jubeat beyond the Ave.!','欢迎来到 jubeat beyond the Ave.！')
 if i==2131:
  clean_card(87,202,297,308);s='乐曲分为 COMMON 和|PICK UP 两类。|每类中 jubility 最高的|前 30 张谱面称为|TARGET MUSIC。'
  for t,y in zip(s.split('|'),[216,231,261,276,291]):put(t,99,y,11,197,W,warm,'l')
  save('楽曲はCOMMONとPICK UPの2種類に分かれています。それぞれの枠の中でjubilityの高い方から30番目までの譜面がTARGET MUSICと呼ばれます。',s)
 if i in [2132,2133,2139,2140,2141]:
  n=[2132,2133,2139,2140,2141].index(i);sort=n in [1,3,4]
  key=['TARGET MUSIC','jubility','本周推荐','乐曲名','等级'][n];head=('排序' if sort else '分类')+'按键'
  s=['可以查看被选为|TARGET MUSIC 的谱面。','按 jubility 从高到低排序。','可以查看本周推荐乐曲。|快来看看吧！','按乐曲名的五十音顺序排列。','按乐曲等级排序。'][n]
  clean_card(69,82,311,111);clean_card(70,118,312,143);clean_card(66,260,316,304)
  card('【'+head+' / '+key+'】',96);card('长按' if sort else '点击一次',133,11,85,126);card('显示'+head,133,11,95,254)
  if n in [2,3]:
   strip(218,170,291,215)
   card(key,190,11,74,254)
  for j,t in enumerate(s.split('|')):card(t,275+j*16)
  save(['カテゴリパネル／TARGET MUSIC','ソートパネル／jubility','カテゴリパネル／今週のオススメ','ソートパネル／楽曲名','ソートパネル／LEVEL'][n],head+' / '+key+'|'+('长按' if sort else '点击一次')+'|显示'+head+'|'+s)
 if i==2134:
  clean_card(110,69,272,113);clean_card(108,244,274,303)
  card('HARD MODE 标记',83,col=(255,145,145));card('表示已开启该模式！',98)
  s='开启 HARD MODE 时，|这里会显示该模式下的|游戏分数。';block(s,260,15,11,157,115,col=W,glow=warm,align='l')
  save('HARD MODEマークが設定中の目印！HARD MODE設定中はHARD MODEプレー時のスコアが表示されます。','HARD MODE 标记表示已开启该模式！|'+s)
 if i in [2135,2136,2137,2138]:
  ja,s,y,x=[('SETTINGではマーカーや背景、HARD MODEの切り替えやコンボ表示の有無など様々な設定ができます。','在设置中，可更换音符标记|和游戏背景、切换 HARD MODE，|还可选择是否显示连击数等。',235,95),('腕前をあらわすTOTAL jubilityがあがるとプレーヤーネームのカラーが変化！最上位の「GOLD」を目指してみよう！','随着代表实力的总 jubility 提升，|玩家名的颜色也会改变！|向最高级的金色发起挑战吧！',223,74),('オンラインマッチング中に1～4のパネルを同時に押すと「ゆびベル」が鳴ります。','在线匹配时，|同时按下图中 1～4 号按键，|即可响起 jubibell。',246,106),('マッチングした相手から自分の解禁していない称号や楽曲を伝導してもらえることがあります。','匹配对手有时会通过传导，|把你尚未解锁的称号或乐曲|分享给你。',246,97)][i-2135]
  clean_card(49 if i==2136 else 84,y-13,330 if i==2136 else 303,y+50)
  block(s,y,15,11,380-2*x,x,col=W,glow=warm,align='l');save(ja,s)
 if 2142<=i<=2146:
  rare=i==2145;clean_card(103,76 if rare else 108,281,111 if rare else 143);card('今日 jubeat 运势',96 if rare else 125,14,183)
  if rare:
   strip(58,113,322,201)
   card('银河',141,31,239);card('审判',180,31,239)
  word=['小吉','中吉','大吉','大吉','末吉'][i-2142];save('今日のjubeat運 '+('ぎゃらくてぃかじゃっじめんと' if rare else '')+word,'今日 jubeat 运势|'+('银河审判|' if rare else '')+word)
 if i==2147:
  clean_card(100,262,280,303);card('来玩 jubeat 吧！',280,14,183);save('Let’s your jubeat!','来玩 jubeat 吧！')
start(2175);o.paste(src.crop((51,157,157,174)),(157,157));put('本次游玩的乐曲',210,165,9,101,gold,warm);save('今回プレーした楽曲','本次游玩的乐曲')
start(2204);strip(33,31,328,66,329);strip(57,68,333,92,330);line('想去哪条街散步？',51,22,282,col=gold,glow=strong);put('请在下方屏幕选择，然后点击 NEXT 按键。',60,80,11,269,W,strong,'l');save('どの通りを散策しますか？下画面から選択してNEXTパネルをタッチしてください。','想去哪条街散步？|请在下方屏幕选择，然后点击 NEXT 按键。')
for i in [2330,2331]:
 start(i);fill(53,18,481,41,B);fill(27,88,485,289,B)
 if i==2330:
  s='当前软件版本无法运行|· 请更新至最新版本。|· 如果正在下载在线更新，|  请等待更新完成提示出现后|  再重启机台。|详情请参阅使用说明书。';ja='このバージョンのソフトは稼働できません｜最新のソフトバージョンにして下さい。オンラインアップデートダウンロード中の場合は、完了メッセージが出た後、再起動して下さい。詳しくは取扱説明書をお読みください。'
 else:s='正在检查网络连接|· 暂时无法游玩。';ja='ネットワーク状況確認中｜只今プレーはできません。'
 for j,t in enumerate(s.split('|')):put(t,54 if not j else 47 if j>2 else 31,[30,99,119,139,160,274][j],20 if not j else 18,421,W,None,'l',425)
 save(ja,s)

# Translate functional labels. Keep the English identifiers referenced by prompts.
for i,ja,s,ht in [(25,'GET ITEM','获得物品',10),(26,'TOTAL jubility','总 jubility',10),(27,'LIGHT CHAT','轻松聊天',10),(35,'LEVEL','等级',10),(36,'LEVEL','等级',9),(215,'NEWS','新闻',14),(216,'MUSIC','乐曲',14),(217,'EVENT','活动',14),(218,'CAMPAIGN','特别活动',14),(228,'COMMON MUSIC','COMMON 乐曲',10),(229,'PICK UP MUSIC','PICK UP 乐曲',10),(260,'TOTAL jubility UP','总 jubility 提升',32),(384,'RESULT','结算',36),(385,'FINISH CONVERT','转换完成',42),(386,'BOOST MISSION','加速任务',10),(387,'MESSAGE','消息',11),(867,'LOCAL MATCHING','店内匹配',39),(905,'START!','开始！',17),(908,'CANCEL','取消',17),(913,'START!','开始！',21),(926,'PASSWORD MATCHING','密码匹配',34),(931,'PLEASE WAIT...','请稍候…',12),(932,'PLEASE WAIT','请稍候',23),(934,'CLEARED','已通关',32),(935,'SAVED','已保存',32),(936,'FAILED','失败',32),(1063,'LEVEL × RATING','等级 × RATING',10),(1065,'EDIT','自制谱面',10),(1068,'PJ REWARD','PJ 奖励',11),(1231,'CLOSE','关闭',14),(1483,'OPTION','游戏选项',13),(1484,'MATCHING','匹配',13),(1487,'TARGET SCORE','目标分数',13),(1489,'PASSWORD MATCHING','密码匹配',12),(1490,'LEVEL','等级',12),(1493,'ON','开启',12),(1494,'OFF','关闭',12),(1501,'BEST SCORE','最佳分数',12),(1507,'ALL','全部',12),(1508,'SPLIT','分区',12),(1525,'ALL RATING :','全部 RATING：',11),(1764,'TOTAL SCORE RANKING','总分排名',36),(1803,'coming soon','敬请期待',15),(2206,'UNLOCK MUSIC','解锁乐曲',28),(2207,'CONGRATULATIONS! YOU EARNED A NEW TUNE!','恭喜获得新乐曲！',8)]:
 start(i);ht=min(h0-4,ht)
 if i in [905,908,913]:
  a=mask(src,71);m=typeset(s,ht,480,108,85);b=np.zeros_like(a);y=(h0-ht)//2;x=(w-m.shape[1])//2;b[y:y+ht,x:x+m.shape[1]]=m;o=effect(src,a,b,0)
 else:
  c=(255,103,126) if i==936 else (251,197,102) if i in (2206,2207) else (30,135,209) if i==1803 else W
  g=None if i in [35,36,386,931,932,1525,1803,2206,2207] else ((221,31,73),1.5,4) if i==936 else ((255,255,255),.7,3) if i in [25,26,27,260] else (cyan,1.25,6) if ht>=20 else gl
  fill(0,0,w,h0)
  if i in (934,935,936):
   shadow=Image.new("RGBA",o.size);place(shadow,s,w//2,46,ht,w-10,525,B,'c',glow=(B,1.8,3));o.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(2)))
   c=(255,225,231) if i==936 else W
  if i in (867,926,1764):g=(cyan,1.45,12)
  line(s,h0//2,ht,w-6,col=c,glow=g,wt=650 if i in [931,932] else 465)
 save(ja,s)
for i in [909,910,911,912]:
 start(i);ja,s=[('BACK','返回'),('CANCEL','取消'),('SKIP','跳过'),('SETTING','设置')][i-909]
 y=53 if i==912 else 19;fill(0,y-15,w,h0);put(s,60,y,16,93,(79,79,79),((36,33,31),1,3));save(ja,s)
start(30);fill(155,0,652,h0);put('是否继续？',402,78,59,476,W,(cyan,1.25,13));save('CONTINUE?','是否继续？')
start(48)
for x,s in [(131,'300 点数'),(529,'1500 点数')]:fill(x-80,24,x+4,41);put(s,x,31,10,78,gold,None,'r')
save('300 pieces / 1500 pieces','300 点数 / 1500 点数')
start(185);strip(105,188,395,221,(104,396));put('恭喜！',250,208,19,234,W,warm);save('CONGRATULATIONS!','恭喜！')
start(273);fill(44,0,216,33);line('总 jubility',18,18,154,glow=strong);save('TOTAL jubility','总 jubility')
for i,cname in enumerate(['黄绿色','绿色','浅蓝色','蓝色','蓝紫色','紫色','粉色','橙色','金色'],261):
 start(i);a=np.array(src);c=tuple(int(x) for x in a[224:265,200:425,:3].max(axis=(0,1)))
 neon=tuple(int(x) for x in a[453,482,:3])
 strip(163,172,505,312)
 for s,y,ht,wt in [('下一种颜色',221,16,455),(cname,256,28,760)]:
  shadow=Image.new('RGBA',o.size);place(shadow,s,204,y+13,ht,285,wt,(3,6,12),glow=((0,0,0),1.5,4));o.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(3)));put(s,204,y,ht,285,c,(neon,2,7),'l',wt)
 save('NEXT COLOR IS '+['YELLOW GREEN','GREEN','LIGHT BLUE','BLUE','VIOLET','PURPLE','PINK','ORANGE','GOLD'][i-261],'下一种颜色|'+cname)
start(970);fill(53,0,w,h0);put('点',78,13,10,24);save('+ ten','+ 点')
start(989);fill(112,0,w,22);put('经验',146,12,12,38,gold,None,'r');save('Exp.','经验')
start(966);strip(21,83,139,105);put('BONUS TUNE 能量',80,94,9,113,W,((225,95,184),1.25,2));save('BONUS TUNE GAUGE','BONUS TUNE 能量')
for i,j,s in [(1247,'TOP','首页'),(1248,'HOT MUSIC','热门乐曲'),(1250,'NEW','新曲'),(1291,'LEVEL','等级'),(1314,'CM','广告'),(1315,'Not played yet','尚未游玩'),(1329,'TOTAL jubility TARGET MUSIC','总 jubility|目标乐曲')]:
 start(i);fill(0,0,w,h0,B);block(s,5 if i==1329 else 10,10,8 if i==1329 else 11,137,glow=None,col=W,wt=420);save(j,s)
for i,j,s in [(1334,'NEW','新曲'),(1396,'Not played yet','尚未游玩'),(1409,'TOTAL jubility TARGET MUSIC','总 jubility|目标乐曲'),(1410,'SELECT A CATEGORY!','请选择|分类！'),(1411,'COMING SOON...','敬请期待…')]:
 start(i);x=w//2
 if i==1410:fill(20,31,140,128,(152,169,169,255))
 else:strip(43,54,157,146,(41,158))
 ht=[26,18,18,17,17][[1334,1396,1409,1410,1411].index(i)];block(s,(72 if i==1410 else 99)-s.count('|')*13,26,ht,w-72,col=W,glow=strong if i==1410 else None,wt=435);save(j,s)
for i in range(1412,1432):
 start(i);match=i>=1422;s='匹配选择' if match else '随机选择';tiny=w==180
 strip(37 if tiny else 41,102 if tiny else 113,142 if tiny else 157,141 if tiny else 157)
 put(s,89 if tiny else 99,121 if tiny else 135,18 if tiny else 20,99 if tiny else 110,W,((38,184,255),1.3,3) if match else warm)
 save('MATCHING SELECT' if match else 'RANDOM SELECT',s)
for i,j,s in [(1464,'Not played yet','尚未游玩'),(1477,'RANDOM','随机选择'),(1478,'RANDOM & MATCHING','随机选择|与匹配'),(1479,'TUTORIAL','新手教程')]:
 start(i);frames=np.stack([np.array(original(uu[n])) for n in [*range(1442,1452),1464,1477,1478,1479] if original(uu[n]).size==o.size])
 best=frames[:,:,:,3].argmin(0);yy,xx=np.indices(best.shape)
 o.paste(Image.fromarray(frames[best,yy,xx]).crop((41,48,155,132)),(41,48))
 block(s,95-s.count('|')*12,24,17,98);save(j,s)
for i,j,s in [(2308,'1 TUNE MODE','单曲模式'),(2309,'COIN','硬币'),(2320,'CREDIT','游戏币'),(2321,'EVENT MODE','活动模式'),(2322,'FREE PLAY','免费游玩'),(2325,'EXTRA PASELI','额外 PASELI'),(2326,'NOT AVAILABLE','不可用'),(2327,'NO ACCOUNT','无账号'),(2329,'TOKEN','代币')]:
 start(i);fill(0,0,w,h0);put(s,2,8,12,w-5,W,None,'l',445,(B,1));save(j,s)
# Translate secondary status and panel labels.
for i in [947,1010]:flat(i,'New Record!','新纪录！',17 if i==947 else 10,W,warm,535)
for i in range(1737,1745):
 n=str(i-1736);flat(i,'PAGE '+n,'第 '+n+' 页',15,white,gl,445)
for i in (1330,1331):
 start(i);fill(0,0,w,h0,(89,89,89,255));s='解锁挑战' if i==1330 else '高风险解锁挑战';line(s,10,11,col=W,glow=None,wt=460);save(('RISKY ' if i==1331 else '')+'UNLOCK CHALLENGE',s)
start(1599);fill(0,0,w,h0);line('最佳分数',7,8);line('对手',51,8);save('BESTSCORE / RIVAL','最佳分数|对手')
for i in (2148,2149,2150):
 start(i);fill(11,0,189,h0);line('请稍候',31,16,144,col=(253,224,167),glow=((249,184,88),1,5));save('PLEASE WAIT','请稍候')
start(1223)
a=np.array(o);dark=(a[:,:,0]<179)&(a[:,:,3]>175)
mark=np.zeros_like(dark);mark[69:94,24:136]=dark[69:94,24:136]
for _ in range(2):mark=np.logical_or.reduce([np.roll(mark,d,axis=ax) for d in [-1,0,1] for ax in [0,1]])
for _ in range(15):
 if not mark.any():break
 b=np.zeros_like(a,dtype=float);n=np.zeros_like(mark,dtype=float)
 for ax in (0,1):
  for d in (-1,1):
   good=~np.roll(mark,d,axis=ax);n+=good;b+=np.roll(a,d,axis=ax)*good[:,:,None]
 ready=mark&(n>0);a[ready]=np.rint(b[ready]/n[ready,None]);mark[ready]=False
o=Image.fromarray(a);line('设置',80,17,96,col=(86,88,92),glow=None);save('SETTING','设置')
for i,k in enumerate(uu):
 if 'ULK_DECO' not in k or i<390:continue
 start(i)
 # Sample each colourway from the glow of the original sign, including gradients.
 a=np.array(src);yy,xx=np.indices(a.shape[:2]);fade=np.clip((np.hypot(xx-175,yy-175)-128)/13,0,1)
 keep=np.maximum(fade,np.clip((198-yy)/17,0,1))
 o.putalpha(Image.fromarray(np.rint(a[:,:,3]*keep).astype('uint8')))
 for x,y,s in [(152,220,'解'),(201,220,'锁'),(152,262,'乐'),(201,262,'曲')]:
  samples=a[y-18:y+18,x-22:x+22].reshape(-1,4)
  region=samples[(samples[:,3]>33)&(samples[:,3]<172),:3]
  tint=tuple(map(int,np.median(region,axis=0))) if len(region) else cyan
  put(s,x,y,29,38,W,(tint,1.42,5),wt=540)
 save('UNLOCK MUSIC','解锁乐曲')
start(370);strip(1,61,179,135);line('轻松聊天',90,15,148,col=W,glow=strong);save('LIGHT CHAT','轻松聊天')
start(214);strip(17,95,145,120);put('快来玩吧！',80,105,12,112,W,gl);save('Let’s play!','快来玩吧！')
start(949);fill(283,0,478,53);put('推荐乐曲',382,40,18,178,W,strong);save('Recommend','推荐乐曲')
for i in [188,198]:
 start(i);a=np.array(src);y=np.where(((a[:85,365:399,0]>185)&(a[:85,365:399,3]>156)).any(axis=1))[0]
 cy=int((y[0]+y[-1])//2)
 fill(282,0,479,cy+14);put('信息提示',382,cy,18,180,W,strong);save('INFORMATION','信息提示')
start(373);fill(7,0,w,21);fill(7,43,w,h0);put('转换中',75,17,7,91,(112,140,156),None);put('请稍候',75,49,7,85,(112,140,156),None);save('BEING CONVERTED / PLEASE WAIT','转换中|请稍候')
if build:
 (root/'v5.json').write_text(json.dumps({uu[i]:[i,*p] for i,p in new.items()},ensure_ascii=False,indent=1),encoding='utf8')
 print('unique new',len(new))

