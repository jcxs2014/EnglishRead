import pathlib, re
base = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
def quotes_of(fname):
    txt = (base/fname).read_text()
    return [(int(m.group(1)), m.group(2)) for m in re.finditer(r'^> \*\*原句 (\d+):\*\* "(.*)"$', txt, re.M)]
def find(fname, sub):
    for n, q in quotes_of(fname):
        if sub.lower() in q.lower():
            ch = re.match(r'(ch\d+)', fname).group(1)
            return q, ch
    raise SystemExit(f"MISS {fname} :: {sub}")
def qline(fname, sub):
    q, ch = find(fname, sub)
    return f'> "{q}"（{ch}）'

# ---------- 概述 ----------
overview = """# 《A Classic Case of Murder》概述

> Daryl Wood Gerber · 美食悬疑（cozy mystery）· 26 章 + Recipes · 第一人称（Allie Catt 叙述）。

## 故事梗概

1. **初版《圣诞颂歌》的盗窃之夜**。Allie 为 Amber Lantern  inn 的文学周末送餐，藏着 Dickens 初版中篇《圣诞颂歌》（novella）的 glass showbox 在午夜后被盗，古籍商 Gilbert Quackenbush 被 Dickens bust 砸中后脑身亡，守夜 guard 的 wintergreen 茶里被下了 benzo 类安眠药。Allie 在 foyer 拼凑出00:02–4:05 的时间线，Zach Armstrong 与 Bates 把 Freddy Bobb 房里的 vial 指纹缺失当作第一块拼图。

2. **栽赃与债务**。Freddy 的 vial 被擦净指纹、债务压顶、女儿 Tinsley 有 severe asthma，全部成为盗书杀人的表面动机；但 Allie 的复盘提出最后一个下楼的人有掉头栽赃的机会。Scroggie 拄着狮头 cane 闯入宣布 novella 失踪，并暗示巨额保险金。

3. **Zoom 的面孔**。Xenia Blair 声称 murder 夜在 Zoom 上与客户通话，Helga 却泄密说客户来电称声音 raspy、不像本人、且全程只用 avatar 不露脸；Udita 否认曾 proxy 上 Zoom，并以备孕的 fertile window 作时间证明。Allie 顺着这条线查 Daltons 的履历、Kiki 的 sculptures 与 Ozzie 的无 testimonials 页面。

4. **Stool 的暗格与 piano 的藏书**。Xenia 在 parlor 的 stepping stool 后被撞见、又以找 designer’s mark 为由停留，stool 暗格被证实存在却为空；Allie 顺着 devotion 与 key 的联想打开 player piano，在 roll box 角落发现 novella，页间夹着 Kiki 的红发。Jenny 的短信补上最后一块：Kiki 每月把工资汇给 struggling 的母亲，Yale/Kiki 关于母亲 wealth 的说法当场翻转。

5. **第二桩命案：Ozzie**。Allie 送蛋糕到 inn 时 Grimshaw 持枪尖叫，Ozzie 在 parlor 被近距离射杀，枪的 serial number 被锉掉。Yale 声称听见的是 car backfiring、十分钟前那声响成为时间窗；Freddy 以湖边散步与 Mrs Doolittle 目击作不在场证明，Yale 当场指控他。

6. **监控与 fence**。Liquor Loft 的监控显示 Ozzie 在 murder 夜买酒后与 fedora 红羽男推搡，Wallis 认出该男是父亲的 receiver（fence）。Bates 承认自己漏看了 handed off 的一幕，J.J. 则在 Fair Exchange 柜台后讲出 Yale 曾 brag secret treasure 要 exhume 卖出、read ’em and weep。

7. **完整的作案链**。Allie 当众复盘：Yale 给 guard 下药、潜下楼偷书，Kiki 跟随后在 Gilbert 取茶时抄起 bust 将其杀死；Ozzie 从 J.J. 处拼出真相后 blackmail Yale，约在 parlor 见面，被 Yale 持枪 point blank 射杀；Yale 以 gazebo 读书伪造不在场，Kiki 则谎报下楼顺序为他遮掩。

8. **信件与重生**。Novella 末页夹着 Dickens 1843 年写给 Scroggie 的信——Scrooge 的名字正借自 Scroggie 姓氏、Ebenezer 取自 Hebrew 的 stone of help。Saturday 派对上 Scroggie 宣布把信与 novella 捐给 Dickens Society，并当众给 Freddy 加薪、承担 Tinsley 的医疗费；Zach 在 mistletoe 下轻吻 Allie，全书收束在圣诞夜的满座与新约上。

## 三个主题

1. **名字的借用与人物的重生**。Scrooge 之名借自 Scroggie 的姓氏，Ebenezer Scrooge 的转变弧光在 Scroggie 本人身上重演：从 thwacking 柜台讨价的商人到引用自己角色台词大笑的绅士。小说的母题不是盗书，而是借来的名字最终还给了它本来的主人。
2. **食物作为关系货币**。Allie 的 cookies、sugar 与 tea 配方贯穿全书：她用两打 sugar cookies 赢回 Helga 的戒备，用送到 Legal Eagles 的点心撞见 Rae 的财务争吵，用 Saturday 的 roast goose 与 figgy puddings 证明 inn 的复苏。吃在本书里从不是背景，而是谈判、道歉与和解的媒介。
3. **戏剧机关与侦探推理的同构**。Evelyn 的一幕剧以 tiers 舞台与烧信的 pratfall 完成喜剧，Allie 的推理则把 stairs、stool、piano 三个舞台机关逐一兑现：剧场教会她看机关，命案用机关杀人。

## 人物弧光

- **Allie Catt**：从被 Zach 请离 Legal Eagles 的 concerned citizen，到被默认入座汇报的合作侦探，再到在 mistletoe 下笑着说 can't promise anything 的人。她的成长不是获得警权，而是把 caterer 对 needs 与 desires 的敏感转成破案的方法。
- **Zach Armstrong**：从在 law office 冷脸请她离开的程序主义者，到在 Brewery 默认她入座、最后在拱门下表白的人。他的弧光是学会把 Allie 的私查当作一种 skills 而非 interference。
- **Erwin Scroggie**：从拄 cane 闯入宣布 novella 失踪的吝啬商人，到在 party 上 full-throated laugh、宣布捐赠并给侄儿加薪的 Ebenezer。他的转变被 Noeline 的约会线与 Dickens 的信双重见证。
- **Yale Kildare 与 Kiki Cranston**：从订婚的甜侣到共同犯罪的共谋。Yale 的 secret treasure brag 与 Kiki 的红发、谎报顺序一起，把校园恋人的浪漫叙事翻转为同谋的遮掩叙事。
- **Freddy Bobb**：从被 vial 与债务钉住的嫌疑人，到被湖边目击与 Allie 的掉头假说洗清，再到被叔叔当众加薪的受眷顾者。他的弧光是被栽赃的普通人如何靠制度外的目击与亲情复权。
"""
(base/"00_概述.md").write_text(overview)

# ---------- 情感节点 ----------
nodes = [
 ("盗书之夜与初版的失踪", [("ch06 chapter 5.md","wintergreen"),("ch06 chapter 5.md","showbox")],
  "午夜过后，Allie 在 foyer 听见 Helga 的尖叫：Gilbert 被 bust 砸中后脑，守夜的 guard 在 wintergreen 茶的安眠药效里沉睡，原本锁着初版中篇的 showbox 已空。这一夜的物理现场——空盒、茶杯、被下药的守夜人——成为全书所有推理的原点。"),
 ("栽赃的 vial 与债务的重量", [("ch07 chapter 6.md","evidence baggie"),("ch07 chapter 6.md","framed")],
  "Zach 在 Freddy 房的 trash can 里找到 vial，塑料袋里的药瓶成了最直观的物证；Freddy 喊自己被 framed。债务、学生贷款与女儿的哮喘医药费在同一天压到他头上，Allie 的复盘却提出最后一个下楼的人有掉头栽赃的机会。"),
 ("Zoom 上没有脸的人", [("ch18 chapter 17.md","avatar"),("ch18 chapter 17.md","seal the deal")],
  "Helga 守不住秘密，把 client 来电的疑点全盘托出：Xenia 的声音 raspy 得不像本人、全程 avatar 不露脸。Allie 接住这份泄密并命名为 questioned an alibi——替身的可能第一次被说出口，正撞上随后从 piano 后冒出的 Xenia。"),
 ("Stool 背后的借口与旧怨", [("ch18 chapter 17.md","stepping stool"),("ch18 chapter 17.md","sole heir")],
  "Xenia 从 piano 后 shot upright，cheeks crimson 地解释自己在 checking stool、找 designer’s mark，想买回去帮客人够高层书架；Allie 在 stool 下只找到无关的划痕。Freddy 随后讲出 Ozzie 自十三岁起的情敌旧怨与 sole heir 的盼头，恨的谱系在此补全。"),
 ("十分钟的枪声", [("ch23 chapter 22.md","bullet hole"),("ch23 chapter 22.md","hot potato")],
  "Allie 送蛋糕进 inn，撞见 Grimshaw 等在 arch 下、手指挂枪尖叫 Dead。Ozzie faceup 躺在 parlor 地板上，胸口 bullet hole、眼睛 frozen in shock、血量不多——近距离射击意味着熟人。Grimshaw 举枪又 dropped like hot potato、无意留下了 fingerprints，Yale 的十分钟窗口成为全章的时间牢笼。"),
 ("Let her burn 与未烧的信", [("ch23 chapter 22.md","potential buyer"),("ch24 chapter 23.md","suppressor")],
  "Allie 把 Xenia 听见的 Let her burn 与 Evelyn 提到的 Dickens 销毁 correspondence 并置，提出 Dalton 在与 potential buyer 谈一封 believed Scroggie might own 的信，保额异常正源于此。随后她向 Zach 发 suppressor 的疑问：若凶器装了消音器，为何没留在枪上——消音器的去向成为新的物证缺口。"),
 ("Piano 里的 Bingo 与红发", [("ch26 chapter 25.md","Bingo"),("ch26 chapter 25.md","Red hair")],
  "顺着 devotion 与 eighty-eight keys 的联想，Allie 掀开 player piano 的 lid 喊出 Bingo，novella 躺在 roll box 角落、title faceup；页间探出的 red hair 把 Kiki 的 lean diet 与脱发问题钉在书页里，Yale 单人作案的版本就此破产。"),
 ("信件、派对与槲寄生", [("ch27 chapter 26.md","little likeness"),("ch27 chapter 26.md","promise anything")],
  "Novella 末页的信揭开 Scrooge 之名借自 Scroggie、Ebenezer 意为 stone of help，Dickens 自陈角色初登场与本人 little likeness、转变后却 kinship 可寻。Saturday 派对上 Scroggie 宣布捐赠，Zach 在 mistletoe 下轻吻 Allie 并请她 no more investigations，Allie 答 can't promise anything——全书在这一吻与这一诺之间收束。"),
]
out = ["# 《A Classic Case of Murder》情感节点\n",
 "> 8 个节点，引语逐字取自章节引语块；每个节点为本节点的叙事概括。\n"]
cn = ["一","二","三","四","五","六","七","八"]
for i,(title,qs,summary) in enumerate(nodes):
    chs = []
    for f,s in qs:
        _,ch = find(f,s); chs.append(ch)
    out.append(f"## 节点{cn[i]}：{title}（{' / '.join(chs)}）\n")
    out.append(summary+"\n")
    for f,s in qs:
        out.append(qline(f,s)+"\n")
(base/"00_情感节点.md").write_text("\n".join(out))

# ---------- 金句精选 ----------
quotes = [
 ("ch02 chapter 1.md","severe asthma","Tinsley 是 Freddy 十岁的女儿，天生 severe asthma。","人物表式的开场介绍里，孩子的病先于她的父亲被写进文本。","这句介绍为 Freddy 的债务与照护压力定调：医药费不是背景，是他被栽赃的软肋。","呼应 ch07（Freddy 讲女儿病情）、ch27（Scroggie 承诺承担医疗费）。"),
 ("ch03 chapter 2.md","hooted","她取出 Dickens bust 并 hooted——字面意义上的欢呼。","书店选品的轻快一幕，bust 作为凶器在此以玩笑面目登场。","凶器的第一次出现被写成喜剧道具，它的重量感要在后面才兑现。","呼应 ch06（bust 砸中 Gilbert）、ch26（Kiki 抄 bust 杀人）。"),
 ("ch04 chapter 3.md","glass showbox","Allie 买了玻璃 showbox 并认为它比 Plexiglas box 更好。","盗窃发生前，初版中篇的容器被当作藏品陈列来介绍。","airtight 的密封描述在后面成为 security 的反讽：最严密的盒子仍被打开。","呼应 ch06（showbox 已空）。"),
 ("ch06 chapter 5.md","wintergreen","守夜 guard 茶杯里飘着 wintergreen 的气味。","Allie 以气味破案：茶里被下了安眠药的线索藏在气味里。","嗅觉成为本案第一条物证链的起点，benzo 的推论由此展开。","呼应 ch07（EMT 确认 benzo 类药物）。"),
 ("ch06 chapter 5.md","showbox","showbox 已经空了。","尖叫声后 Allie 第一次确认盗窃已发生。","空盒是全书悬念的实体化：书不在了，凶手却在 inn 里。","呼应 ch27（novella 在 piano 里被找到）。"),
 ("ch07 chapter 6.md","evidence baggie","Zach 举起装着 vial 的塑料 evidence bag。","警探把物证展示给 Allie 的一幕，指纹擦除的细节随之浮现。","vial 从生活用品变成法庭词汇，Freddy 的嫌疑在此被实体化。","呼应 ch26（栽赃链条的复盘）。"),
 ("ch07 chapter 6.md","framed","Freddy 喊自己被 framed。","债务与物证齐压之下，被告的第一次自辩。","framed 一词把本案的叙事从破案转为洗冤，读者被迫站到被告一边。","呼应 ch25（掉头栽赃假说）。"),
 ("ch11 chapter 10.md","decanter","Pippa 抱着 punch 的 decanter 穿过 swinging door。","厨房日常的一笔，punch 的分发是 inn 恢复日常秩序的象征。","食物的流动与案件的停滞形成对照：日子还要过，茶还要分。","呼应 ch27（Saturday punch 与派对）。"),
 ("ch18 chapter 17.md","avatar","声音 raspy 得不像本人，全程只用 avatar。","Helga 泄密的核心一句，Zoom 的面孔问题在此被命名。","avatar 把 identiy 的问题从“谁在说话”推进到“谁坐在屏幕后”。","呼应 ch19（Udita 否认 proxy）、ch26（Zoom 疑点进入复盘）。"),
 ("ch18 chapter 17.md","seal the deal","出现必须 present 才能 seal the deal。","Helga 质疑 Blair 为何不露脸时用的成交逻辑。","商业逻辑成为识破谎言的尺：不露脸，就不成交易。","呼应 ch26（Yale 的 alibi 链条）。"),
 ("ch19 chapter 18.md","fertile window","Udita 说自己在备孕、fertile window 在 dusk 至 dawn。","否认 proxy 的具体理由，把私密日历写成不在场证明。","身体的周期成为全书最私密的 alibi，尴尬与证明力并存。","呼应 ch26（Allie 向 Zach 汇报 Udita 版本）。"),
 ("ch18 chapter 17.md","sole heir","Ozzie 最盼 Freddy 以 big way fail、好由他当 sole heir。","Freddy 讲述十三岁旧怨时的落点。","sole heir 把 Ozzie 的恨从情敌写成遗产竞争，动机完成闭环。","呼应 ch25（Ozzie blackmail 的动机补全）。"),
 ("ch20 chapter 19.md","lip was bleeding","Ozzie 进门时 lip was bleeding。","带伤进门的一幕，伤势先于台词被 Allie 读到。","bleeding 的伤口是 fence 交易说辞的第一块物证。","呼应 ch21（监控里 fedora 男的推搡）、ch22（Steri-Strips）。"),
 ("ch22 chapter 21.md","red feather","fedora 插 red feather 的男人 materialized。","监控回放里凭空出现的对手，背对镜头。","materialized 的显形词把 fence 写成夜里的影子，不可追索。","呼应 ch22（Wallis 认出 fence 身份）。"),
 ("ch23 chapter 22.md","bullet hole","Ozzie faceup 躺着，胸口 bullet hole。","第二桩命案的尸体定格，freeze 的眼神写满震惊。","近距离的判断从这句开始，熟人作案的门槛随之立起。","呼应 ch26（point blank 复盘）。"),
 ("ch23 chapter 22.md","hot potato","她 dropped like a hot potato。","Grimshaw 发现自己握着凶器时的本能丢弃。","hot potato 的比喻把凶器写成烫手的赃物，fingerprints 的污染由此发生。","呼应 ch26（serial 被锉、枪的归属）。"),
 ("ch23 chapter 22.md","potential buyer","Allie 推 Dalton 在与 potential buyer 谈论 letter。","letter 假说的正式提出时刻。","buyer 一词把信件写成可交易的标的，学者的贪婪被命名。","呼应 ch27（1843 年信件现身）。"),
 ("ch24 chapter 23.md","suppressor","若用了 suppressor，为何没留在 discarded gun 上。","Allie 向 Zach 发出的消音器疑问。","消音器的缺席成为物证链上最显眼的空缺。","呼应 ch25（Yale 的持枪与 shaved serial）。"),
 ("ch24 chapter 23.md","money-hungry curmudgeon","Tegan 骂 Scroggie 是 mean-spirited、money-hungry curmudgeon。","书店争论里 Tegan 对 Scroggie 的定性。","curmudgeon 的骂名在后面被 Scroggie 的转变当场推翻。","呼应 ch27（Scroggie 的 full-throated laugh 与捐赠）。"),
 ("ch25 chapter 24.md","gleam in his eyes","Yale 眼中 gleam 一闪，说自己 coming into money soon。","J.J. 转述 Yale 买戒指时的话。","gleam 把得意写成可视的光，secret treasure 的原话在此被固定。","呼应 ch26（Allie 当众引用 brag 作证）。"),
 ("ch25 chapter 24.md","bupkes","J.J. 说多数人自以为发现 fortune，其实 worth bupkes。","pawn shop 柜台后的估价笑话。","bupkes 的自嘲估值与 Yale 的 super-duper 形成落差。","呼应 ch27（信件证明 treasure 是真的）。"),
 ("ch26 chapter 25.md","eighty-eight keys","key 一词被解读为 player piano 的 eighty-eight keys。","devotion 联想落到 piano 藏书的瞬间。","88 这个数字是全书最优雅的密码：钢琴键即藏匿格。","呼应 ch27（piano 开盖 Bingo）。"),
 ("ch26 chapter 25.md","Red hair was sticking","红发从 novella 页间探出。","发现藏书后 Allie 看到的第二件物证。","头发把 Kiki 从旁观者写成在场者，单人版本就此破产。","呼应 ch26（Kiki 的 hair loss 与汇款）。"),
 ("ch27 chapter 26.md","little likeness","Dickens 自陈角色与本人 little likeness。","1843 年信件里的免责与伏笔。","little likeness 的声明让百年后的 Scroggie 转变成为照镜子式的回收。","呼应 ch27（Scroggie 引用自己角色台词）。"),
 ("ch27 chapter 26.md","promise anything","Allie 说 can't promise anything。","全书最后一句台词，mistletoe 之吻后的回应。","侦探本性在吻里获得续命，harm's way 的警告被温柔收回。","呼应 ch18（AllieClueCrew 的 guilt 与隐瞒）。"),
]
circ = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳㉑㉒㉓㉔㉕"
out2 = ["# 《A Classic Case of Murder》金句精选\n",
 "> 25 句，全部取自已过门禁的章节引语块；编号为全书唯一圈码，与章节「原句 N」编号无关。\n"]
for i,(f,s,cnl,ctx,why,ref) in enumerate(quotes):
    q,ch = find(f,s)
    out2.append(f"{circ[i]} **\"{q}\"**（{ch}）\n")
    out2.append(f"- **中文理解**：{cnl}\n- **上下文**：{ctx}\n- **为什么重要**：{why}\n- **呼应关系**：{ref}\n")
(base/"00_金句精选.md").write_text("\n".join(out2))
print("overview written, nodes", len(nodes), "quotes", len(quotes))
# duplicate check within each file
for name in ["00_概述.md","00_情感节点.md","00_金句精选.md"]:
    txt=(base/name).read_text()
    qs=re.findall(r'^> "(.+)"（ch\d+）$', txt, re.M)+re.findall(r'^\S+ \*\*"(.+)"\*\*（ch\d+）$', txt, re.M)
    print(name, len(qs), "unique", len(set(qs)))
