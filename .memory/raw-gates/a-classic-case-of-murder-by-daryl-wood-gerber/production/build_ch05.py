import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch05_chapter_4.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("“Allie, thank heavens you’re here.” Lillian was a former actress","a secret.”",
 "Lillian 是前演员，说话带 breathless 的招牌调门，向 Allie 求助：她的祖母 Magda 与她一起来，Evelyn 提供了大量 costume choices，却因主持一场保密的 final rehearsals 无法亲自协助。",
 "former actress, breathless-way-of-speaking, thank heavens, grandmother, wealth of costume choices, secret",
 "breathless 一词把 Lillian 的说话方式写成招牌，前演员的履历随即解释她的戏剧化求助；wealth 用在 costume 上，说明这批衣服不是几件散装，而是整套可供挑选的库存。",
 "服装线先交底：谁出衣、谁在忙。Evelyn 的 secret rehearsal 只露一角，读者先记住 theatre 那边还有一场没揭幕的戏。"),
("Three minutes later, Lillian and the men wheeled in the racks.","deliver them to the inn.",
 "三分钟后衣架被推进门，客人涌到 foyer 看 top hats、bonnets、velvet gowns、hand muffs、tailcoats；不到一小时想穿 costume 的客人都 fitted 好，Lillian 说服装先存她店里，周六早上再送到 inn。",
 "wheeled in, racks, flooded, top hats, velvet gowns, fitted, hold all the costumes",
 "wheeled 与 flooded 两个动词把服装入场写成小规模迁徙；fitted 的完成时态收尾快，说明这场试衣没有拖到晚饭。",
 "周六的 party 服装从这一刻起归 Lillian 管。后面谁穿哪套 Victorian 行头，都得回这间店取货。"),
("Yale and his girlfriend, Kiki, were at the head of the line,","a rare-book shop in Asheville.",
 "Yale 与女友 Kiki 在 buffet 队首，后面跟着 Dalton、Ozzie、Gilbert 和那位优雅的 southern woman；后者名叫 Xenia Blair，是 Asheville 稀有书店 Book Haven 的店主。",
 "head of the line, plate their meals, followed by, elegant, owner, rare-book shop",
 "队形像一条身份链：被请来的情侣在前，学者、保险商、古籍商与书商依次入队；owner 与 rare-book shop 两词把 Xenia 的专业分量钉在队尾。",
 "Xenia 的身份先记牢：她是专业书商。后面她对展盒安防的判断之所以有分量，全靠这个头衔。"),
("Noeline entered the room and announced","He’s so lively.”",
 "Noeline 进来让 Tegan 协助 serve wine，问谁读过《A Christmas Carol》、最喜欢哪个 ghost；Xenia 说书比任何电影都 charming、Dickens 的语言 colorful，Gilbert 说最爱 Christmas Present，因为他 lively。",
 "assist, favorite ghost, charming, colorful, lively",
 "问答像派对 icebreaker，但每个人答的都是自己的阅读偏好：Xenia 答语言，Gilbert 答活力；lively 一词把鬼写成带生命气息的存在，与恐怖的鬼魂预期相反。",
 "这一圈 ghost 闲谈别只当热闹。读者先把每个人的阅读口味记下，后面他们在 parlor 看真书时的反应，会一一对上这里的自我介绍。"),
("“Is the book my uncle brought the real deal, Quackenbush?”","before placing a value on it.”",
 "Ozzie 眼中闪着 feral zeal 问这书是不是真货，Gilbert 说 indeed，novella 是 remarkable specimen，封面与 gilt edges pristine，worth a pretty penny；Ozzie 追问 how much，Gilbert 说须与 Miss Blair confer 后才能估值，并羞怯地对 Xenia 笑。",
 "feral zeal, real deal, remarkable specimen, pristine, pretty penny, confer, placing a value",
 "feral zeal 把 Ozzie 的好奇写成饿狼眼神，与 Gilbert 的 pristine、remarkable 学者腔对冲；confer 一词则把估值从他一人手里分散给书商，专业流程盖过个人判断。",
 "估值悬而未决是刻意的：真货已确认，价格却押后。读者与 Ozzie 一样被吊着，悬念从这里开始计价。"),
("“Will you inherit them?” Kiki dished a slice of turkey","in his grave.”",
 "Kiki 问 Ozzie 是否会继承这些宝贝，只装了 turkey 与 Brussels sprouts；Ozzie 大笑说 Uncle Scroggie 会把每个 penny 带进坟墓，最后可能全换成 gold coins 围着自己下葬，Allie 听了直起鸡皮疙瘩。",
 "inherit, guffawed, go to his grave, cash it all in, gold coins, surround himself",
 "inherit 的干净问题被 Ozzie 一口推回 go to his grave 的夸张里，gold coins 的画面越具体，Allie 的 willies 越真实：她不只在听笑话，也在判断 Ozzie 为何恨叔叔还留在这里。",
 "这段先记 Ozzie 的欲望原形：他惦记的是钱与继承。后面他偷听夫妻俩借钱，就有了动机地基。"),
("Kiki regarded Freddy. “Could you win him over?”","Freddy’s face blazed red.",
 "Kiki 问 Freddy 能否赢得 Scroggie 的心，Yale 立刻 scoff 说没机会、他叔叔 loathes 他，Felicity 反驳说 Scroggie 信任并钦佩 Freddy 超出 measure；Yale 又 taunt 说听说 Scroggie 不肯借 Freddy loan、还有人听见 Freddy 叫他 skinflint，Freddy 脸涨红否认。",
 "win him over, scoff, loathes, beyond measure, taunted, front you a loan, skinflint, blazed red",
 "win over 的温和提问被 Yale 一句 loathes 掀翻，Felicity 的 beyond measure 又顶回来；taunt 与 skinflint 把私事拖到桌面，blazed red 是被公开冒犯后的身体反应。",
 "Yale 对 Freddy 的敌意到此不再是语气问题，而是公开的污名化。读者要把 loan 与 skinflint 两词记作他攻击的弹药。"),
("“Freddy and me …” He paused.","to make a buck.”",
 "Yale 停顿后说 long story short，Freddy 拿了 law school 全额奖学金；他本想当律师却 wasn’t in the stars，毕业那一刻就得找 real job 来 make a buck。",
 "full scholarship, long story short, wasn’t in the stars, graduated, real job, make a buck",
 "full scholarship 与 make a buck 一组对照：一个是被资助的求学路，一个是毕业即赚钱的现实路；wasn’t in the stars 把职业落差说成命，语气里藏着不甘。",
 "Yale 的怨气有了出处起点：奖学金。后面他再展开 nickel and dime 与申请帮助的旧账，读者都知道那源于同一道分岔。"),
("“Everyone”—Tegan rose to her feet and clinked her glass with a spoon—","along with Xenia and Kiki.",
 "PLACEHOLDER_WILL_BE_REPLACED", "x", "x", "x"),
("“I’m an independent contractor in London.","wouldn’t have missed it.",
 "Dalton 说他是伦敦的 independent contractor，还担任 British Museum 的 trustee，并因历史系列被授予 Knight Bachelor；Allie 听了只觉得 impressive，又追问他为何屈尊来 Bramblewood、是否纯为 Scroggie 的 novella 揭幕，他说 absolutely、绝不会错过。",
 "independent contractor, trustee, British Museum, appointed, Knight Bachelor, impressive, absolutely",
 "头衔像递名片一样连排：contractor、trustee、Knight Bachelor 三层叠满；impressive 是 Allie 的礼貌接话，absolutely 的斩钉截铁却把动机说得太满，反而引出下一秒的怀疑。",
 "Dalton 的头衔在这一章里越堆越高，叙述者却随即注意到他眼神 clouded、怀疑他在 lie about his purpose。头衔越满，读者越要盯住他刚才欲言又止的那一下。"),
("“Is the box locked?” Xenia crowded in with us","square top.”",
 "Xenia 挤进来以 rare-book dealer 的眼光 bend 下研究展盒，Allie 说没锁；Xenia 说锁了也没用，小偷会整盒偷走，specialty books 有需求，盒子没 weld 在 pedestal 上，边也与 pedestal 的 square top 不齐。",
 "locked, study the display case, entire box, steal it, in demand, welded, square top",
 "locked 的问题被一句 wouldn’t matter 拆掉，整个安防逻辑在她口中翻面：锁盒防的是手，防不了搬家；welded 与 square top 的细节把漏洞说得可测量，像验房一样冷静。",
 "这是全章最该圈出的安防判断。展盒既未锁又未固定，guard 再尽责也挡不住整盒搬走，危险从这里具象化。"),
("Exhausted after putting in a full day and then some,","We need to find a lender.”",
 "Allie 全天忙到筋疲力尽，绕到 Freddy 与 Felicity 坐处后方想去取 overnight case 时，听见 Felicity 低声说 uncle will not bail us out、we need to find a lender。",
 "exhausted, sidled behind, intent on exiting, sotto voce, bail us out, lender",
 "bail out 与 lender 两词把夫妻的困境从感情话转成债务话；sotto voce 的低声让这句话只该在两人之间，却被路过的 Allie 听见，秘密的泄露点被标出。",
 "夫妻的钱荒从这一刻起被建立。后面谁成为 lender、叔叔为何不肯 bail out，都会回到这一句低语。"),
("I wasn’t the only person picking up on their conversation.","the anxious couple.",
 "Allie 不是唯一听见这段对话的人；Ozzie 靠在 paneled wall 边 positioning 自己，craning an ear 偷听，假装在 studying cell phone，malicious gaze 却 clearly fixed 在这对 anxious couple 身上。",
 "picking up on, positioned himself, craning an ear, pretended, studying, malicious gaze, fixed on",
 "假装看手机而 gaze fixed 的反差，把 Ozzie 的偷听写成定格画面；pretended 与 malicious 一组，把他的伪装与恶意同时钉住。",
 "章末 Ozzie 的恶意偷听被坐实。后面他如何利用这段债务秘密搅局，读者已经有了第一手目击。"),
]
# replace placeholder block 9 with unveiling segment
blocks[8]=("“Everyone”—Tegan rose to her feet and clinked her glass with a spoon—","special leather-bound copy of A Christmas Carol for each of you, complete with gorgeous graphics by John A. Rice.”",
 "Tegan 起身用 spoon 碰杯，宣布饭后去 parlor，Allie 会揭开 drape 让大家 peek novella，并赠每人一册 special leather-bound 的《A Christmas Carol》，图由 John A. Rice 绘制。",
 "rose to her feet, clinked, convene, remove the drape, peek, leather-bound copy, gorgeous graphics",
 "clinked 的清脆声把晚餐的闲谈切成仪式时间；remove the drape 与 peek 两个词把揭幕写得既隆重又轻快，赠书则把每位客人都绑进这场文学派对。",
 "揭幕从这里排进日程。后面 parlor 里的人流与目光都围着这块 drape 转，先记住它盖住的是什么。")
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 04. Chapter 4\n\n## 本章导航\n")
out.append("- **一句话概括**：Lillian 送来服装架，客人们定下周六行头并吃晚餐；席间 Ozzie 追问估值、Yale 当众奚落 Freddy 的奖学金与借款旧事，晚饭后初版揭幕，Xenia 点破展盒未锁未固定的漏洞，Ozzie 偷听 Freddy 夫妻的债务窘境。")
out.append("- **情感弧线位置**：从试衣晚餐的节庆热闹，滑向席间公开的敌意与结尾的偷听，甜场里裂出三道缝。")
out.append("- **线索结构**：估值悬置、展盒安防漏洞、夫妻债务三条线并行推进，人物线里 Yale 的嫉妒与 Ozzie 的贪欲各有出处。")
out.append("- **人物弧线**：Yale 的怨气从奖学金追溯到 process server 的现状，Ozzie 从追问价格走到靠墙偷听，Dalton 的头衔在可疑中堆高。")
out.append("- **叙事手法**：晚餐座次即人物排位，闲谈、奚落与揭幕交错，结尾以偷听定格收束全章。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("sashayed","摇曳着走进来","At six p.m. on the dot, while I was chatting in the parlor with Freddy and Felicity—they were over the moon with their accommodations—Lillian Bellingham sashayed into the inn."),("feral","野兽般的","“Is the book my uncle brought the real deal, Quackenbush?” Ozzie asked with a feral zeal in his eyes."),("pristine","完好无损的","Indeed. The novella is a remarkable specimen. The cover and the pages’ gilt edges are pristine."),("specimen","样本，珍品","Indeed. The novella is a remarkable specimen."),("skinflint","守财奴，吝啬鬼","“I heard he wouldn’t front you a loan, Freddy,” Yale taunted. “And someone heard you call him a skinflint.”"),("welded","焊住的","It’s not welded to the pedestal from what I can see."),("malicious","恶意的","He pretended to be studying his cell phone, but his malicious gaze was clearly fixed on the anxious couple."),("craning","伸长脖子去听/看","Ozzie, who had positioned himself near the paneled wall, was craning an ear.")]),
("⭐⭐ 进阶",[("fitted","试穿合身，配好衣服","In less than an hour, the guests who had elected to wear costumes to Saturday’s party were fitted."),("taunted","嘲弄，奚落","“I heard he wouldn’t front you a loan, Freddy,” Yale taunted."),("loathes","厌恶","“Freddy? Get real,” Yale scoffed. “Not a flipping chance. His uncle loathes him.”"),("inherit","继承","“Will you inherit them?” Kiki dished a slice of turkey and a few Brussels sprouts onto her plate."),("jealous","嫉妒的","I’m jealous for sure and a bit ticked off."),("confer","商量","Well, Miss Blair and I must confer before placing a value on it.”"),("peek","偷看，瞥一眼","Allie will remove the drape hiding the novella so you can take a peek."),("lender","放贷者，出借方","Your uncle will not bail us out. We need to find a lender.”")]),
("⭐ 常用",[("amazing","极好的","She looked amazing in a green velvet jumper cinched at the waist, and I made a note to find one for myself."),("delicious","美味的","I caught a snippet of a conversation between Xenia and Kiki."),("empty","空的","placeholder"),("plate","盘子","Kiki dished a slice of turkey and a few Brussels sprouts onto her plate."),("swore","发誓说","Kiki swore her hair color was natural."),("glorious","辉煌的","placeholder2"),("join","加入","Freddy arrived ahead of me."),("safe","安全的","Everyone, relax. The guard will make sure it remains safe.”")]),
]
vocab[2][1][2]=("snippet","片段，闲谈的一截","I caught a snippet of a conversation between Xenia and Kiki.")
vocab[2][1][5]=("glorious","辉煌的","Isn’t it glorious?”")
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        assert e in flat, (w,e)
        parts.append(f"| {w} | {d} | {e} |")
parts.append("\n## 一句话总结\n服装架进门、晚餐开席，Ozzie 追问估值、Yale 借奖学金与借款旧事当众奚落 Freddy；初版揭幕时 Xenia 点破展盒未锁未固定的漏洞，章末 Ozzie 靠墙偷听夫妻俩的债务低语。")
(book/"ch05 chapter 4.md").write_text("\n".join(parts))
print("written")
