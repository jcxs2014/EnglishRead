import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch20_chapter_19.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("Standing on the sidewalk outside the shop to the right was the tall and lean actor in Dickensian gear",
 "I could use some help.”",
 "店外 sidewalk 右侧站着 tall lean 的 Dickensian gear 演员，Puttin Glitz 顾客将受益于他的 talent；他 hail Tegan raise arm 说 got a minute、could use some help，带 slight Irish accent。",
 "tall and lean actor, Dickensian gear, reap the benefits of his talent, hailed, raising an arm, Got a minute, slight Irish accent, could use some help",
 "reap the benefits 的收获动词把表演写成可分的红利，raising an arm 的招手随即把求助写成舞台动作；slight Irish accent 的口音注脚则预告后面的 british accent 评判。",
 "Quinlan 的出场先记三样：高瘦、Dickens 装扮、爱尔兰口音。他下午的任务在下一块公布。"),
("I’m to recite the opening of stave 3 of A Christmas Carol all afternoon.”",
 "slipped his thumbs beneath the lapel of his waistcoat, and grinned.",
 "Quinlan 说下午 recite stave 3 opening；Tegan 问有人听吗，他答 lured a sizeable crowd、毕竟 I'm a star，tongue in cheek 说完 slipped thumbs beneath lapel of waistcoat 并 grin。",
 "recite the opening of stave 3, all afternoon, paying attention, lured a sizeable crowd, I’m a star, tongue in cheek, thumbs beneath the lapel of his waistcoat, grinned",
 "lured 的引诱动词把听众写成被钓来的鱼，tongue in cheek 的吐舌随即把 star 的自夸标记为玩笑；thumbs beneath lapel 的绅士姿势则把玩笑收进礼仪里。",
 "Quinlan 的 crowd 先记为自夸口径。后面他请二人评 accent 时，这份自信会被要求兑现。"),
("I’m a real mountain man, like my father before me, rest his soul.”",
 "tell me if my British accent is good enough?”",
 "Quinlan 自称 real mountain man 如父（remove top hat 放 over heart），Allie sorry for loss，他 quip Don't be、父亲活着、是 drinker 与 womanizer 被 mum kicked out、soul 不再欢迎 Bramblewood；他 knuckle Tegan 手臂，请二人听 spiel 评 British accent 是否好。",
 "real mountain man, rest his soul, placed it over his heart, Don’t be. He’s alive, drinker and a womanizer, kicked him out, soul is no longer welcome in Bramblewood, knuckled Tegan on the arm, listen to my spiel, British accent is good enough",
 "rest his soul 的悼念套语被 He's alive 当场反转，kicked him out 的驱逐随即把家庭史写成母亲的单方审判；knuckled on the arm 的轻碰则把求评从表演转成私下请托。",
 "Quinlan 的父亲笑话先记为口头禅式的反转。他请评 accent 的请求，把三人关系从偶遇推向合作。"),
("I haven’t picked up any bad vibes since I arrived.”",
 "she hugged Noeline.",
 "Grimshaw flutter fingers by temple 说没 bad vibes、自分 tuned in 且 plugged in Internet，会在 social media glowingly 推荐 Amber Lantern 并称 best inn in world（Allie 心衬 stretch）；她说 rooms 会 booked well into future 并 without warning hug 住 Noeline。",
 "fluttered the fingers of one hand by her temple, bad vibes, tuned in, plugged in on the Internet, speak glowingly, best in the world, booked well into the future, Without warning, hugged Noeline",
 "no escape route 的堵截地形把安慰写成围困，plugged in 的插电词随即把超能力换成网络运营；Without warning 的突袭拥抱则把好意写成身体的强行。",
 "Grimshaw 的安慰先记为围困式善意。她 plugged in 的自夸，后面会与她 listen to luggage 的追问形成对照。"),
("You know, Allie,” Noeline said, “you had the right idea about the stepping stool.”",
 "it was empty.”",
 "Noeline 说 stool 主意对；Tegan glower 问 Allie 是否忘了告诉她，Allie 解释 Helga 与她逮 Xenia snooping stool、理由 iffy，她 wonder 是否有 hidden compartment 藏 novella 待 thief/killer recovery；Noeline 说 there is a compartment 但 alas empty。",
 "right idea about the stepping stool, glowered, forget to tell me, caught Xenia snooping, iffy reason, hidden compartment, stashed the novella, recover at a later time, There is a compartment, alas, it was empty",
 "glowered 的瞪眼把信息差写成朋友的账，stashed 与 recover 的藏取动词随即把 compartment 写成凶手的保险箱；alas 的叹词则把空箱写成希望落空的瞬间。",
 "Stool 暗格被证实存在又被证实为空先记。它排除了 inn 内最显然的藏匿点，Tegan 的 hiding spots 计划因此失去最顺手的目标。"),
("Where else do you think the book could be?” Mrs. Grimshaw asked, her eyes glittering with intrigue.",
 "They found the vial in a trash bin.”",
 "Grimshaw 问书还能藏哪、police 是否查 luggage 是否 thorough，并批评 mysteries 里 police lackadaisical/sloppy、不 sharp on top of things；Allie 力挺 Zach excellent/diligent/observant，说他与 partner searched all rooms、went through personal belongings，在 trash bin 找到 vial。",
 "glittering with intrigue, check all the guests’ luggage, thorough, lackadaisical or sloppy, sharp, On top of things, excellent at his job, Diligent, Observant, searched all the rooms, went through personal belongings, trash bin",
 "glittering with intrigue 的眼神把八卦写成发光，lackadaisical 与 sloppy 的双贬随即把 police 写成类型小说的惯性差评；searched all rooms 的全称则把 Zach 的工作量写到无死角，与差评形成正面顶撞。",
 "Zach 的 thorough 先记为 Allie 的担保词。后面二人偷查空手而归时，这句担保会被事实回收。"),
("A vial of sedatives,” Ozzie said as he walked through the front door.",
 "waving one hand overhead as a good-bye.",
 "Ozzie 进门答 vial of sedatives，引 Grimshaw 问 son 如何了；他 shirt rumpled、lip bleeding，说 ran into a fence、took a fall bonked face、dumb move，weave slight 令 Allie 疑 drunk；他说 nah、Steri-Strip 或两张加 sleep 可治，走向 elevator 并挥手 overhead 告别。",
 "vial of sedatives, front door, rumpled, lip was bleeding, ran into a fence, took a fall, bonked my face, Dumb move, weaved slightly, Was he drunk, Steri-Strip, proceeded to the elevator, waving one hand overhead",
 "bonked my face 的卡通动词把伤势写成自找的笨拙，weaved slightly 的摇晃随即把醉酒的可能挂在步态上；Steri-Strip 的轻描淡写则把流血降格为小伤，与后面的 beating 猜想形成落差。",
 "Ozzie 的伤先记外观与说辞：fence、fall、bonked。说辞的卡通感与步态的不稳，是 Allie 起疑的第一组细节。"),
("She sneaked back to the foyer. I trailed her.",
 "He’s here.”",
 "Tegan sneak 回 foyer，Allie trailing，无人时她 peek parlor/living/windows 报 coast clear、Mom 在 office、Grimshaw 在 gazebo；她移到 reception desk 输 code 开 cabinet、snag universal key 说 follow me，上二楼说 Ozzie 在房、不能 sneak 进他房。",
 "sneaked back to the foyer, trailed her, peeked into the parlor, coast is clear, office, gazebo, tapped in a code, open a cabinet, snagged a universal key, Follow me, climbed the stairs, can’t sneak into Ozzie’s room",
 "sated 的饱足状态把偷查写成饭后的散步，snagged 的顺手一捞随即把 universal key 写成失窃的常备物；coast is clear 的惯用语则把二楼的走廊写成已清场的舞台。",
 "Tegan 的开锁动作先记位置与顺序：desk、code、cabinet、key。她们避开 Ozzie 房的选择，暗示二人心知他刚回来。"),
("Even if we did, if my guess was correct, he might have disposed of the novella",
 "Using the pass key, Tegan slipped inside.",
 "Allie 猜即便进 Ozzie 房，他可能已 disposed novella 并挨 beating（haggle price 或 demanded more money），偷书是否 establish 他是 killer 存疑；Tegan 说查 Xenia 房找 contacts/associates，rapt door 说 housekeeping 无人应，mother 说她 hike 有 little time，她用 pass key 滑入，Allie 跟进。",
 "disposed of the novella, taken a beating, haggled over the price, Demanded more money, establish he was the killer, check out Xenia’s room, contacts and other associates, sotto voce, rapped on the door, Housekeeping, pass key, slipped inside",
 "disposed of 的处置词把赃物写成已消失的过去式，haggled over the price 的讨价还价随即把 fence 交易写成价格谈崩的暴力；sotto voce 的低声则把敲门写成表演给走廊听的借口。",
 "Ozzie 的 fence 猜想先记为 Allie 的推测链：卖书、谈价、挨打。她们转查 Xenia 房，是因为 Ozzie 房已不可进。"),
("Helga must have cleaned the room. It’s as neat as a pin.",
 "and this is a bust.”",
 "Helga 把 Xenia 房清洁得 neat as a pin；Tegan 跨 dresser 开 drawer 问 address book/notepad，Allie peek closet 见 dresses/shoes 无 paraphernalia，想起她 snooping parlor 时 nabbed leather backpack；Allie 推她自 Helga 找到 missive（知她识 Gilbert）后 now toting 所有重要文件与 tech 物，此行 bust。",
 "cleaned the room, neat as a pin, opened a drawer, address book, notepad, peeked into the closet, Dresses and shoes, paraphernalia, nabbed a leather backpack, snooping in the parlor, missive about Xenia knowing Gilbert, toting all her important documents, tech-related things, this is a bust",
 "neat as a pin 的谚语把清洁写到针尖的整齐，paraphernalia 的杂物词随即把空房间的缺失写成有意搬空；toting 的随身携带则把 documents 的去向写进她的 backpack，missive 的发现成为搬家的时间点。",
 "Xenia 房空先记为搬空而非没住过。missive 的时间线把她的戒备系在 Helga 翻房之后。"),
("If you were a novella,” Tegan said,",
 "Let’s go.”",
 "Tegan 问 novella 若是人藏哪，Allie 答 not here 会得 cooties；二人搜 dresser/closet came up empty，Allie 说 Zach 与 Bates thorough、此 bust 越久越可能被抓，Tegan reluctantly 合意离开。",
 "where would you be hiding, cooties, sneaked to the dresser, came up empty, thorough, caught, Let’s go",
 "understatement 的轻描把 tornado 的破坏写成含蓄的认领，cooties 的孩童病名随即把搜索写成玩笑的避疫；came up empty 的赌博词则把空手写成抽奖落空，与 thorough 的担保回收。",
 "Yale/Kiki 房的乱先记为生活痕迹而非藏匿现场。cooties 的玩笑缓解了偷查的紧张，也标记着二人确实无所获。"),
("As I strode through the door, I spotted Felicity fending off her sister.",
 "reminded me of a warrior statue come to life.",
 "Allie 进门见 Felicity 穿 pink wispy outfit 如 Sugar Plum Fairy，以 one arm batting sister Rae（helmet-shaped hair、stone-gray suit 如 warrior statue come to life）。",
 "fending off her sister, pink wispy outfit, Sugar Plum Fairy, helmet-shaped hair, stone-gray pant suit, warrior statue come to life",
 "in less than an hour 的速度把见面写成突击造访，signature label 的品牌封口随即把礼盒写成 Allie 的信物；Sugar Plum Fairy 与 warrior statue 的童话/雕像并置，则把姐妹的体型差写成公主与战士的对位。",
 "Legal Eagles 的造访先记为送甜借谈话。进门第一眼的姐妹对位，会在下一块的财务争吵里变成权力对位。"),
("She’s sick. The bills are piling up.”",
 "Was she an Internet wiz like Tegan? Or psychic?",
 "Rae 说 Tinsley she's sick、bills piling up，Felicity 与 Freddy 拖欠 student loans 与 doctors fees 且 flat broke，她 reviewed accounts；Felicity yell How dare you 并斥 no right/none、inserting yourself，Allie 暗想 Rae 如何 gained access（passwords？guessed？Internet wiz 如 Tegan？psychic？）。",
 "She’s sick, bills are piling up, behind in paying off his student loans, doctors’ fees, flat broke, reviewed your accounts, How dare you, gained access, passwords, guessed them, Internet wiz, psychic",
 "piling up 的堆叠动词把账单写成山，flat broke 的口语破产随即把 Freddy 的体面掀掉；gained access 的入侵词把姐姐的关心写成未经许可的登录，wiz 与 psychic 的并列则把越界方式悬置。",
 "Rae 查账的越界先记。她掌握的财务细节比 Felicity 愿意承认的多，这份多余的知情是二人决裂的导火索。"),
("He broke my heart,” Rae said, stifling a sob.",
 "Our financial issue is temporary.”",
 "Rae stifling sob 说 he broke my heart、promised 却没、deflated 如 scorned woman；Felicity 软声说 sorry 他没回来、没兑现 promises，但 Freddy nothing like brother、won't break her heart、是个 good guy、financial issue temporary。",
 "broke my heart, promised, scorned woman, nothing like his brother, won’t break my heart, good guy, financial issue is temporary",
 "known as a roughneck 的行话翻译把贬义回收为工种名，scorned woman 的被弃标签随即把 Rae 的愤怒还原为情伤；nothing like his brother 的对照则把 Freddy 从 Bobb 家族里单独摘出，temporary 的时限词把债务写成会过去的天气。",
 "Freddy 与哥哥的切割先记。Rae 的恨被还原为被抛弃的私怨后，她指控 Freddy 的可信度同步下降。"),
("He sighed. “Look,” he whispered under his breath so others wouldn’t hear him,",
 "drained from Felicity’s face.",
 "他 whisper 自己才是 supposed to talk to suspects 的人、命她 leave，她求先说 Ozzie suspicions 被 not now 拒，他 broke eye contact zero in 要 chat with husband，Felicity color drained。",
 "wasn’t a lie, supposed to be talking to suspects, need to leave, suspicions about Ozzie Crockett, Not now, broke eye contact, zeroed in on Felicity, chat with your husband, color drained from Felicity’s face",
 "narrowed 的眼神把重逢写成审问开场，wasn’t a lie 的补正随即把 treats 的借口写成半真；broke eye contact 的回避动作则把拒绝说给第三人听，color drained 的褪色把 Felicity 的恐慌写在脸上。",
 "Zach 的到场把 Allie 的私下探访公开化。Felicity 的 drained 颜色，成为下一章盘问 Freddy 的预告色。"),
]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 19. Chapter 19\n\n## 本章导航\n")
out.append("- **一句话概括**：Quinlan 在店外请 Tegan 与 Allie 评 British accent；二人去 inn 得知 stool 暗格为空、Zach 已 thorough 搜房，Ozzie 带伤归来后她们偷查 Xenia 与 Yale/Kiki 两房皆空手；Allie 送 cookies 去 Legal Eagles，撞见 Rae 与 Felicity 女儿财务争吵，Zach 到场点名要谈 Freddy。")
out.append("- **情感弧线位置**：从 Quinlan 的轻快玩笑进入 inn 的压抑，偷查时转为紧张，最后在办公室的家庭争吵与 Zach 的到场中收束为公开盘问的压力。")
out.append("- **线索结构**：stool 暗格排除、Zach 搜房担保回收、Ozzie 带伤说辞与 fence 猜想、两房偷查皆空，财务线（Rae 查账、哥哥 roughneck）补全 Freddy 家庭背景。")
out.append("- **人物弧线**：Quinlan 从表演者转为请托者，Tegan 从同行者转为开锁偷查的行动者，Rae 的愤怒被还原为情伤，Felicity 的 drained 脸色预示盘问。")
out.append("- **叙事手法**：店外闲谈引入 inn，偷查动线串联两房，送甜造访把财务争吵带入办公室。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("Dickensian","狄更斯式的",{"s":"tall and lean actor in Dickensian gear","e":"Dickensian gear"}),("tongue in cheek","开玩笑地",{"s":"tongue in cheek, slipped his thumbs","e":"tongue in cheek"}),("spiel","整套说辞",{"s":"listen to my spiel and tell me","e":"my spiel"}),("nonrefundable","不可退款的",{"s":"requesting all of their nonrefundable deposits back","e":"nonrefundable deposits back"}),("lackadaisical","漫不经心的",{"s":"the police are lackadaisical or sloppy.","e":"lackadaisical or sloppy."}),("paraphernalia","杂物，用品",{"s":"Dresses and shoes. No other paraphernalia.","e":"No other paraphernalia."})]),
("⭐⭐ 进阶",[("hidey-hole","藏匿处",{"s":"I had no idea a hidey-hole existed","e":"a hidey-hole existed"}),("snooping","窥探",{"s":"caught Xenia snooping around the stool","e":"snooping around the stool"}),("missive","信件，函件",{"s":"found the missive about Xenia knowing Gilbert","e":"the missive about Xenia knowing Gilbert"}),("cooties","（孩童语）脏病，虱子",{"s":"I might get cooties.","e":"get cooties."}),("wispy","轻飘飘的",{"s":"Dressed in a pink wispy outfit","e":"pink wispy outfit"}),("flummoxed","困惑不解的",{"s":"flummoxed as to how to intervene.","e":"flummoxed as to how to intervene."})]),
("⭐ 常用",[("actor","演员",{"s":"tall and lean actor in Dickensian gear","e":"lean actor in Dickensian gear"}),("crowd","人群",{"s":"I’ve lured a sizeable crowd.","e":"a sizeable crowd."}),("key","钥匙",{"s":"snagged a universal key to the rooms","e":"universal key to the rooms"}),("cookies","饼干",{"s":"two dozen chocolate chip cookies","e":"chocolate chip cookies"}),("sister","姐妹",{"s":"fending off her sister.","e":"off her sister."}),("face","脸",{"s":"drained from Felicity’s face.","e":"from Felicity’s face."})]),
]
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\nQuinlan 请评 accent 后 Allie 与 Tegan 去 inn 偷查，stool 暗格为空、两房皆空手，Ozzie 带伤说辞可疑；Allie 送 cookies 到 Legal Eagles 撞见 Rae 查账争吵，Zach 到场点名谈 Freddy，Felicity 脸色褪尽。")
(book/"ch20 chapter 19.md").write_text("\n".join(parts))
print("written",len(blocks))
