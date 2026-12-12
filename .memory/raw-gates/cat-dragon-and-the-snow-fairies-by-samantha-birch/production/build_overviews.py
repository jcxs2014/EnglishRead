import re, glob
BASE="notes/books/novels/cat-dragon-and-the-snow-fairies-by-samantha-birch"
def mdpath(ch): return glob.glob(f"{BASE}/ch{ch:02d} *.md")[0]
def txtpath(ch): return glob.glob(f"{BASE}/text/ch{ch:02d}_*.txt")[0]
def block_quote(ch, needle):
    md=open(mdpath(ch),encoding="utf-8").read()
    for m in re.finditer(r'> \*\*原句 (\d+):\*\* "(.*?)"\n',md,re.S):
        if needle in m.group(2): return m.group(2)
    raise AssertionError(f"ch{ch} needle {needle}")
def text_sent(ch, exact):
    src=open(txtpath(ch),encoding="utf-8").read()
    flat=re.sub(r'\s+',' ',src)
    e=re.sub(r'\s+',' ',exact)
    assert e in flat, (ch,exact)
    return exact

Q={}
Q['unobtainable']=block_quote(1,"unobtainable")
Q['bluefur']=block_quote(1,"blue fur")
Q['bondwhisper']=block_quote(2,"magical Bond")
Q['notbonded']=block_quote(2,"hadn’t Bonded") if block_quote(2,"hadn’t Bonded") else text_sent(2,"She hadn’t Bonded with Littlewick.")
Q['feathersfit']=block_quote(3,"feathers don’t fit")
Q['teammine']=block_quote(5,"my own team")
Q['wrongright']=text_sent(5,"‘If you’re not getting it wrong, you’re not doing it right.’")
Q['hagwort']=block_quote(6,"almost a century")
Q['nightmares']=block_quote(7,"eat nightmares")
Q['wingdeer']=block_quote(11,"swan-like wings")
Q['necromalkinacc']=block_quote(13,"necromalkin into the reserve")
Q['clawmatch']=block_quote(23,"matches these scratches exactly")
Q['cannotell']=block_quote(21,"cannot tell you what he is")
Q['darkremained']=text_sent(21,"The dark remained dark.")
Q['twintail']=block_quote(26,"twin-tailed friend")
Q['truename']=block_quote(27,"know his true name")
Q['mindsacred']=block_quote(31,"Mind sacred")
Q['protector2']=block_quote(31,"Protector of Second")
Q['lifegive']=text_sent(32,"‘King on Mountain lifegive.’")
Q['neither']=block_quote(33,"neither a cat dragon")
Q['sharemagic']=text_sent(36,"‘We’ll share her magic with everyone.’")
Q['havemagic']=block_quote(35,"have magic, too") if block_quote(35,"have magic, too") else text_sent(35,"If non-magical people can have familiars of our own, familiars like this, under our control, then we have magic, too.")
Q['felis']=block_quote(38,"Felis clarus")
Q['declaration']=text_sent(40,"‘This is Littlewick. He’s the Faunaura of Harmony.’")
Q['protectorhim']=text_sent(40,"‘And I’m his Protector.’")
Q['iloveyou']=text_sent(41,"She said, ‘I love you.’")
Q['itshere']=text_sent(41,"She said, ‘It’s here.’")
Q['councilpay']=block_quote(22,"ad infinitum")
Q['toothcircle']=block_quote(37,"came together in a circle")
for k,v in Q.items(): print(k, len(v.split()), v[:60].replace("\n"," "))

front="""---
状态: 未读
modified: "2026-12-12"
书: Cat Dragon and the Snow Fairies
作者: Samantha Birch
---

"""
# ---------- 概述 ----------
overview = front + """# Cat Dragon and the Snow Fairies 概述

## 梗概

**一头无法核实的蓝毛兽。** 序章是 Rahhal《Compendium of the Faunaura》未收录的一条笔记：Sorcellia 居民口中的鹿形兽有天鹅的翅膀、蓝毛、能点燃全身而不受伤、能随心消失如萤火群。Rahhal 倾向于认定它属于 faunaura（由人与岛屿魔法关系生成的生灵），却在最后承认所有报告都源于家族传说，第一手目击无法取得。全书的追问由此定下：什么才算数，证据、传说，还是亲眼所见。

**一场命名礼，一片白羽。** Tangleroot 的女巫 Aloysia Papplewick 三十多岁才找到伴生猫龙 Littlewick，且至今未完成 Bond，在魔法界被当作怪人。Zinnia 的命名礼上，她刚替好友 Ivy 缓解焦虑，就撞上巡查队 Hollis 正在追查的连续入室案：现场羽毛雪白，却有粉色羽尖，与 Carver 犯罪家族的招牌对不上。礼拜中白羽如泉喷出，闯入者不是人，而是一群 shima enaga 近亲——当地人叫它们 snow-fairy birds（雪精灵鸟），翅膀和尾巴带粉尖。命名礼后山谷地震的余波被揭开：鸟群因守护龙之死引发的震动而从地下巢穴惊醒。Aloysia 还发现 Littlewick 长出了第二条尾巴，而在 Sorcellia 的旧说里，双尾猫是不吉的、甚至被视为邪恶。

**一支现凑的队伍，一趟归乡路。** Aloysia 接下送二十三只雪精灵鸟回 Sorcellia 的任务，并当场宣布自己有一支队伍：非魔法巡查 Hollis、动物学家 Shikha Jaadoovaara、精通语言与民俗的女巫 Lán Huā 与其猫龙 Língguī。启程前，集市上重新挂起驱避女巫的 hagwort——近一个世纪没有人这样做。船上他们见海龙拖船、见穿墙吃噩梦的 phanteater；抵达 Hydrake Bay 后，nomad 似的猫龙外貌决定地位（越像龙越受尊重），尾巴缠布的当季花纹是体面的标记。到 Sage City 自然保护区交鸟时，鸟群提前起飞、Littlewick 追飞入林，惊起的奇树炸开，教授 Takanashi 当场指控 Aloysia 带来了 necromalkin 并命令它纵火。一行人成为通缉中的 Felling Four，被迫逃亡。

**一棵树里的囚犯，一场被嫁祸的盗火。** 逃亡途中他们在大学校园用 lozenges 隐形做掩护，在茶室向占卜者 Calendula 每人一问：沿足迹追赶永远落后，要找 creature 所求之物；Second Tree of Power 的答案指向 Blue Peak Sanctuary 最明智者；Littlewick 的答案说有人知道他的 true name，要听 little ones 的话、在时机对时说出 Name 才能给他 full power。真菌学家 Banning 讲出 Trees of Power 的传说：creature 曾危害土地又维持平衡，被囚进第一棵 princess persimmon，树吸收其 magic 使之沉睡并经根传给第二棵，Keepers 世代守护。爪痕与 Charles 包上的 claw 吻合、charring 在内侧、watergill 是 magic 的 conduit 而非 magical 本身——证据链指向有人切掉 mushrooms（而非 mycelia）让 creature 醒来逃脱，并嫁祸给他们。

**一棵被劈开的树，一次公开宣告。** Blue Peak 的 sanctuary 早已衰败（Mehlinda 只是一只 goat），此前游览中 Aloysia 已用逆毛抚摸测试过 Littlewick：黑暗中没有 glow——她抱住他道歉，并立誓查明他真正是什么。终局在守卫屋广场：creature（Great Bearcat）胀大、电击水中众人、爬上 Second Tree 撕毁 watergill 的保护，树被劈开心中现出巨大的 watergill 与金雾，creature 吸入后缩回 binturong 大小逃走，成为 capable of levelling Sorcellia 却无人能疑的存在。两队 watch officers 在广场争夺 waldhorn，Aloysia 最后当众宣告 Littlewick 是 Faunaura of Harmony，并说自己是他的 Protector。此前她已在危机中拼出并说出真名 Felis clarus（牙签拼字、第四个声音前鸡皮疙瘩先起）。

**归乡之后，未解的结。** 回到 Tangleroot 一天后春意早来，Aloysia 终于对 Hollis 说出 I love you；带翼雄鹿 soarbuck 的蓝火熄灭处现身的是 Littlewick。台阶上团聚的人群中央躺着的却是 Crow——她童年最好的朋友、曾是 Guardian 的鸟伴——从天上掉下，已变形、失去行动能力、挣扎着呼吸。她看着它说：It’s here。

## 主题

1. **谁有权定义一只猫龙**——Littlewick 从被议论「迟迟未 Bond」开始，先后被叫作怪人、双尾邪兆、necromalkin、Great Bearcat 的近亲、Faunaura of Harmony、Felis clarus。每一次命名都伴随着处置权的争夺：Ulmus 要制裁、Takanashi 要指控、Anthis 要没收、Maya 与 Calendula 用传说和预言改写定义。Aloysia 最后的公开宣告不是发现真相，而是夺回定义权：她以 Protector 的身份当众命名，并以此保护他。

2. **需求造生物，权力定分配**——faunaura 由人群的需要生成，sanctuaries 为其而建、caretakers 为其服务；可当 Shikha 提出让非魔法者控制 Great Bearcat 类眷属、分享其力量并坐上决策席位时，问题立刻变成谁能控制、谁能分享、分享以何为界。Lán 的警告（历史上每一次分享都以灾难收场、不能被一人独占太久）与 Shikha 的控诉（非魔法者只能献出 belongings 换食物水与工作）构成全书最硬的对撞：欠缺是真实的，方案的危险也是真实的。

3. **保护不是束缚**——Aloysia 一路用缠裹尾巴、用 leash、用怀疑和拴束自称保护 Littlewick，到终局才承认限制没有让周围人更安全。Hollis 对她的镜像拆解（被带走是你的决定、信任我不会选发苦的事、变弱我能接受）与她说出 I love you、承诺不再独断，是同一条学习曲线：保护是放手让对方选择，而不是替对方选。

4. **证据与传说之间**——序章的 unobtainable 在全书反复回响：爪痕的吻合、charring 在内侧、逆毛无 glow、牙签拼字、鸟盒与 donation、预言末节的 twins。每一次「像」都要被追问是证据还是传说；Aloysia 的成长不是从传说走向科学，而是学会在证据不足时仍然行动（拼出真名、公开宣告、说出爱），并明标哪些仍是推测。

## 人物弧光

**Aloysia Papplewick**：从被议论的怪人女巫、被迫接案的送鸟人，到当众命名 Littlewick 的 Protector。她一路从解释者变成行动者：读树精语、抬井灭火、拼牙签读音、公开宣告。她的核心学习是定义权的回收与保护观的转变——从以怀疑和拴束代替信任，到说出真名、说出爱、并在 Crow 坠落后仍留在场。

**Hollis Longcaster**：Tangleroot 历史上第一个非魔法 Shepherd（逾千年的第一人），魔法父母的非魔法儿子。他从巡查员、被抱着站稳的狼狈，到主动请缨同行、被 Ivy 托付照看；终局他以公开场合的坦白（被带走不成立、选择来自我自己、变弱我能接受）完成与 Aloysia 的互认，也是全书非魔法者位置的正面样本。

**Lán Huā**：魔法语言学家，视力受损，靠猫龙 Língguī 引路。她从抢问 creature 的去向、偷录被识破，到在终局以 history 与独占危险警告 Shikha、并配 Aloysia 抢夺 waldhorn。她对 Shikha 的爱与拒绝协助并存（取出 emerald ring 却说不能给、不能陪她做错事），是全书「爱不是成全错误方案」的代言人。

**Shikha Jaadoovaara**：动物学家，曾是 oarfish Guardian Rohaan 的 Shepherd。她从被陪伴的失落者（失去 Guardian 之位）转为计划者：用干 watergill 让雪精灵上瘾、安排释放、借 Takanashi 嫁祸、欲分享 Great Bearcat 的力量给所有非魔法者。她的控诉有真实的根（非魔法者被忽视、被迫捐献求生），但她的方案被 Lán 与 Aloysia 以历史灾难和 Hollis 会死为由顶回；她在戒指拒绝后仍说「太迟了」并继续演奏。

**Littlewick**：双尾（后现三尾，终局 fanned out three tails）猫龙，Felis clarus，Faunaura of Harmony。他从被藏在包里的尴尬，经历被指控为 necromalkin、被测试发光、拼出真名，到在云中与 creature 缠斗、抓着缩小后的 binturong 返回并交给守卫。他的成长不在能力而在被公开定义：从被裹着 tail wrap 躲藏，到当众展开三尾接受宣告。

**Banning 与 Maya**：真菌学家母女。Banning 以六岁火灾的家庭创伤为动机研究 watergill 与树，以 theory 换同行资格，最终在水中被 lightning 击成 rigid、hair smoked、unconscious，并被抬走。Maya（silk witch）以 tokens 与 translocation 救众人、用 white dress 与 arms spread 在 room 中央稳住场面，最后给出 another way 的两把木雕（ships）——是庇护者，也是规则的解释者（wolf owner 关系相反、她负责 Faunaura of Harvests 的安全）。

**反派光谱**：Ulmus（制裁派，以 Bond 未成定罪）、Takanashi（先指控、后被揭为替罪羊，且身为 Keepers of the Princess Persimmon 世代守护者）、Commander Anthis 与 Commander Carnelian（两队 watch 的权力对撞：一个要没收 creature，一个以 lethal force 相逼）。他们共同框定了 Aloysia 必须在公开场合夺回命名权的战场。
"""
open(f"{BASE}/00_概述.md","w",encoding="utf-8").write(overview)
print("overview",len(overview))

entries=[
(Q['unobtainable'],"ch01","序章结尾：Rahhal 承认第一手目击无法取得。","全书的证据标准在此立下：后面每一次「像」都要被这个标准量过。","与⑯ Felis clarus 连读：序章要而不得的第一手证据，到终局由拼字与宣告现场补齐。"),
(Q['bondwhisper'],"ch02","图书馆清晨，关于 Bond 的流言在流通。","Aloysia 的资格问题被写成公共舆论而非私人困扰，制度压力先于情节出现。","与⑭ have magic, too 连读：一个是被旧资格卡住，一个是想绕过资格另造资格。"),
(Q['wrongright'],"ch05","教堂善后，Hollis 低声引用 Auntie Madge 的话安慰 Aloysia。","它不要求她做对，只要求她在做；全书许多失败（冻火、打签、拼字）都由此被重新定价。","与⑨ twin-tailed friend 连读：错误不是终点，方向才是。"),
(Q['teammine'],"ch05","Ulmus 挖苦她没有家、没有资格接送鸟任务时，Aloysia 挺肩回应。","一支尚不存在的队伍在此被宣称为事实，后续招募与分工都是兑现这句话。","与⑰ 公开宣告连读：两次都是在无凭据时先命名，再补上事实。"),
(Q['nightmares'],"ch07","船上首次见 phanteater 时，Shikha 澄清其来历。","faunaura 不是天生的怪兽，而是孩子为吃噩梦造出的帮手，善意有具体的起源。","与⑦ cannot tell 连读：被造出的东西，创造者也未必说得清它是什么。"),
(Q['necromalkinacc'],"ch13","保护区奇树炸开后，Takanashi 当场指控 Aloysia。","指控先于调查：necromalkin 一词在此成为未经验证的定罪标签。","与⑬ neither 连读：Snowball 的否定回答，是对这一标签的第一次正面拆解。"),
(Q['cannotell'],"ch21","Maya 面对 Littlewick 是什么的问题时挡回。","全书最诚实的回答是「不知道」：权威庇护者也拒绝替读者定性。","与⑬ 连读：Maya 的不知道与 Snowball 的 neither 构成两种诚实的后退。"),
(Q['councilpay'],"ch22","cottages 夜谈中，Banning 说明 Council 长期付费保树。","树中之物的重要性被写成付款记录，权力与金钱先于神秘感出现。","与⑭ have magic, too 连读：公共付费的逻辑最终被 Shikha 的分享计划接管。"),
(Q['twintail'],"ch26","茶室占卜中，Calendula 回答追赶 creature 的方法。","答案不给出地点，只给出跟随方式：并肩而行、寻找 creature 所求之物。","与⑯ Felis clarus 连读：条件在终局被兑现时，答案才第一次以名字形式落地。"),
(Q['mindsacred'],"ch31","mountain king 以 service oath 为界拒绝回答 Littlewick 是什么。","沟通有边界：mind 是 sacred 的，询问须以誓约换取，定义权不能强取。","与⑦ 连读：Maya 与山王用两种方式说同一句不知道。"),
(Q['protector2'],"ch31","clearing 中山王明说自己是 Second Tree of Power 的 Protector。","守护被写成职责而非所有权，与终局 Aloysia 自称 Protector 形成呼应。","与⑰ Protector 宣告连读：一个守树，一个守兽，词义在此对齐。"),
(Q['lifegive'],"ch32","山王以 protect、lifegive、responsibility 三句短话告别。","守护的动词序列从保护到给予生命再到责任，过去时态写出交棒。","与⑯ Felis clarus 连读：交棒在命名处完成。"),
(Q['neither'],"ch33","Snowball 在 proper animal language spell 后回答 Littlewick 的种类。","否定与比较同时成立：既非猫龙也非 necromalkin，最接近 Great Bearcat 却独一无二。","与⑥ 指控连读：标签被拆开，剩下的是描述而非罪名。"),
(Q['havemagic'],"ch35","Shikha 提出非魔法者若能控制这类眷属便也有魔法。","全书政治核心在此说出：资格论的反面是控制权的再分配。","与绑定连读：她想绕过 Bond 与施法资格，直接以控制换资格。"),
(Q['sharemagic'],"ch36","Shikha 公开分享计划：把 Great Bearcat 的 magic 分给每个人。","分享被写成承诺，Lán 的历史灾难警告紧随其后，方案与反驳同场。","与⑭ have magic, too 连读：主张与反驳必须同读。"),
(Q['felis'],"ch38","Aloysia 说出真名，Littlewick 把 binturong 交给守卫。","名字在使用现场被说出，效果（full power 的预言）与动作同框。","与⑰ 公开宣告连读：私下拼字与当众命名是同一行为的两次出现。"),
(Q['declaration'],"ch40","全船注视下，Aloysia 公开宣告 Littlewick 的身份。","宣告的对象从私密的 Littlewick 转向全体见证人，定义权在此易主。","与① unobtainable 连读：无法核实的传说，在此变成有人敢签字的命名。"),
(Q['iloveyou'],"ch41","林中独处时，Aloysia 终于说出 I love you。","这句迟到的话不是告白高潮，而是前面一连串信任谈判的落地。","与⑬ neither 的诚实连读：对 Littlewick 与对 Hollis，Aloysia 都学会了不替对方补定义。"),
(Q['itshere'],"ch41","台阶上看着坠落变形、失去行动能力的 Crow，Aloysia 说它来了。","全书以一句未完成的判断收束：Crow 的归来与坠落把下一卷的门打开，本卷不替读者定性。","与 unobtainable 连读：开卷的无证据，与闭卷的 It's here，首尾都停在未决处。"),
]
gold=front+"# Cat Dragon and the Snow Fairies 金句精选\n\n"
circ="①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲"
for i,(q,ch,ctx,why,echo) in enumerate(entries):
    gold+=f"## {circ[i]}\n> \"{q}\"\n\n**上下文**：{ctx}（{ch}）\n**为什么重要**：{why}\n**呼应关系**：{echo}\n\n"
open(f"{BASE}/00_金句精选.md","w",encoding="utf-8").write(gold)
print("gold",len(gold))

nodes=[
("序章：无法核实的蓝鹿", "Rahhal 的笔记写尽奇观（蓝毛、点火不伤、随心消失），最后一句却撤销证据资格。", [Q['unobtainable'], Q['bluefur']]),
("Bond 未成：资格的缺席", "所有人都有 Bond，唯独 Aloysia 没有——她的伴生关系在制度眼里不算数。", [Q['bondwhisper']]),
("命名礼：对不上的羽毛", "粉色羽尖的白羽泉让「入室案是 Carver 家所为」的官方说法当场失效。", [Q['feathersfit']]),
("地震与队伍：责任被接下", "唯一的地震来自守护龙之死，鸟群由此惊醒；Aloysia 抢下送鸟差事并宣称自己有一支队伍。", [Q['teammine']]),
("逐客的 hagwort", "近一个世纪没人挂的驱巫草重新出现在集市摊位，家乡的态度写在一株无力量的草上。", [Q['hagwort']]),
("翼鹿之夜", "Littlewick 红眼喷粉火、月下翼鹿展开巨翼；Aloysia 认得某种感受却无法命名。", [Q['wingdeer']]),
("necromalkin 的指控", "奇树炸开后，Takanashi 以 necromalkin 一词定罪，调查尚未开始，标签先行。", [Q['necromalkinacc']]),
("黑暗中逆毛", "Maya 的 glow 检验没有结果：The dark remained dark。不知道成为可以说出的答案。", [Q['cannotell'], Q['darkremained']]),
("真名的条件", "占卜给出条件而非答案：听 little ones 的话、适时说出 Name，才能给他 full power。", [Q['truename']]),
("Snowball 的否定", "既非 cat dragon 也非 necromalkin，最接近 Great Bearcat 却独一无二——描述代替罪名。", [Q['neither']]),
("分享魔法的计划与戒指", "Shikha 主张分享、Lán 取出 emerald ring 却拒绝交出：爱与拒绝协助同场。", [Q['sharemagic']]),
("Felis clarus：拼字与宣告", "牙签拼出声音、Aloysia 说出真名；归乡后她当众宣告他是 Faunaura of Harmony，并自称他的 Protector。", [Q['felis'], Q['declaration'], Q['protectorhim']]),
]
emo=front+"# Cat Dragon and the Snow Fairies 情感节点\n\n"
for i,(title,desc,qs) in enumerate(nodes,1):
    emo+=f"## 节点 {i} · {title}\n**叙事概括**：{desc}\n**关键引语**：\n"
    for q in qs:
        emo+=f"> \"{q}\"\n\n"
open(f"{BASE}/00_情感节点.md","w",encoding="utf-8").write(emo)
print("emo",len(emo))
