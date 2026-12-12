import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch12_chapter_11.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("I mustered some courage and texted him","reach out tomorrow.",
 "Allie mustered courage 发去折页观察，问是否 further questioned guard，还提 guest 可能有 accomplice 在 getaway car 外接应 novella；three dancing dots 出现后没 text 跟进，她决定睡了，希望他明天 reach out。",
 "mustered some courage, dog-eared page, questioned the guard further, accomplice, getaway car, dancing dots, mulling over",
 "mustered some courage 把发短信写成克服怯场，accomplice 与 getaway car 则是她主动递出的新推论；dancing dots 的输入状态停在半空，沉默本身成为 Zach 的回答。",
 "折页线索终于递出去了。Allie 的主动越界与 Zach 的沉默并置，后面他不回信的冷处理会成为关系张力。"),
("My home—I liked to call it a cabin—was located at the end of a cul-de-sac","state-of-the-art kitchen.",
 "Allie 的家是向父母租的 cabin，在 cul-de-sac 尽头、离镇中心约一英里，有 skylights 引自然光、stone fireplace 与小而全能的 state-of-the-art kitchen。",
 "cul-de-sac, about a mile, skylights, natural light, stone fireplace, state-of-the-art kitchen",
 "cabin 的昵称与 cul-de-sac 的尽头位置把家写成退隐角落，skylights 与 stone fireplace 则显示这份退隐是布置过的生活。",
 "家是 Allie 的基线：父母周游世界、她独居工作。后面的烘焙与推理都从这间小屋出发，读者先记住它的位置。"),
("Sheepishly, she worked her lower lip between her teeth.",
 "She’d been going for a month.",
 "Vanna sheepishly 道歉晚餐发言 rude、说 enjoy partnering，承认抢 mother 的 questioning 是 beyond selfish、是出于 protective exhausted 的母亲；Allie 心想 therapy 做了月余、或许起效了。",
 "sheepishly, enjoy partnering with you, rude, protective, exhausted, beyond selfish, therapy",
 "bundled 与 stamped 把 Vanna 的到访写成风雪夜访，道歉的长串细节则把她的自我复盘逐项摆出；therapy 一词被 narrator 点作可能的改变来源，玩笑里藏着认真。",
 "Vanna 的道歉是关系修复的信号。她从抢话者变成来帮忙的人，后面的 ClueCrew 结盟由此成立。"),
("Is he the boy who’s a man?","There’s nothing to spill.”",
 "Allie 问 Councilman Stevenson 是否 boy who’s a man，Vanna stammer 后说没什么可 spill。",
 "boy who’s a man, first-name basis, spill",
 "first-name basis 的推断链把 Parker 的名字变成关系证据，nothing to spill 的否认随即把八卦挡回去，越挡越显得有内容。",
 "Parker 的 councilman 身份先记。后面 Vanna 的 source 信息都出自这个人。"),
("“What are we making?” Vanna asked.","special requests",
 "PLACEHOLDER_ORDERS", "x", "x", "x"),
("No. He hadn’t texted. He hadn’t emailed me, either.","up to his ears in the investigation.",
 "PLACEHOLDER_ZACH", "x", "x", "x"),
("A few months ago in a moment of silliness",
 "dubbed the ringleader.",
 "Allie 回忆几月前关于 Jason Gardner 他杀的 silliness：Tegan 从儿童节目 hear clue crew 建议组名，她 usual first suppositions 故被 dubbed ringleader。",
 "moment of silliness, clue crew, suppositions, ringleader",
 "clue crew 的组名来源被追溯到儿童节目，ringleader 的封号随即解释 Allie 在三人组中的推理位置。",
 "ClueCrew 的规矩在这里恢复：Allie 主理推测、列格。后面嫌疑表的每一列都按这套方法建。"),
("I wakened the computer and typed a command in the search engine.",
 "since that time.",
 "Allie waken computer 在 search engine 输入命令，跳出 Wikipedia 页：Gilbert Quackenbush 在 Stanford 的 Cecil H. Green Library 做 curatorial assistant 起步，后搬 New York 在 famous gallery 学行，2010 在 Charlotte 开自己 firm，自那时起是 ABAA member。",
 "search engine, curatorial assistant, learned the trade, launched his own firm, ABAA member",
 "set aside 与 fold 把 baking 动作写成推理的暂停键，Wikipedia 的履历随即以建成百科的口吻摆出；ABAA member 的缩略语留给下一句解释，悬念被一个缩写吊住。",
 "Gilbert 的职业履历先钉死：Stanford 助理、纽约学徒、Charlotte 开业、ABAA 会员。他的权威在后面质疑 Dalton 与 Xenia 时都有出处。"),
("Gilbert was married, but his wife passed away five years ago.",
 "no one wished him ill.”",
 "Allie rundown：Gilbert 已婚、妻子五年前去世、无子女，primary family——两兄一姐——住在 Greensboro，他出生于此；他留北卡追事业让 Allie 相信他们是 close-knit family，没人 wished him ill。",
 "passed away five years ago, children, primary family, brothers and a sister, Greensboro, close-knit family, wished him ill",
 "rundown 一词把网页信息转成口头简报，close-knit family 的判断随即把家人从嫌疑名单里划出；stayed in North Carolina 的留守细节被读成亲情证据。",
 "家人先排除。Gilbert 的死亡动机不在亲属圈，后面的嫌疑表因此只列 inn 里的客人。"),
("Freddy is the main suspect because the police found a vial of diazepam in his room",
 "when he says he’s innocent.”",
 "Freddy 因 vial 与 debt 成 main suspect，但 Allie believe 他 innocent；录入各人 alibis 时不 weigh 真伪。",
 "main suspect, vial of diazepam, in debt, believe him, innocent",
 "main suspect 的判定随即被 believe him 的个人直觉对冲；alibis 不 weigh 真伪的声明把表格定位为原始材料而非结论。",
 "嫌疑表的骨架在此立起。每列后面填的 motive 与 alibi，都会成为逐人核对的题目。"),
("Yes. He works as a process server.",
 "she murmured.",
 "Allie 说 Yale 是 process server、大概收入 decent 但是否 overextended 不知，他与 Freddy 有 beef：老友却没帮他 scholarship 上 law school；Vanna murmured resentment 是好 motive。",
 "process server, decent money, overextended, beef with Freddy, scholarship to law school, resentment",
 "beef 一词把积怨说成口语的牛肉块，resentment 随即被 Vanna 译成法律语言的 motive；overextended 的财务猜测留下一个待核的缺口。",
 "Yale 的动机链先记：奖学金未帮。Kiki 的收入则留待 Joint 一行去问 Jenny。"),
("I’d say jealousy.",
 "to get in his uncle’s good graces?”",
 "Allie 说 I'd say jealousy、也许与 parents 有关、不确定，他想当 uncle 的 favorite nephew，不排除把 pills 藏 Freddy 房去 frame 他；Vanna 问他是否偷 novella 以后再 turn up 当 hero，wiggling head 说 to get in his uncle's good graces，Allie 应 good thought 并加入 Ozzie 列。",
 "jealousy, favorite nephew, hidden the pills in Freddy’s room, frame him, turn up with it, hero, good graces",
 "frame him 的栽赃动词与 hero 的英雄词在同一列里并存，Ozzie 的两种可能动机（一栽一讨好）被并排放在表格中；good thought 的确认把 Vanna 的猜想正式录入。",
 "Ozzie 的列里有两条 motive：栽赃与讨好。哪条成立，取决于 novella 后来在谁手里出现。"),
("“What if he reneged on someone’s loan due to a bad credit score",
 "embarrass the old coot,",
 "PLACEHOLDER_LENDER", "x", "x", "x"),
("“Don’t forget about Felicity Bobb,” Vanna chimed.",
 "a tigress lies within.”",
 "Vanna chimed 提醒别忘 Felicity Bobb：外表 sugar and spice and everything nice，内里 promise 有 tigress 躺着。",
 "sugar and spice, everything nice, tigress lies within, outside",
 "sugar and spice 的甜与 tigress 的凶在同一句里对撞，外表与内里的对照把 Felicity 从温顺妻子翻成待爆发的角色，收尾一词直接把气氛从推理拉回悬念。",
 "Felicity 的新标签是 tigress。后面她再以温柔面目出现时，读者要记着 Vanna 的这句警告。"),
]
blocks[4]=("“What are we making?” Vanna asked.",
 "in the investigation.",
 "PLACEHOLDER_ORDERS2", "x", "x", "x")
blocks[4]=("“What are we making?” Vanna asked.",
 "washed her hands.",
 "Allie 列今日订单：两打 chocolate muffins 给 Blessed Bean、gingerbread men 给 Big Mama's Diner 的 kiddie party、两大 cherry-rosemary cheesecakes 给 Perfect Brew、四打 double-thick chocolate pecan cookies 给 Jukebox Joint；Vanna 说 got it、穿 apron 戴 mesh chef's cap 洗手，问 who do you think did it，Allie 反问 did what，Vanna 说 murder 还能是什么，问是否昨晚同桌的人、Zach 有无透露。",
 "Two dozen chocolate muffins, kiddie party, cherry-rosemary cheesecakes, double-thick chocolate pecan cookies, slipped on an apron, chef’s cap, washed her hands",
 "订单清单以钢琴谱般的节奏报出四家客户，slipped on 与 washed hands 的动作随即把 Vanna 拉回厨房工人位置；who did it 的直问则把烘焙时间变成推理时间。",
 "四张订单先记清客户与数量。后面去 Joint 送 cookies 时问 Kiki 财务，正是这张单子派出去的顺路。")
blocks[5]=("“No.” He hadn’t texted. He hadn’t emailed me, either.",
 "up to his ears in the investigation.",
 "PLACEHOLDER_ZACH2", "x", "x", "x")
blocks[5]=("“Has Zach told you anything?”",
 "in the investigation.",
 "Vanna 问 Zach 有无透露，Allie 说 no：他没 text 也没 email，她 miffed 于他的 lack of communication，难道不关心她的 well-being 与又见一具尸体？随即 pity party over 自我制止：他们会 talks in time，他大概 up to his ears in investigation。",
 "told you anything, hadn’t texted, hadn’t emailed, miffed, lack of communication, well-being, another dead body, pity party over, up to his ears",
 "miffed 与 pity party over 的自我调侃把抱怨写成自嘲，up to his ears 的习语则替 Zach 的沉默找到了忙碌的解释，情绪在两句之间完成冷却。",
 "Zach 的沉默在这里有了双解：忙或冷。Allie 选择先信忙，后面她再发折页短信时，心态已在此预演。")
blocks[12]=("“What if he reneged on someone’s loan due to a bad credit score",
 "caught in the act by Mr. Quackenbush?”",
 "PLACEHOLDER_LENDER2", "x", "x", "x")
blocks[12]=("“Mr. Scroggie is a tough-as-nails lender.",
 "caught in the act by Mr. Quackenbush?”",
 "Vanna 转述 source：Scroggie 是 tough-as-nails lender、主要做 high-risk loans；若他因 bad credit score 或发现 borrower 申请 discrepancies 而 reneged，borrower 可能 lash out 偷 novella 来 embarrass 老家伙。",
 "tough-as-nails lender, high-risk loans, reneged, bad credit score, discrepancies, lashed out, embarrass",
 "tough-as-nails 的硬度与 reneged 的反悔动作把 Scroggie 的放贷风格写成得罪人的机器，embarrass 与 caught in the act 则把盗书动机从求财换成报复。",
 "放贷报复说至此入表。它与求财说并列，后面核对 Scroggie 的贷款记录就能验证。")
blocks=[b for b in blocks if b[2]!="x"]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 11. Chapter 11\n\n## 本章导航\n")
out.append("- **一句话概括**：Allie 把折页观察发给 Zach 无回音，周日 Vanna 穿 park 来帮忙并道歉，两人在厨房建起嫌疑表：Gilbert 履历与家人先排除，Freddy、Yale、Ozzie 各列 motive，Scroggie 的放贷旧怨成为新方向，章末 Vanna 警告 Felicity 内里是 tigress。")
out.append("- **情感弧线位置**：从短信无回的失落经道歉与结盟的回暖，转入制表推理的兴奋，最后以 tigress 警告收紧。")
out.append("- **线索结构**：嫌疑表按人列 motive 与 alibi，家人与店员先排除，放贷报复与求财两说并列待验。")
out.append("- **人物弧线**：Vanna 从抢话者变为道歉的结盟者，Allie 的推测欲在制表中有序释放，Zach 的沉默成为关系暗线。")
out.append("- **叙事手法**：家中日常开场，烘焙订单为幕，嫌疑表逐列填写推进，最后以人物警告收束。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("accomplice","同谋",{"s":"one of the guests might have had an accomplice waiting outside in a getaway car","e":"in a getaway car"}),("getaway","逃逸的",{"s":"in a getaway car to receive the novella","e":"to receive the novella"}),("ringleader","领头人",{"s":"I was dubbed the ringleader.","e":"I was dubbed the ringleader."}),("curatorial","策展的",{"s":"worked as a curatorial assistant while at Stanford University","e":"at Stanford University"}),("reneged","反悔，拒绝履行",{"s":"What if he reneged on someone’s loan due to a bad credit score","e":"on someone’s loan"}),("tigress","雌虎",{"s":"I promise you a tigress lies within.”","e":"a tigress lies within.”"})]),
("⭐⭐ 进阶",[("mustered","鼓起勇气",{"s":"I mustered some courage and texted him","e":"and texted him"}),("sheepishly","不好意思地",{"s":"Sheepishly, she worked her lower lip between her teeth.","e":"she worked her lower lip between her teeth."}),("miffed","有点恼怒",{"s":"I was miffed about his lack of communication.","e":"about his lack of communication."}),("suppositions","推测",{"s":"I was usually the first to come up with suppositions","e":"come up with suppositions"}),("resentment","怨恨",{"s":"Resentment is a good motive,” she murmured.","e":"is a good motive,” she murmured."}),("oppo","反对派的（opp research）",{"s":"he has used it for oppo research.”","e":"for oppo research.”"})]),
("⭐ 常用",[("cabin","小木屋","I liked to call it a cabin"),("stove","炉子","placed them on the stovetop."),("cookies","曲奇","Four dozen double-thick chocolate pecan cookies for Jukebox Joint."),("list","清单","Create a list of suspects.”"),("suspect","嫌疑人","Create a list of suspects.”"),("hero","英雄","be a hero?")]),
]
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {e if not isinstance(e,dict) else ee} |")
parts.append("\n## 一句话总结\nAllie 把折页线索发给沉默的 Zach，周日与道歉而来的 Vanna 在厨房建起嫌疑表：家人与店员先排除，Freddy、Yale、Ozzie 与 Scroggie 的放贷旧怨各列 motive，章末以 Felicity 内里的 tigress 警告收束。")
(book/"ch12 chapter 11.md").write_text("\n".join(parts))
print("written",len(blocks))
