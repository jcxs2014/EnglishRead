import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch10_chapter_9.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("Felicity rushed into the office, chest heaving,","Sit.”",
 "Felicity chest heaving、伤臂压在 torso 上冲进办公室说 Save me、I won’t do it；Allie 追问 wouldn't do what、admit guilt 还是 implicate husband，把她拉进房关门让她 sit，她不坐，只 glance closed door，拒绝 water 后 curled into herself。",
 "rushed into the office, chest heaving, pressed against her torso, Save me, won’t do it, drew her into the room, closed the door",
 "heaving 与 pressed 把恐惧写成身体姿势，won’t do it 的拒绝对 Allie 的追问始终留白：她到底不肯做什么，读者与 narrator 一样被吊在门边。",
 "求救的姿态先钉住。Felicity 的第一句拒绝比后面的姐妹争吵更重要，她怕的不是谋杀本身，而是要她开口的那件事。"),
("She curled into herself. “Allie, it’s horrible.","demanded I move in with her.”",
 "PLACEHOLDER", "x", "x", "x"),
("Rae, I presumed—her heart-shaped face","smacking her sister’s knuckles to drive home a point.",
 "PLACEHOLDER2", "x", "x", "x"),
("“Like who?” I asked.","definitely the enemy.",
 "Allie 问 like who，Felicity 说 Bryan、Freddy 的 brother，Rae and Bryan——被 Rae hush 制止，说 it's not your story to tell；Rae stewing shifting feet、gaze swept 过 Allie 与 Tegan，认定她们是 enemy。",
 "Like who, Freddy’s brother, hush, story to tell, stewing, shifting feet, swept over, enemy",
 "hush 的命令把 Bryan 的故事按住，stewing 与 shifting feet 的身体语言却把 Rae 的怒气泄出来；enemy 一词把旁观者直接划进对立面，为赶人做铺垫。",
 "Bryan 只露名字不露事迹。Rae 的回避说明这段旧事是她的禁区，后面她再提 Bobb 家时要回看这一按。"),
("“I’ll join you for dinner, but I won’t sleep there.”","craving normalcy.”",
 "Allie 说会来 dinner 但不睡 inn：她离开时已把 bag 放 van 里，Darcy 需要回家，poor guy 被异常活动 strung out、eyes half-mast、tail barely flicking、craving normalcy，她也如此。",
 "join you for dinner, won’t sleep there, packed my bag, stowed it in my van, needs to go home, strung out, half-mast, barely flicking, craving normalcy",
 "half-mast 与 barely flicking 把猫的疲惫写成降半旗与尾巴无力，normalcy 一词在人猫之间对称：一个要回家，一个要日常，后面的晚餐正常化正由此驱动。",
 "Darcy 的状态是全章的情绪温度计。他越蔫，inn 的异常越重；Allie 带他回家也是把自己从现场抽离的理由。"),
("“Inspired by Dickens of course.","froze the batch.",
 "Allie 说 goose appetizers 受 Dickens 启发：goose breasts 涂 special dry rub、再用 white wine sauté；她前几天试做过 taste test 后把那批 froze 起来，这次正好带来。",
 "Inspired by Dickens, coat goose breasts, special dry rub, sauté them in white wine, taste test, froze the batch",
 "Inspired by Dickens 把一道开胃菜的出处说成文学授意，dry rub 与 sauté 的烹饪动词随即落地，冷冻批次则解释了她为何能临时带来现成菜。",
 "鹅胸菜是 Allie 的正常化招牌。她用做菜对抗谋杀的余震，后面晚餐的 seating 与谈话都围着这道菜的到来转。"),
("Something about the book vexed me until I realized Smith had dog-eared a page.","It was sacrilege.",
 "Allie 盯着 guard 读过的 Great Expectations，发现 Smith dog-eared a page；他曾自称 bibliophile，book lovers 绝不会以这种方式 mar a book，那在她看来是 sacrilege。",
 "vexed me, dog-eared a page, bibliophile, mar a book, sacrilege",
 "vexed 的困惑被 dog-eared 的具体动作解开，sacrilege 一词把折页从小动作升级为对书的亵渎，guard 的爱书人设当场出现裂缝。",
 "折页是全章最细的物证。它太小了，小到只有爱书的人才会注意到，也正因如此难以伪造解释。"),
("What if the thief, who’d laced the guard’s tea earlier in the evening,","rested it on the table?",
 "Allie 推测另一可能：thief 傍晚给 guard 的 tea laced 了药，tiptoe 到他身边确认睡着，发现 Great Expectations teetering 在他 lap 上，为确保 absconding with novella 时它不掉地发声，把书从 precarious spot 拿下、dog-ear 页面、rested 在 table 上。",
 "laced the guard’s tea, tiptoed to him, confirm he was asleep, teetering, precarious spot, dog-eared the page, rested it on the table",
 "laced 与 tiptoed 把下药与靠近写成同一潜行链，precarious spot 与 rested 的轻放动作解释了折页的来源：不是 guard 的粗鲁，是 thief 的整理。",
 "这条推论把折页从破绽变成痕迹。读者要记住：书的移动发生在 guard 睡着之后，时间窗因此又收窄一格。"),
("“But I thought better of it.","commit the crime.”",
 "Allie 说她本想 text Zach 又 thought better of it：这是 guess、theory，Zach 不喜欢她 speculate，且不会提供 thief identity 的 clue；Tegan 说除非书封上有 fingerprints，Allie 说她已对 Zach 讲过，imagine thief wore gloves to commit the crime。",
 "guess, theory, speculate, clue, identity, fingerprints on the book cover, wore gloves, commit the crime",
 "guess 与 theory 两词把 Allie 的推论自我降格，speculate 则点出 Zach 的忌讳；fingerprints 的期待与 gloves 的预判在同一对话里对冲，物证的希望被理性压住。",
 "Allie 把线索吞回去没有上报。读者先记住这条被压住的推论，它会在后面以更硬的物证形态重新出现。"),
("Ozzie emerged from the car looking disheveled","Guests eat.",
 "Ozzie 从电梯出来 appearance disheveled、hair tousled、shirt rumpled；Allie 察觉他清晨没用电梯、走楼梯像 everyone else，这是否 significant：他是否 followed the herd 以确认每个人位置，好回报楼上 plant drugs 在 Freddy 房？他对 Freddy 说 show your face 有 nerve、做 shame 事没有，Freddy hiss 说 can it、自己是 guest、guests eat。",
 "disheveled, tousled, rumpled, dawned on me, taken the stairs, followed the herd, plant the drugs, show your face, can it",
 "disheveled、tousled、rumpled 三个词把 Ozzie 的出场写成狼狈的闯入，followed the herd 的推测随即把狼狈转成策略：跟众人走是为了摸清位置；can it 的顶撞则把指控弹回去。",
 "电梯与楼梯的选择成为行为线索。谁用哪条路，谁就离 Freddy 的房间或远或近。"),
("I reviewed what I knew about Erwin Scroggie.","That’s a stretch, Allie. Give it a rest.",
 "Allie 复盘 Scroggie：businessman、lender、crafty；Freddy 声称叔叔保了 half a million，others 以为 value 不到 twenty thousand，为何差这么多？为 bilk insurance company？他是否雇 guard 偷 novella 藏起来再命 guard dose himself？随即自嘲 that's a stretch、give it a rest。",
 "Businessman, Lender, Crafty, half a million, less than twenty thousand, bilk the insurance company, hired the guard, dose himself, stretch",
 "half a million 与 less than twenty thousand 的数字落差把骗保念头推上台面，bilk 一词的贪婪色彩随即被 stretch 的自嘲收回，推论在成形瞬间被自己否决。",
 "骗保推论在这里只露头就被压下。读者记住数字落差这个疑点，它的去向要等 Scroggie 本人逐项回答。"),
("“I’m here.” Vanna sailed into the room and came to a full stop.",
 "Her cheeks reddened.",
 "Vanna sail 进 dining room 后 full stop，道歉迟到、说已尽力准时，但 Parker 因 banquet 的 special requests 拖住她；Allie 心想 Parker 是 Councilman Stevenson 吗、是否 new boyfriend，用 ESP 式 questioning look 追问时她 cheeks reddened。",
 "sailed into the room, apologize for my tardiness, delayed me, special requests, banquet, questioning look, cheeks reddened",
 "sailed 的优雅进场与 tardiness 的迟到形成反差，delayed 与 special requests 把 Parker 写成拖住她的具体理由；reddened 的脸红替她回答了没有说出口的问题。",
 "Parker 的身份只留一个姓氏与脸红。后面 Vanna 的 boy/man 之谜，会从这个 councilman 的名字继续长。"),
]
blocks[1]=("“No. I …” She curled into herself. “Allie, it’s horrible.",
 "I ran.”",
 "Allie 问要不要 water，Felicity 说 no 后 curled into herself，说 horrible、Freddy 与她回了工作、 like Allie 一样，一小时后姐姐 Rae 出现、听说了 murder；word 在 Bramblewood 传得飞快；Rae demanded 她 move in with her，Felicity 不知所措只好跑了。",
 "curled into herself, horrible, went back to work, an hour later, sister, showed up, word traveled fast, demanded I move in with her, ran",
 "curled into herself 的姿势把求救写成自我蜷缩，demanded 的强势动词随即解释了她的逃跑：不是不回家，是被姐姐的命令逼出门。",
 "Felicity 的逃跑路线先记清：工作室到办公室。Rae 的追到办公室，说明这场姐妹拉锯已经从家里升级到公共场合。")
blocks[2]=("Rae, I presumed—her heart-shaped face","drive home a point.",
 "PLACEHOLDER_RAE", "x", "x", "x")
blocks[2]=("Rae, I presumed—her heart-shaped face and shoulder-length hair were similar to Felicity’s—","dead to rights.",
 "Allie 猜来人是 Rae：heart-shaped face 与 shoulder-length hair 与 Felicity 相似，她大五岁不是 twin，但 stern expression 配 white-collared black dress 像 angry nun，拿 ruler 就会 smacking sister 的 knuckles 以 drive home a point；她 strident 地质问 Felicity 以为能躲吗。",
 "heart-shaped face, shoulder-length hair, five years older, twin, stern expression, angry nun, ruler, smacking her sister’s knuckles, strident",
 "angry nun 与 ruler 的比喻把 Rae 的威压写成修女惩戒的画面，twin 的否定随即把相似与年龄差分开，姐妹关系的权力结构在一句比喻里立住。",
 "Rae 的出场自带压迫感。她越像掌戒的修女，Felicity 的 meek 越显得是长期训练的结果。")
blocks=[b for b in blocks if b[2]!="x"]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 09. Chapter 9\n\n## 本章导航\n")
out.append("- **一句话概括**：Felicity 逃进办公室求救，姐姐 Rae 追来逼她搬家离婚并揭出 Bryan 旧事；Allie 带 Darcy 拒绝留宿、带来鹅胸开胃菜，晚餐前她从 Great Expectations 的折页推出 guard 被下药后 thief 动过书的猜想，Ozzie 的电梯出场与 Scroggie 保额落差各留疑点。")
out.append("- **情感弧线位置**：从姐妹拉锯的窒息感转入晚餐的正常化努力，推论在闲谈与紧张之间交替浮现。")
out.append("- **线索结构**：折页痕迹、电梯与楼梯的选择、保额与市价的落差三条疑点并行，姐妹线里 Bryan 旧事另置一旁。")
out.append("- **人物弧线**：Felicity 从求救到顶撞姐姐，Rae 的掌控欲与 Felicity 的 spunk 首次正面相撞，Allie 的推论在自嘲中收住。")
out.append("- **叙事手法**：办公室对峙开场，晚餐正常化铺陈，折页观察切入推理，最后以众人入座与新疑点收束。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("sacrilege","亵渎，暴殄天物",{"s":"It was sacrilege.","e":"It was sacrilege."}),("bibliophile","爱书者",{"s":"He’d said he was a bibliophile.","e":"He’d said he was a bibliophile."}),("absconding","潜逃，携款逃走",{"s":"while he … or she … was absconding with the novella","e":"was absconding with the novella"}),("precarious","不稳的，危险的",{"s":"from its precarious spot","e":"from its precarious spot"}),("bilk","诈骗，骗取",{"s":"To bilk the insurance company?","e":"To bilk the insurance company?"}),("disheveled","蓬乱的",{"s":"looking disheveled at best—his hair tousled, his shirt rumpled","e":"his shirt rumpled"})]),
("⭐⭐ 进阶",[("heaving","起伏，喘息",{"s":"chest heaving, injured arm pressed against her torso","e":"against her torso"}),("strident","刺耳的，强势的",{"s":"Rae’s voice was strident.","e":"Rae’s voice was strident."}),("stewing","闷着气，焦虑地","PLACEHOLDER_V"),("dog-eared","折角的",{"s":"Smith had dog-eared a page","e":"Smith had dog-eared a page"}),("vexed","困扰的",{"s":"Something about the book vexed me","e":"book vexed me"}),("speculate","推测",{"s":"he doesn’t like when I speculate","e":"when I speculate"})]),
("⭐ 常用",[("curled","蜷缩","She curled into herself."),("demanded","要求，命令","demanded I move in with her.”"),("hush","嘘，制止声","Hush,” Rae ordered."),("normalcy","常态，正常生活","He’s craving normalcy.”"),("frozen","冷冻的","froze the batch."),("gloves","手套","the thief wore gloves to commit the crime.”")]),
]
vocab[1][1][2]=("stewing","闷着气，焦虑地",{"s":"She paused, stewing, shifting feet.","e":"stewing, shifting feet."})
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\nFelicity 在办公室向姐姐 Rae 的逼离反抗，Allie 以鹅胸菜与回家过夜把晚餐拉回正常；她从 guard 读物的折页推出 thief 在其睡后动过书，Ozzie 的电梯出场与 Scroggie 的保额落差留下新疑点。")
(book/"ch10 chapter 9.md").write_text("\n".join(parts))
print("written",len(blocks))
