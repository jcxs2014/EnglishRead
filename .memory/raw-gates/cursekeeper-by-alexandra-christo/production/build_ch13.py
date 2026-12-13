# -*- coding: utf-8 -*-
import re, pathlib
root = pathlib.Path("notes/books/novels/cursekeeper-by-alexandra-christo")
lines = (root/"text/ch13_chapter_12_thalia.txt").read_text(encoding="utf-8").splitlines()
def L(n): return lines[n-1].strip()
def first_sents(line, k):
    parts = line.split(". ")
    if k >= len(parts):
        return line
    return ". ".join(parts[:k]) + "."
def Q(*specs):
    out=[]
    for s in specs:
        if isinstance(s, tuple): out.append(first_sents(L(s[0]), s[1]))
        else: out.append(L(s))
    return " ".join(out)

blocks = [
 dict(q=Q((13,2),16),
  u="深夜回到 Harbor District 时肌肉酸痛，靠港的船声是熟悉的摇篮曲，身体看到床时几乎叹了口气；她与 Evren 自 Investiture 起住在 Ignisian Stronghold，七年来船号与港灯透过窗子洒进来。",
  k=["Harbor District","muscles throbbing","familiar lullaby","Ignisian Stronghold","cascading through our windows"],
  w="第一句把疲惫与港口声并置，熟悉的摇篮曲说明这个地方是她多年的日常而非任务地点；第二段用七年与 ever since our Investiture 把兄妹同住的时间钉长，窗外的光与声先于人物关系被写出来。",
  r="先记住 Harbor District 与 Stronghold 的声音质感，后面房间变冷、梦里耳语出现时才会听出同一空间的安危翻转。"),
 dict(q=Q(22,25),
  u="她的房间在走廊那头，她却不由自主走向 Evren 的房间：窗帘如瀑布垂在手绘墙面前，壁画是他自己画的，旋纹与星点绕在他们从市集收集的饰物后面；如今这个空间陌生了，往日的温暖新近变冷。",
  k=["drapes like waterfalls","hand-painted walls","drawn the murals himself","collected from the markets","newly cold"],
  w="走向 Evren 房间的动作先于理由出现，说明思念是脚先动的；壁画与饰物逐项点名，把共同生活写成可触摸的旧物；最后一句 newly cold 把变化压到两个词上，房间还在，人留下的暖意先走了。",
  r="把 murals 当作 Evren 在场的方式来读：他本人不在场时，墙面与饰物替他说话；warmth 变冷是本章最早的缺席信号。"),
 dict(q=Q(40,43,46,49),
  u="梦里 Evren 的声音像在意识深处低语，她在深渊中寻找他；他催她别来找他，她明明向前迈步却发现双脚冻在原地，雾在脚踝边涌动，她喊自己能救他。",
  k=["reaches of my mind","scan the abyss","feet frozen in place","swarms at my ankles","can save you"],
  w="三句对话与一句叙述交替推进，声音先到、身体被冻住的反应随后到；save you 的喊声与 frozen 的停滞同框，把想救人与救不了的状态写在同一动作里；雾涌到脚踝的细节让阻碍有了触感。",
  r="先把 frozen 与 whispers 当作警告的语气来记：本块还没有说明他被谁困住，等下一块的 crown 与 shadow 再拼原因。"),
 dict(q=Q(52,55,58),
  u="黑暗将至，他的声音只剩耳语，他说自己阻止不了那个人；她问阻止谁，寒意咬着双腿，睡裙挡不住冷；他警告说对方的王冠由阴影构成，很快世界也会成为阴影。",
  k=["Darkness will fall","cold bites my legs","nightgown","crown is made from shadow","world will be shadow"],
  w="问答一轮比一轮短，Stop who? 的追问被寒意打断，说明问题越具体身体越先受压；crown 与 world 用同一个 shadow 收束，把个人威胁扩到世界范围；warns 的用词把这段定性为警告而非闲谈。",
  r="把 shadow 听成两层：王冠的材料与世界将变成的样子；后面她醒来查书时，读者要带着这个双关去找答案。"),
 dict(q=Q(71,74,77),
  u="她在 Library 楼梯顶端屏住呼吸停留；自从接到寻找并杀死入侵者的任务已过去一周，这是她离这些书墙最久的一次；伪装依旧破损，Library 新近向外人可见，她原以为这会让它显得 off-kilter、像不再属于她。",
  k=["holding my breath","mission to find and kill the intruder","glamour remained broken","newly visible to outsiders","off-kilter"],
  w="holding my breath 把进入写成需要鼓足勇气的动作；一周与从未离这么久并置，把缺席时长写成归属感的刻度；glamour remained broken 说明变化已经发生，她的疏离感却先于事实出现。",
  r="先把一周听成压力的长度：任务悬着、Library 门开着；后面查书不是例行公事，而是带着一周没进门焦虑的解谜。"),
 dict(q=Q((113,3)),
  u="书中记载恶魔由 Demon Lord Malev 创造，Malev 是 Oberon 与 One True God 的死敌，书目详细列出他们的力量与弱点；Sanguis 像关在 King Alto 地牢里的那只一样靠血为食，把金属边橡木刃刺入心脏是唯一杀法；狼形的 Unguibus 只怕银。",
  k=["Demon Lord Malev","sworn enemy of Oberon","shapeshifters who feasted on blood","metal-edged oak blade to the heart","weakened only by silver"],
  w="三句依次给出创造者、食性与杀法、第二种弱点，查书的收获被写成可操作的清单；metal-edged oak blade 的材质细节让杀法显得有出处而非泛泛的武器名；只怕银的 only 把弱点收窄到单一物上。",
  r="把这三句当作她手里的工具箱读：后面闯地牢时，King Alto 地牢里那只 Sanguis 的存在会立刻变具体。"),
 dict(q=Q(182,185,188),
  u="Dorian 问她至少要不要向他求助，她把书猛地合上，说自己完全能读书、这是她的诸多才能之一；他说他指的是另一件事，是去寻找 Evren。",
  k=["ask for my help","slammed the book closed","capable of reading","many talents","To find Evren"],
  w="合上书的动作先于回答，把防御写成身体反应；capable of reading 把话题拉回她的长处，避开真正的请求；最后一句把误解收窄到本块真正的对象上，语气也随之软下来。",
  r="把这段听成一次未成功的靠近：她接住的是读书这件事，漏接的是找 Evren 这件事；后面她仍独自查书，读者要记得帮助已经被递到眼前。"),
 dict(q=Q(218,221,224),
  u="她抱着手臂否认自己有气味，对方说她确实有一股很鲜明的气味，是蜂蜜与书香混合着死亡的气息；蜂蜜不是她的，是 Evren 的，她今天穿上了他的外套，至于死亡，严格说也不是她的。",
  k=["crossed my arms","honey and book musk","hint of death","thrown on today","technically"],
  w="否认与 aroma 的对峙先立场后证据，honey and book musk 把两样东西并列成可辨识的组合；紧接着的解释把蜂蜜归给外套、把死亡归给另一方，气味从身体特征变成可追查的线索。",
  r="把气味当作身份标记来读：蜂蜜指向缺席的 Evren，死亡指向尚未说明的那部分；下一次有人靠近她时，读者会先闻再看。"),
 dict(q=Q(290,293,296,299),
  u="他说幸存的 Fallen 被放逐是有原因的；她答是因为 Battle of Bloods，他纠正说是因为他们杀不死，并强调不是全部都杀不死；言下之意是最强大者未被清除，她刚与那位 Winter General 交过手并把他变成盟友。",
  k=["banished for a reason","Battle of Bloods","playful edge","Not all of them","Winter General"],
  w="先给战役名再当场纠正理由，纠正的动作本身就是信息：放逐不是惩罚而是无奈；playful edge 消失提示话题从玩笑转入正题；Not all of them 的限定把最危险的那批人留在画面之外。",
  r="把杀不死听成制度的死角：最强的一批没有被清理，后面任何闯地牢或结盟的决定都会踩这条线。"),
 dict(q=Q(317,320,323),
  u="Oriel 说听说国王两天后要办假面舞会，她问他是否出席；他说不确定，但错过这样一个放荡之夜会很可惜，他已经爱上了那里的种种纵欲。",
  k=["masquerade ball","in two days","changing the subject","lascivious night","grown fond of"],
  w="changing the subject 标明话题转换，舞会消息被放在气味与 Fallen 话题之后出现；两天后与舞会把时间与场合同时钉住，接下来所有行动都要赶这个节点。",
  r="把舞会听成倒计时而非背景板：两天时间是她查书、试探、做决定的窗口。"),
 dict(q=Q(344,347),
  u="她反复想 Evren 说的王冠由阴影构成，琢磨他指的是被阴影环绕还是被阴影感染，并咬住嘴角；如果想要答案就只有一条路：必须闯入国王地牢，还必须与正在被所有人追捕的那位 Fallen 一起去。",
  k=["surrounded by shadow or infected by it","only one thing to do","break into","very Fallen that everyone was hunting","bit the corner of my lip"],
  w="surrounded 与 infected 两个候选词把梦中话语拆成可争论的两种含义，猜测本身在推进情节；最后一句领起的并列把闯地牢与带上追捕对象绑在同一行动里，风险与目标同框出现。",
  r="读到最后一句时停住：她要找的答案在地牢里，而她要带的人正是全境追捕的对象；本章在决定落下处收束，不给结果。"),
]

flat = re.sub(r"\s+", " ", " ".join(lines)).strip()
segs = re.findall(r"[^.!?]+[.!?]", flat)
def find_sent(pref):
    for i,s in enumerate(segs):
        if pref in s and not s.strip().startswith("”"):
            out=s.strip()
            if out.startswith("“") and not out.rstrip().endswith("”") and i+1<len(segs):
                out=out+" "+segs[i+1].strip()
            return out
    for s in segs:
        if pref in s: return s.strip().lstrip("” ").strip()
    raise SystemExit("vocab sentence not found: "+pref)
vocab = [
 ("### ⭐⭐⭐ 高级", [
   ("masquerade","假面舞会的；化装的","masquerade ball"),
   ("lascivious","放荡的；好色的","lascivious night"),
   ("debauchery","纵欲；放荡行为","debauchery"),
   ("imprisoned","被囚禁的","imprisoned in the dungeons"),
   ("distraction","使人分心的事物；干扰","perfect opportunity for distraction"),
   ("schmoozing","社交应酬；搞关系","political schmoozing"),
 ]),
 ("### ⭐⭐ 进阶", [
   ("sanctuary","避难所；圣地","sanctuary for years"),
   ("snippets","碎片；片段","snippets of real people"),
   ("scrubbed","洗刷干净的","scrubbed, cleaned, and polished"),
   ("territorial","领地性的；划地盘的","territorial marker"),
   ("in-between","中间状态；两不靠的境地","wretched in-between"),
   ("investigation","调查；查证","your investigation is going"),
 ]),
 ("### ⭐ 常用", [
   ("breath","呼吸；一口气","holding my breath"),
   ("curses","诅咒（复数）","forbidden for anyone but our royals"),
   ("conversation","谈话；交谈","end the conversation"),
   ("small nod","微微点头","small nod"),
 ]),
]

nav = [
 ("一句话概括","Thalia 深夜回到 Harbor District 的住处，念及自己与 Evren 自 Investiture 起在 Ignisian Stronghold 同住了七年，却发现 Evren 的房间温暖已冷；梦中 Evren 警告别去找他、阻止不了对方，阴影构成的王冠将让世界也成为阴影；一周未进 Library 后她回来查恶魔书籍寻找解法，Dorian 当面表示愿帮忙寻找 Evren；Oriel 从她身上闻到蜂蜜与死亡的气味，蜂蜜来自 Evren 的外套、死亡却不是她的，并说明 Fallen 因杀不死才被放逐、最强大的并未被清除；得知国王两天后办假面舞会后，她决定闯入国王地牢，并与被所有人追捕的 Fallen 同行。Evren 去向本章未明示：本章只有梦中声音与变冷的房间提示其缺席，未断言其生死。"),
 ("情感弧线位置","从深夜归来时的身体疲惫与旧居温暖变冷起步，经梦中双脚被冻住、只能听见警告的无力感，转入回到 Library 时屏住呼吸的小心翼翼；查书获得可操作知识后平稳下来，再被气味追问与 Fallen 不可杀的内幕重新搅动，最终收束为闯地牢的决定。"),
 ("Tropes 兑现/反转","兑现梦境警告型钩子：Evren 在梦中连续给出别来找我、阻止不了对方、阴影王冠三段信息，把抽象危机具体化；反转在于气味归属，被指出满身蜂蜜与死亡气息的不是气味主人，蜂蜜属于缺席的 Evren，死亡也不是她的、本章未明示来源；以及被放逐的 Fallen 恰恰因为杀不死，最危险的一批并未被清除。"),
 ("人物弧线","Thalia 从梦里想救人却迈不动步，到醒来后独自查书，再到被问要不要求助时只强调自己能读书；结尾她把解法押在闯入地牢上，主动性从防守转为出击。Evren 只以房间、梦境声音与气味缺席式在场，去向本章未明示。"),
 ("叙事手法","现实段落用长句铺陈港口夜色、房间旧物与查书清单，梦境段落切成短句对话与身体感受，两种节奏对照在场与缺席；结尾把梦中原句重新拿来逐词设问，让回忆本身成为推理起点。"),
]

out = []
out.append('---\n状态: 未读\nmodified: "2026-12-13"\n---\n')
out.append("# 12. Chapter 12: Thalia\n")
out.append("## 本章导航")
for name, txt in nav: out.append(f"- **{name}**：{txt}")
out.append("\n## 精读")
for i,b in enumerate(blocks,1):
    assert re.sub(r"\s+"," ",b["q"]) in flat, f"quote {i} not verbatim"
    for kw in b["k"]:
        assert kw.lower() in b["q"].lower(), f"keyword {i} {kw}"
    out.append(f'> **原句 {i}:** "{b["q"]}"')
    out.append(f"**中文理解**：{b['u']}")
    out.append(f"**关键词**：{'、'.join(b['k'])}")
    out.append(f"**为什么这样写**：{b['w']}")
    out.append(f"**读者视角提示**：{b['r']}")
    out.append("")
out.append("## 本章词汇")
for title, items in vocab:
    out.append(title)
    out.append("| 词/短语 | 释义 | 例句 |")
    out.append("|---|---|---|")
    for w,d,pref in items:
        sent = find_sent(pref)
        assert sent in flat
        assert "|" not in sent
        out.append(f"| {w} | {d} | {sent} |")
    out.append("")
out.append("## 一句话总结")
out.append("Thalia 在梦中得到 Evren 关于阴影王冠的警告后回到 Library 查阅恶魔书籍寻找解法，面对 Dorian 的帮助提议只强调自己能读书；Oriel 从她身上的蜂蜜与死亡气味追问，并说明 Fallen 因不可杀而被放逐、最强大的并未被清除，又提到两天后的假面舞会；Thalia 由此决定闯入国王地牢、与被追捕的 Fallen 同行寻找答案。Evren 去向本章未明示。")
text = "\n".join(out) + "\n"
dest = root/"ch13 chapter 12 thalia.md"
dest.write_text(text, encoding="utf-8")
for i,b in enumerate(blocks,1):
    ws = b["q"].split()
    print(i, len(ws), " ".join(ws[:6]))
print("wrote", dest, len(text.encode()))
