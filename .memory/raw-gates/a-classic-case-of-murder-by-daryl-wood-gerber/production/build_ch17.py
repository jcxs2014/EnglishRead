import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch17_chapter_16.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("Monday morning I awoke at five-thirty and washed my face,",
 "when I was ready to say good-bye.",
 "周一清晨五点半 Allie 洗臉，clear cobwebs from brain，决定不跑步：太冷且在下雪；她喂猫、吃 oatmeal 配 brown sugar、sliced bananas 与 fortified milk，穿 leggings、sage-green sweater、boots、jacket 与 beanie，Darcy snuggled 在 cat station 里。",
 "washed my face, clear the cobwebs, not to take a run, too chilly, snow was falling, fed the cat, oatmeal, brown sugar, sliced bananas, fortified with extra protein, leggings, sage-green sweater, beanie, snuggled inside his cat station",
 "cobwebs 的蛛网比喻把晨起的混沌写成可洗掉的东西，too chilly 与 snow falling 两词随即把跑步计划否决，改成喂猫吃燕麦的家庭流程。",
 "周一的开场先定温度：冷、雪、早。后面 Candace 在户外唱歌的寒冷感，全部从这一句降温里长出来。"),
("Outside Ragamuffin, which was my last delivery—I’d made five others—",
 "though she didn’t seem fazed by the cold.",
 "在 Ragamuffin（最后一站，前面已送五家）外，Candace bundled 得像 Allie 一样在弹 keyboard 唱歌，不到八点；她 crooned Santa Baby 开头，foggy breath 从嘴里 billowed 成 pillows；看着她让 Allie teeth chatter，她却没被冻住。",
 "last delivery, five others, bundled as I was, playing a keyboard and singing, Barely eight a.m, foggy breath, billowed, teeth chatter, fazed by the cold",
 "billowed 的枕头比喻把呼吸的寒气写成可见的云团，teeth chatter 的旁观者反应随即把寒冷量化到打颤的程度，Candace 的 unfazed 成为反差点。",
 "Candace 的户外表演先记温度。她越不受冻，Allie 的 Inuit ancestors 玩笑越有出处。"),
("EVENT: SELECTIONS OF DICKENS’S WORK. WHEN: FRIDAY AT NOON. COST: FREE TO THE PUBLIC.",
 "comp tickets for it.",
 "告示写 EVENT SELECTIONS OF DICKENS'S WORK、FRIDAY AT NOON、FREE TO THE PUBLIC、BRAMBLEWOOD COMMUNITY THEATER, SOUTH MOUNTAIN ROAD；Evelyn 说原定周五夜、现 surprise 四晚、周三开始，送 Allie 与店员 comp tickets。",
 "SELECTIONS OF DICKENS’S WORK, FRIDAY AT NOON, FREE TO THE PUBLIC, surprise planned to run for four evenings, comp tickets",
 "comp tickets 的赠票把宣传写成邀请函，surprise planned 的四晚安排随即把剧院的节庆密度推高，免费入场则把门槛降到人人可进。",
 "剧院时间表先记：周三起四晚朗读。后面 Allie 是否出席、观众是否到场，都按这张表走。"),
("It was a spur-of-the-moment decision,” Evelyn added.",
 "release my hurt feelings?",
 "Evelyn 说父母下周来镇是 spur-of-the-moment 决定：他们去 Canada 看 northern lights、决定 short stopover 这里，她邀他们 stay with me；Allie 惊心：mere phone call 竟 sweep away 那么多年 ill will，forgive and forget、let bygones be bygones 是否真那么容易，自己老了能否 release hurt feelings。",
 "spur-of-the-moment decision, northern lights, short stopover here, invited them to stay with me, mere phone call, sweep away, ill will, Forgive and forget, Let bygones be bygones, release my hurt feelings",
 "spur-of-the-moment 的冲动词把父母的来访写成临时起意，sweep away 的扫帚比喻随即把多年积怨写成可扫走的灰；release my hurt feelings 的自问则把 Allie 的感慨落回自己身上。",
 "父母来访的消息是本章的家庭线炸点。Allie 的惊讶不在于他们来，而在于 Fern 居然没告诉女儿。"),
("The one by Claire Tomalin is the best.”",
 "tore apart the very fabric of his family.”",
 "Evelyn 说 Claire Tomalin 传记最佳，paraphrase 说 man 是 muddle of contradictions、depravities 与 virtues 如 art 与 life 交织，女儿说 obsessive affair tore apart family fabric。",
 "Claire Tomalin, muddle of contradictions, depravities, virtues, interwoven, obsessive, tore apart the very fabric",
 "muddle of contradictions 的箴言句把 Dickens 写成矛盾体，obsessive affair 的痴迷随即把家庭撕裂写成这段关系的代价，后面 Dickens 的私密习惯会成为盗书占有欲的注脚。",
 "Dickens 的占有欲私密史先记。后面 Xenia 对 first edition 的执着，会与这位作者的藏信癖互为注脚。"),
("“Young lady,” she said.",
 "twenty-odd years.",
 "她称 Allie young lady，自报 Imogen Grimshaw、从 Charlotte 来，说自己是 Marigold 二十多年 steady readers 之一、pity 她的遭遇，称她 great lady、brilliant mind。",
 "Young lady, steady readers, twenty-odd years",
 "steady readers 的老读者身份把她与 Marigold 的二十年情谊写成时间长度，great lady 与 brilliant mind 的悼词在身份确认后落下，反差里带着真情。",
 "Imogen 的身份先记：Charlotte 来的老读者、二十年情谊。后面她的大单与住 Amber Lantern，都从这份情谊里长出来。"),
("Nor have I, and I won’t because I’m not staying there this year.",
 "wouldn’t you agree?”",
 "Imogen 说今年不去 Biltmore Estate inn 住了，cost 已 unaffordable；她 twirl hand 做 grand parade-style gesture，说自己 rather wealthy 但这是 matter of principle、wouldn't you agree。",
 "unaffordable, grand parade-style gesture, rather wealthy, matter of principle",
 "unaffordable 的价格词被 principle 的原则词顶住，grand parade-style gesture 随即把她的阔气写成游行动作，钱不是问题、面子才是。",
 "Imogen 的原则先记：有钱但不惯着涨价。她改住 Amber Lantern 的理由在这里已说清。"),
("Murder on a Midnight Clear by Sara Rosett.",
 "Delicious. I love a tasty cozy mystery.”",
 "Imogen 报书单：Murder on a Midnight Clear by Sara Rosett、The Twelve Clues of Christmas by Rhys Bowen、The Secret Christmas Library by Jenny Colgan、Candy Cane Murder by Joanne Fluke 及同集另两篇 The Danger of Candy Canes by Laura Levine 与 Candy Canes of Christmas Past by Leslie Meier，称 delicious、爱 tasty cozy mystery。",
 "Murder on a Midnight Clear, Sara Rosett, Twelve Clues of Christmas, Rhys Bowen, Secret Christmas Library, Jenny Colgan, Candy Cane Murder, Joanne Fluke, Delicious, tasty cozy mystery",
 "rattled off titles 的连珠炮把书单写成机关枪，Delicious 的品评随即把这串书名从清单变成菜单，cozy mystery 的类别词把她的口味钉死。",
 "书单的头几本先记标题与作者。后面五十多本的完整名单在 email 里，首选会成为她入住后的第一本书。"),
("Really?” The woman’s gray eyes lit up with an eagerness I’d seen in horror movies.",
 "same fate.",
 "Imogen gray eyes lit up 以恐怖片式的 eagerness、titter nervously 并 flap hand，说 forgive me、gallows humor、terribly rude、尤其失去 Marigold 同样 fate，问谁被杀；Allie 说 Quackenbush。",
 "lit up, eagerness, horror movies, tittered nervously, flapped a hand, Gallows humor, terribly rude, same fate",
 "lit up 的眼睛把凶讯写成猎奇的兴奋，gallows humor 的自嘲随即把这份兴奋谢罪；gallows humor 的自嘲则把兴奋按住，bustling 离场把好奇心写成脚步声。",
 "Imogen 对 murder 的兴奋是全章最直白的一面。她住进 Amber Lantern 后与 Noeline 的相处，会被这份兴奋染色。"),
("Tegan peeked from the archway and beckoned me.",
 "rally.”",
 "Tegan peek from archway beckon，说没有 Grimshaw 的书、等 delivery；Allie 说她不会 care、住 inn 后满脑 preoccupied with murder；Tegan pull face 说 Mom can't stand her，解释 overbearing、多年 ran roughshod over Aunt Marigold 但 Auntie 永不说，Mom 若非 lady 早 clocked 她几回；Allie laugh 说 mother will rally，去迎 Scroggie。",
 "peeked from the archway, beckoned me, don’t have her books, waiting for a delivery, preoccupied with the murder, can’t stand her, overbearing, ran roughshod over, would never say so, clocked her, rally",
 "preoccupied with murder 的满脑子把 Grimshaw 的注意力写成被凶案占据，ran roughshod over 的马蹄比喻随即把她的压迫写成践踏；clocked her 的拳头假设则把 Noeline 的忍耐写成淑女规矩的束缚。",
 "Noeline 与 Imogen 的旧怨先记。后面 Imogen 住进 Amber Lantern，Noeline 的 rally 将是一场硬仗。"),
("Surprisingly, with the mention of Marigold, Scroggie’s demeanor softened.",
 "She must be bereft.”",
 "提 Marigold 时 Scroggie demeanor softened，称她 utter delight、knowledgeable about collectible works、可谈数小时 literature，Tegan eyes misted 说 very special、miss dearly；Scroggie 说想买 special book 给母亲作 apology，can't bear novella 展出带来 tragedy、她 must be bereft。",
 "demeanor softened, utter delight, knowledgeable about collectible works, apology, can’t bear the thought, brought such tragedy, bereft",
 "softened 的柔化动词把 Scroggie 的姿态在 Marigold 名前融化，apology 的道歉词随即把买书写成赎罪；bereft 的丧失感则把 Noeline 置于悲痛位置。",
 "Scroggie 的道歉姿态先记。他买书不是购物是赎罪，后面他讲 Dickens 时的热情也有这层愧疚垫底。"),
("Mom loaned her copy to a friend in college, but the friend never returned it.”",
 "appreciate the gesture.”",
 "Tegan 说 Noeline 没学校友借走未还的《Pickwick Papers》，Scroggie 问 dastardly、是否有现货或 first edition，Tegan 说有书但 not rare 可 hunt，Scroggie 说买现货先顶着，Tegan 笑说 it's thought that counts、Mom 会 appreciate gesture。",
 "loaned her copy, never returned it, Dastardly, first edition, hunt for one, thought that counts, appreciate the gesture",
 "never returned it 的旧账把朋友写成失信者，dastardly 的古腔随即把这笔旧账升格为道德事件；do for now 的将就购买则把礼物写成过渡品，hunt for first edition 的承诺落在后面。",
 "Pickwick Papers 的借出未还先记。它是 Noeline 书架上唯一的缺口，后面 Scroggie 的礼物会填这个缺口。"),
("He lectured, particularly about those pirating his works.",
 "piracy be hanged.”",
 "Scroggie 说 Dickens 在 American visit 花一月在 New York、lectured 尤其讲 pirating works、questioned copyright laws 引起 fuss、press uproar 甚至 hostile 说他 should be grateful for popularity、piracy be hanged。",
 "lectured, pirating his works, questioned copyright laws, fuss, uproar, hostile, grateful for his popularity, piracy be hanged",
 "pirating 与 copyright 的法律词把讲座写成维权战，piracy be hanged 的绞刑口号随即把愤怒推到极端，press 的 hostile 则把舆论的敌意写满。",
 "Dickens 的美国维权史先记。Scroggie 讲得 delight，Allie 不打断，后面他转到自己的 alibi 时，热情会突然变调。"),
("After dinner, I fell ill and went to urgent care.",
 "Don’t be such a cynic.",
 "Scroggie 说 after dinner fell ill 去 urgent care，nurses midnight 到 four a.m. pinched and poked 他，housekeeper drove 并 stayed entire time；Allie 暗想这 alibi faultless 得像 fashioned on purpose 以阻止警方问是否 hire someone 偷 novella，随即自止 cynic。",
 "fell ill, urgent care, pinched and poked, midnight until four a.m, housekeeper drove me, faultless, fashioned it on purpose, cynic",
 "faultless 的无瑕疵随即被 Allie 读成刻意设计；cynic 的自骂则把怀疑压回去，读者两边都听到了。",
 "Scroggie 的 alibi 先记时间窗：午夜到四点 urgent care。它与死亡窗口午夜到一点完全重叠，完美得可疑。"),
("I don’t trust the woman. She’s haughty.",
 "He doesn’t do his homework.”",
 "Scroggie 说不信任她、haughty，但 reputation unvarnished；问那 man Frasier first name，Allie 答 Dalton，说他 historian Dickens scholar like yourself，Scroggie groused 别信一字，说他 checked him out 后是 nobody、twerp、wannabe、reputation does not precede him、writings have no depth、doesn't do his homework；Allie 暗想他自查亦在 investigation、或许真希望 justice served。",
 "haughty, unvarnished, too eager to see the novella, historian, Dickens scholar, Don’t believe a word of it, checked him out, nobody, twerp, wannabe, reputation does not precede him, no depth, homework",
 "unvarnished 的无漆清亮把 Xenia 的名声写成素面，nobody twerp wannabe 三连贬随即把 Dalton 写成无名小辈；precede him 的先行词把名声写成走在人前面的影子，Dalton 没有影子。",
 "Scroggie 的自查结论先记：Xenia 名声干净、Dalton 一无是处。后面他向 Allie 问谁偷书杀友时，这份私查会再被引用。"),
]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 16. Chapter 16\n\n## 本章导航\n")
out.append("- **一句话概括**：Allie 周一早送货遇 Candace 户外演唱，Evelyn 揭父母下周来镇住她家与 Dickens 私密史；Imogen Grimshaw 从 Charlotte 来取五十多本 cozy 书单并住进 Amber Lantern，得知谋杀后兴奋离场；Scroggie 来店买 Pickwick Papers 向 Noeline 道歉，自陈 urgent care 的完美 alibi 并私下贬 Dalton。")
out.append("- **情感弧线位置**：从清晨送货的寒冷日常进入书店的节庆暖场，在谋杀告知与道歉买书之间收紧，最后停在 alibi 的岔路口。")
out.append("- **线索结构**：Imogen 的入住、Scroggie 的 urgent care alibi、Dalton 被贬的私查结论三条线并行，Fern 的来访与 Dickens 私史为人物线加注。")
out.append("- **人物弧线**：Fern 与 Evelyn 的和解进入倒计时，Imogen 的 overbearing 与 Noeline 的 tough stock 对撞，Scroggie 从 curt 转为 wistful 再转为私查者。")
out.append("- **叙事手法**：送货动线带出户外演唱与告示，特写书单订单，书店对话穿插旧史与 alibi 交代。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("cobwebs","蛛网（脑子混沌）",{"s":"helped clear the cobwebs from my brain.","e":"the cobwebs from my brain."}),("spur-of-the-moment","一时兴起的",{"s":"It was a spur-of-the-moment decision,” Evelyn added.","e":"decision,” Evelyn added."}),("sweep away","扫走",{"s":"a mere phone call could sweep away so many years of ill will.","e":"years of ill will."}),("dastardly","卑鄙的（古腔）",{"s":"“Dastardly. Do you have the novel on hand?”","e":"Dastardly."}),("unvarnished","不加修饰的",{"s":"her reputation as a book dealer is unvarnished.","e":"is unvarnished."}),("precede","先于，领先",{"s":"His reputation does not precede him.","e":"does not precede him."})]),
("⭐⭐ 进阶",[("parading","游行式的",{"s":"parading toward the counter. Literally parading.","e":"Literally parading."}),("gallows humor","绞刑架幽默",{"s":"Gallows humor. How terribly rude of me.","e":"How terribly rude of me."}),("roughshod","粗暴践踏的",{"s":"she ran roughshod over Aunt Marigold","e":"over Aunt Marigold"}),("softened","变温和了",{"s":"Scroggie’s demeanor softened.","e":"demeanor softened."}),("bereft","丧失的，悲痛的",{"s":"She must be bereft.”","e":"must be bereft.”"}),("wistful","惋惜的",{"s":"He sounded so wistful, the statement rang true.","e":"the statement rang true."})]),
("⭐ 常用",[("run","跑步",{"s":"I decided not to take a run.","e":"not to take a run."}),("singing","唱歌",{"s":"playing a keyboard and singing.","e":"and singing."}),("cost","费用",{"s":"The cost has become unaffordable.","e":"has become unaffordable."}),("order","订单",{"s":"Could you please fetch my order?”","e":"my order?”"}),("book","书",{"s":"I’d like to buy a special book for your mother.","e":"for your mother."}),("murder","谋杀",{"s":"A murder occurred at the inn.”","e":"murder occurred"})]),
]
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\nCandace 户外演唱与剧院告示开场，Fern 与 Evelyn 的和解倒计时；Imogen 取走巨型书单住进 Amber Lantern 得知谋杀，Scroggie 来店买 Pickwick 道歉并交代 urgent care 的完美 alibi，私下贬 Dalton 无名。")
(book/"ch17 chapter 16.md").write_text("\n".join(parts))
print("written",len(blocks))
