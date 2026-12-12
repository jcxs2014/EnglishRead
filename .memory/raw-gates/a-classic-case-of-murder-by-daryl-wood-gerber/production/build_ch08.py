import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch08_chapter_7.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("Scroggie couldn’t have sounded louder if he’d used a bullhorn.","weekly poker game.",
 "Scroggie 大声质问 Armstrong 是否属实，Zach 以 casual 的 last-name basis 回答说是、恐怕如此；Allie 暗想连 Mister、Detective 都没有，Scroggie 在镇上生意多、警方保持 open communications 有其利益，甚至可能参加 weekly poker game。",
 "bullhorn, casual, last-name basis, open communications, weekly poker game",
 "bullhorn 一词把 Scroggie 的嗓门写成扩音器，last-name basis 的称呼反差随即被 narrator 解读成权力关系：老板与警方的熟稔藏在省去头衔里。",
 "称呼就是权力图。Scroggie 与 Zach 平起平坐的语气，预示他闯入盘问时不会被当普通家属对待。"),
("“It’s been stolen,” Zach continued,","Good heavens.”",
 "Zach 说已被盗、有人被谋杀，Scroggie eyebrows 抬起问谁 blazes 干的，Freddy 结巴说 Gilbert Quackenbush，他叔叔，在 parlor；Ozzie snarkily 说 with the candlestick 像在玩 Clue，Kiki trembling 纠正说死者是被 Dickens bust struck 在 head 上，Scroggie 问是否 bludgeoned。",
 "stolen, murdered, sputtered, snarkily, candlestick, struck in the head, bludgeoned",
 "snarkily 的 Clue 玩笑在凶案现场显得轻浮，与 Kiki 的 trembling 纠正形成语气落差；bludgeoned 一词把玩笑瞬间拉回命案的重量，死因在对话里被第一次点名。",
 "Ozzie 的玩笑在这里第一次显形：他用游戏腔处理命案。后面他每次煽动指控，都要回看这份轻浮的起点。"),
("“Is this true, Freddy? You’re in debt?",
 "pressed his lips together.",
 "Scroggie 追问 Freddy 是否真在债务中、从何而来，是否像父亲一样 spendthrift；Freddy 脸颊 flamed red，说自己与父亲完全不同，父亲他…… 他 pressed lips together，像怕说出 something horrible。",
 "in debt, spendthrift, flamed red, nothing like my father, pressed his lips together",
 "flamed red 的身体反应先于语言，pressed lips 的停顿则把未说出口的评价悬在半空；spendthrift 一词被长辈用在晚辈头上，家族羞耻在盘问里当场复活。",
 "Freddy 对父亲的沉默比辩解更有信息量。他怕说出的那句难听话，后面由家族史补全。"),
("For the very first concern, a vegan hot dog stand,","in contempt.",
 "家族史补全：父亲 Robby Bobb 爱读书、爱创业，第一个 vegan hot dog stand 靠 Scroggie 借款，几月就 belly up；第二个 left-handed tool store 因自己是左撇子觉得 ingenious，却市场太小 flop，两笔贷款从未还，Scroggie 以 high premium 放款给 risk investors，对他 contempt。",
 "vegan hot dog stand, advanced him the money, belly up, left-handed tool store, ingenious, flopped, repay, contempt",
 "belly up 与 flopped 两个口语动词把两次创业写成连续的倒闭笑话，high premium 与 contempt 则把笑话转成长期羞辱；家族失败的形状在此被完整摆出。",
 "Freddy 的债务不是孤立数字，是家族失败史的延续。Scroggie 对他的怀疑，也带着对父亲那一代的旧账。"),
("“The scholarship covered tuition. Nothing more.",
 "I can’t believe I’m related to you wastrels.”",
 "PLACEHOLDER", "x", "x", "x"),
("“Enough,” Scroggie growled.","steady support.",
 "PLACEHOLDER2", "x", "x", "x"),
("“First on the scene was Helga.","That’s where the clues lie.",
 "Allie 复述到场顺序：Helga 第一、她第二、Noeline 与 Pippa 随后、Tegan、Xenia、Dalton、Felicity、Freddy、Kiki、Ozzie 与 Yale；Kiki 纠正说先 Yale 后 Ozzie，Ozzie snap 说自己先下楼；Felicity 问顺序有什么关系，Allie 们聚焦 crime scene。",
 "first on the scene, arrived next, followed them, down before him, focus, crime scene",
 "同一条楼梯在两位当事人口中给出两种顺序，snap 的语气暴露这不是记忆小事而是 alibi 争夺；focus 一词把争执拉回现场，顺序之争被暂时搁置。",
 "到场顺序是本章最有争议的一张表。每个人坚持自己先下楼，说明顺序本身就是证据，后面单独盘问会再核。"),
("Gilbert was exiting the parlor when he was struck.”","smashed in.”",
 "Xenia 推断 Gilbert 是 exiting parlor 时被击中，Felicity 追问如何知道，Xenia 指着后脑说 wound 在这里，若 thief 在他 entering 时攻击，face 会被 smashed in。",
 "exiting the parlor, struck, wound, back of his skull, entering, smashed in",
 "exiting 与 entering 的方位对撞把死亡姿势变成可推演的几何；smashed in 的结果句反推攻击方向，后脑的伤口方向因此成为重建的起点。",
 "这是客人版的现场重建。它的结论若被警方采纳，Gilbert 的死因方向与凶器的位置都会被钉死。"),
("“I heard someone tiptoeing downstairs right after I drifted off, I think,” Kiki said.","enough to cover tracks.”",
 "PLACEHOLDER3", "x", "x", "x"),
("“My partner and I would like to interview you individually in the living room.","return to your rooms and your daily routines",
 "PLACEHOLDER4", "x", "x", "x"),
]
blocks[4]=("“Uncle,” Freddy said, “yes, I have debts because of college loans.”","rotters", "PLACEHOLDER")
# fix block5 properly below by index assignment with full tuple
blocks[4]=("“Uncle,” Freddy said, “yes, I have debts because of college loans.”",
 "I’ll find out what happened to the novella. Count on it.”",
 "Freddy 承认 debts 来自 college loans，Scroggie 说以为他拿了 full scholarship；Freddy 解释 scholarship 只覆盖 tuition、nothing more，再加 Tinsley 的病；Ozzie 插话说 ha、承认吧你是个 rotter，叔叔我站在你这边、会查清 novella 的事。",
 "college loans, full scholarship, covered tuition, nothing more, illness, rotter, has your back",
 "covered tuition 与 nothing more 的对照把奖学金的边界划清，债务的来源从挥霍被改写成学费与医疗；has your back 的站队语被 Ozzie 抢在 Freddy 前说出，忠诚表态本身成了争夺。",
 "Freddy 的债务性质在此被重新定义：不是 spendthrift，是tuition 与医疗。此前父亲的旧账与他本人的账目，第一次被分开。")
blocks[5]=("“Enough,” Scroggie growled.",
 "steady support.",
 "Scroggie growl 让两人 silence，说 can't believe 与你们 wastrels 有关，起身要 Armstrong 带他看 crime scene；Zach 说已 cordoned off、只能在 foyer 观察，Scroggie 说 very well，请 Noeline accompany 他，她 bent arm 做 steady support。",
 "growled, silence, wastrels, crime scene, cordoned off, observe, accompany me, steady support",
 "growled 与 wastrels 把长辈的怒气推到顶点，cordoned off 的程序词随即把他挡在现场外；bent arm 的搀扶动作让权威与衰老在同一画面里并存。",
 "Scroggie 被挡在 foyer 外。他看现场的权力第一次被警方程序截断，后面他再闯入都会撞上这条线。")
blocks[8]=("“That could’ve been me climbing up to the second floor,” Freddy offered,",
 "tiptoed downstairs and abetted our uncle.”",
 "PLACEHOLDER", "x", "x", "x")
blocks[8]=("“That could’ve been me climbing up to the second floor,” Freddy offered, stressing the word up.",
 "location online,” Ozzie said.",
 "Freddy 说那可能是自己 climbing up 到二楼、刚从外面 fresh air 回来，Ozzie 说听着 lame；Freddy shriek 说 moon 是 full 的、就藏在大树后，Ozzie 说位置可 online 查到。",
 "climbing up, stressing the word up, fresh air, lame, moon was full, large tree, online",
 "climbing up 与 tiptoeing downstairs 方向相反，stressing 的强调把方向之争点破；full moon 的细节试图用天象坐实散步，online 的反驳则把目击变成可查的常识。",
 "Freddy 的户外行踪有天象却无脚印。雪在这里既是掩盖物也是提醒，两种可能同时成立。")
blocks[9]=("“My partner and I would like to interview you individually in the living room.",
 "start with you.”",
 "Zach 说要与 partner 在 living room individually interview 每人，结束可回房恢复 daily routines，但 do not leave town；Ozzie 问 Freddy 是否有罪，Zach 直视他说 let's start with you。",
 "interview you individually, concluded, return to your rooms, daily routines, do not leave town, start with you",
 "individually 与 do not leave town 两词把群体盘问切成单人程序，Zach 点名 Ozzie 先问则是用顺序回应他的挑衅，程序本身成为压制。",
 "单独盘问从这句开始。前面群体复盘的版本会被逐人核对，任何不一致都会浮出水面。")
blocks=[b for b in blocks if b[2]!="x"]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 07. Chapter 7\n\n## 本章导航\n")
out.append("- **一句话概括**：Scroggie 闯入听到 Gilbert 死讯，Ozzie 当众指控 Freddy 为脱债盗书，家族失败史被揭开；客人自发复盘到场顺序与后脑伤口，Zach 宣布逐个单独盘问，归还房钥匙且未带走 Freddy。")
out.append("- **情感弧线位置**：从闯入的震惊滑向家族羞耻的公开审判，再转入客人自发的冷静复盘，情绪在程序启动时收束。")
out.append("- **线索结构**：债务性质、到场顺序、后脑方位三条线并行，单独盘问成为下一阶段的核对工具。")
out.append("- **人物弧线**：Freddy 的债务从挥霍坐实被改写为学费与医疗，Scroggie 看现场的权力被 cordoned off 截断。")
out.append("- **叙事手法**：闯入对峙开场，家族史插叙补全动机，客人复盘接棒推理，最后以程序命令收束。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("bullhorn","扩音器","Scroggie couldn’t have sounded louder if he’d used a bullhorn."),("bludgeoned","用钝器重击","He was bludgeoned? Good heavens.”"),("spendthrift","挥霍无度的人","Are you a spendthrift like your father?”"),("contempt","轻蔑","had held his brother-in-law in contempt."),("cordoned off","封锁隔离的","It’s cordoned off,” Zach said."),("abetted","协助，教唆","PLACEHOLDER_V")]),
("⭐⭐ 进阶",[("sputtered","结结巴巴地说","G-gilbert Quackenbush, Uncle,” Freddy sputtered."),("snarkily","刻薄地","With the candlestick,” Ozzie said snarkily, as if uttering an accusation in the board game Clue."),("staggered","踉跄","Scroggie staggered toward a table and sagged into a chair."),("sagged","塌坐下去","Scroggie staggered toward a table and sagged into a chair."),("flamed","涨红","Freddy’s cheeks flamed red."),("tiptoeing","踮着脚尖走","I heard someone tiptoeing downstairs right after I drifted off, I think,” Kiki said.")]),
("⭐ 常用",[("stolen","被盗的","It’s been stolen,” Zach continued, “and a man was murdered.”"),("saint","圣人","The man was a saint. A brilliant antiquarian. A confidant."),("antiquarian","古籍商","The man was a saint. A brilliant antiquarian. A confidant."),("debts","债务","yes, I have debts because of college loans.”"),("scholarship","奖学金","I thought you secured a full scholarship.”"),("individually","逐个地","My partner and I would like to interview you individually in the living room.")]),
]
vocab[0][1][5]=("sycophant","谄媚者","Well, you’re a sycophant,” Freddy hissed. “A toady. A groveler.”")
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        assert e in flat, (w,e)
        parts.append(f"| {w} | {d} | {e} |")
parts.append("\n## 一句话总结\nScroggie 闯入后众人当众审判 Freddy 的债务与父亲的失败史，客人复盘到场顺序与后脑伤口；Zach 改为逐个单独盘问并归还房钥匙，没有当场带走 Freddy。")
(book/"ch08 chapter 7.md").write_text("\n".join(parts))
print("written",len(blocks))
