import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch23_chapter_22.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("I rushed into the Amber Lantern and saw Mrs. Grimshaw standing beneath the arch leading to the parlor,",
 "I glanced where she was pointing.",
 "Allie rush 入 Amber Lantern 见 Grimshaw 在通 parlor 的 arch 下站着，兴奋 wagging right pointer finger，left hand index finger 以 trigger 挂着 small handgun；她 scream Dead 他死了，Allie dash 过去见她 frightened out of her mind（不像 dangerous），glance 她 pointing 处。",
 "rushed into the Amber Lantern, beneath the arch leading to the parlor, wagging her right pointer finger excitedly, dangled a small handgun by its trigger, Dead, He’s dead, dashed to her, frightened out of her mind, glanced where she was pointing",
 "wagging 的摇指把发现写成兴奋的指挥，dangled by its trigger 的悬挂随即把凶器写成 Grimshaw 手指上的累赘；frightened out of her mind 的失魂词则把持枪者写成受害者而非凶手，与 Dead 的尖叫形成恐惧的回声。",
 "Grimshaw 先记为发现者兼持枪者。她的 frightened 状态，让后面的 fingerprints 争论有了善意的底色。"),
("Halfway across the room, Ozzie was lying faceup on the floor,",
 "Who would he trust to get so near?",
 "Ozzie faceup lying halfway across room 地板，胸口 bullet hole、opened eyes frozen in shock，blood splatter 不多；Allie 推 killer 近距离射击，问谁会让他如此信任地靠近（trust to get so near）。",
 "Halfway across the room, lying faceup on the floor, bullet hole in his chest, opened eyes frozen in shock, wasn’t much blood splatter, shot him at close range, trust to get so near",
 "faceup 的朝天姿势把死亡写成仰望的静止，frozen in shock 的冻结构随即把眼神写成惊恐的标本；close range 的近距词则把凶手从远射的陌生人收窄为可接近的熟人，trust 的信任词成为破案的第一把钥匙。",
 "近距离先记为熟人作案的门槛。血量少与信任近，是这具尸体留下的两条物理线索。"),
("Pippa emerged from the kitchen and screamed.",
 "Felicity choked back a sob.",
 "Pippa 从 kitchen 出来 scream，Helga 从 staircase 下来，后面出现 Xenia（silk robe、jeans peek hem）、Felicity（jogging outfit、pants tucked Ugg boots）、Dalton（smoking jacket over plaid pants 如 Tatler model）；Allie managed 说出 he was shot，Felicity choked back sob。",
 "emerged from the kitchen, screamed, descended the staircase, silk robe, jeans peeking from beneath the hem, jogging outfit, pants tucked into Ugg boots, smoking jacket over plaid pants, British magazine Tatler, He was shot, choked back a sob",
 "screamed 的尖叫把厨房的日常切断，smoking jacket 与 jogging outfit 的服装并置随即把下楼的人群写成晨间时装的分裂；choked back a sob 的压抑则把 Felicity 的悲伤写成被堵回喉咙的声音，与 Pippa 的外放形成对照。",
 "下楼人群先记服装：Xenia 的 robe、Felicity 的 jogging、Dalton 的 smoking jacket。服装是各人不在场证明的视觉标注。"),
("This was beside him.” She raised the gun.",
 "She swooned.",
 "Grimshaw 说枪在 Ozzie beside，她 raise gun 说在 Charlotte shop 见类似（friend 被 mugged 后一天、曾考虑买却没有），突然 as if awakening from bad dream realize 手中物，dropped like hot potato（幸运未 fire），说 touched it fingerprints 后 swooned。",
 "beside him, raised the gun, Charlotte, mugged, wondered if I should buy one, awakening from a bad dream, realized what she was holding, dropped it like a hot potato, didn’t fire, touched it, My fingerprints, swooned",
 "beside him 的在旁定位把枪写成尸体的陪葬品，awakening from a bad dream 的惊醒随即把举枪写成梦游的无意识；hot potato 的烫手山芋词则把凶器写成沾手即烫的赃物，fingerprints 的自白把她的触碰写成证据的污染。",
 "Grimshaw 的 fingerprints 先记为自动拾起而非作案。她 raised 再 dropped 的动作，是后面 Zach 接受她清白的 physical 证据。"),
("I heard something,” he said slowly, as if trying to rehear whatever it was,",
 "we didn’t hear a thing.”",
 "Yale slowly 说 heard something（as if trying to rehear），以为 car backfiring；Noeline draw near 问 when，Yale 望天花板 thinking 说 maybe ten minutes ago；Allie 注 ten minutes 是 very limited timeframe，Noeline 说她与 Vanna 在 office 时 didn't hear a thing。",
 "heard something, slowly, rehear, car backfiring, drew near, When was that, ceiling, thinking, ten minutes ago, very limited time frame, didn’t hear a thing",
 "rehear 的重听词把听觉写成可回放的录音，car backfiring 的误认随即把枪声写成日常噪音；ten minutes ago 的模糊时刻则把时间线写成带弹性的区间，limited time frame 的限定词把嫌疑人收窄到十分钟的走廊里。",
 "十分钟窗口先记。Yale 的 gazebo 位置与 office 的无声，划出这十分钟里 inn 内外的声场地图。"),
("I’m leaving this place,” Xenia said loudly enough for all to hear,",
 "Because a policy didn’t pay out?”",
 "Xenia loudly 说 leaving this place、tears spilling down cheeks、盼撑过 festivities 但 too much not safe；Allie 暗想 tears 真假、是否杀 Ozzie、是否 speedy getaway；Dalton slung arm around her 让 calm（必有 explanation、insurance salesman 必有 enemies 于 line of work），Allie 问 because policy didn't pay out。",
 "leaving this place, loudly enough for all to hear, tears spilling down her cheeks, make it through the festivities, too much, not safe, Were the tears real or manufactured, speedy getaway, slung an arm around her, perfectly good explanation, insurance salesman, made enemies, policy didn’t pay out",
 "loudly enough for all to hear 的刻意大声把离开写成宣告而非逃离，manufactured 的人造词随即把眼泪写成可疑的道具；slung an arm 的搂抱动作则把 Dalton 写成安抚的锚，policy didn't pay out 的理赔词把 Ozzie 的死因猜向保险纠纷。",
 "Xenia 的 loudly 离场先记为表演性的撤退。Dalton 的搂抱把她留在众人的保护圈里，也把她的 alibi 绑在他的肩上。"),
("But it’s two murders. In a week. Two.”",
 "stay is free.”",
 "Vanna 强调 two murders in a week（Two 复读两遍），Noeline 说 murder will not deter future guests as long as crimes are solved 并 regard Allie begging agree；Vanna lowered voice 说 can read a room、恐 by noon lose all guests，Noeline doggedly 说 No I won't、everyone tonight's stay is free。",
 "two murders. In a week. Two, will not deter future guests, crimes are solved, begging me to agree, can read a room, lose all of these guests by noon, doggedly, stay is free",
 "In a week. Two. 的断句重复把数字写成钉子，read a room 的察言观色随即把 Vanna 的判断写成社交雷达；doggedly 的 stubborn 词则把 Noeline 的坚持写成倔强的身体姿态，stay is free 的免费词把损失写成挽留的赌注。",
 "Noeline 的 free stay 先记为公关止损。她赌的是 solved 后的回流，Vanna 赌的是 reputation 的当下崩盘。"),
("He’s dead.” Yale motioned to the parlor.",
 "When did it happen, Allie?”",
 "Yale motioned parlor 说 he's dead he's been shot；Freddy glance 向 blanched（holy heck 真死、licked lips、don't own gun）；Yale 说 there's one on floor，Freddy 说 not mine、Felicity in tow join archway 空盯 body 问 when did it happen（Allie 答 maybe ten minutes ago、Yale thought shot/car backfiring corrected——此答在段外）。",
 "He’s dead, motioned to the parlor, He’s been shot, blanched, Holy heck, really dead, licked his lips, don’t own a gun, one on the floor, not mine, in tow, archway, blankly at the body, When did it happen",
 "motioned to the parlor 的手势把尸体从话题变成方位，blanched 的褪色随即把 Freddy 的反应写成血色被抽走的瞬间；licked his lips 的舔唇动作则把紧张写成口干的外显，in tow 的拖带词把 Felicity 写成丈夫的尾随者。",
 "Freddy 的 blanched 先记为真惊而非演技。Yale 的当场指控与 Freddy 的 gun 否认，构成下一块的湖边不在场对垒。"),
("I was walking on the trail by the lake.",
 "accept a bribe.”",
 "Freddy 说 wasn't anywhere near here、walking trail by lake，见 quirky neighbor 带 dog looks like a lamb；Noeline 接 Bedlington terrier、Mrs Doolittle 与 Doogie（very sweet、sort of dotty、good eyesight）；Freddy 说 she can corroborate seeing me；Yale 斥 Bullpucky（could have paid her），Noeline 说 above reproach、very religious、never accept a bribe。",
 "walking on the trail by the lake, quirky neighbor, dog that looks like a lamb, Bedlington terrier, Mrs. Doolittle and Doogie, very sweet, sort of dotty, good eyesight, corroborate seeing me, Bullpucky, could have paid her, above reproach, very religious, never accept a bribe",
 "trail by the lake 的湖畔路线把 Freddy 的不在场写成风景路径，quirky 与 looks like a lamb 的怪异词随即把证人写成可核查的奇人；above reproach 的无可指责词则把 Mrs Doolittle 的宗教人设写成贿赂的防火墙，Bullpucky 的粗口是 Yale 唯一的反驳工具。",
 "Freddy 的 alibi 先记：湖边散步、Doolittle 目击、宗教人不可贿。Yale 的 paid her 猜想，在宗教人设前显得单薄。"),
("Why would anyone kill Ozzie?” Felicity asked, her voice tiny and strained.",
 "The room went quiet.",
 "Felicity tiny strained 问为何杀 Ozzie，Freddy 答 wasn't a nice guy，Yale snort 说 nice Understatement of the year 并指 did this to get rid of cousin 想 uncle love only you；Freddy statement uncle Scroggie will never love anyone，Noeline cry 说 not true、he did love someone and she loved him in return，room went quiet。",
 "tiny and strained, wasn’t a nice guy, Understatement of the year, snorted, get rid of your cousin, wanted your uncle to love you and only you, will never love anyone, did love someone, she loved him in return, room went quiet",
 "tiny and strained 的细声把提问写成气若游丝，Understatement of the year 的年度低估随即把 nice 写成反讽的标本；will never love anyone 的绝望词则把 Scroggie 的情感写成荒原，Noeline 的 cry 反证把荒原里挖出一口井，quiet 的静默是全场听井的瞬间。",
 "Scroggie 的旧爱先记为 Noeline 的亲历爆料。它把 Scroggie 的 novella 执念从金钱转向情感，为后面的 letter 猜想铺线。"),
("But there could be a different explanation, one Evelyn Evers had suggested inadvertently when I’d run into her outside the café.",
 "tucked into the novella?",
 "Allie 想到另一个解释：Evelyn Evers 无意间提到 Dickens 有销毁绝大部分 correspondence 的名声，因为他担心私人信件被公众看到；他真的烧光了吗？他的情妇呢？会不会有未烧掉的一封 outstanding correspondence 藏在 novella 里面？",
 "different explanation, Evelyn Evers had suggested inadvertently, café, private missives might be viewed by the public, tucked into the novella",
 "different explanation 的别解词把思路从谋杀转向书信；private missives 的私密信件则把 Dickens 的销毁写成对公众目光的防御，tucked into 的塞入动作把 outstanding correspondence 写成 novella 里的暗格信件。",
 "Ozzie 知情遇害先记为 Noeline 的新假说。它把两桩 murder 从独立事件缝合成一条知情链，killer 的范围收窄到 inn 内住客。"),
("I propose you were speaking with a colleague or possibly a potential buyer about a letter you believed Erwin Scroggie might own.",
 "believed Dickens had burned.”",
 "Allie propose Dalton 在谈 colleague 或 potential buyer 关于 believed Scroggie might own 的 letter；她说他 learned novella insured way more than its due 时 whispered I knew it，进一步 suggest 他 believed novella held document in question（perhaps letter from Dickens to his beloved、scholars believed burned）。",
 "propose you were speaking with a colleague or possibly a potential buyer, letter you believed Erwin Scroggie might own, insured for way more than its due, whispered, believed the novella held the document in question, letter from Dickens to his beloved, scholars believed Dickens had burned",
 "potential buyer 的买家词把 letter 写成可交易的标的，way more than its due 的溢价随即把保险金额写成藏宝的信号；believed burned 的焚毁信念则把 letter 写成学界以为不存在的孤本，I knew it 的回声把 Dalton 的低语钉成知情的证据。",
 "Letter 假说先记 Allie 的完整链：buyer、保额、I knew it、焚毁的孤本。Dalton 的 Bravo 将在下一块兑现这条链的第一环。"),
("Did Ozzie Crockett figure this out?” I asked.",
 "simply wanted to see it.”",
 "Allie 问 Ozzie 是否 figured out 并 blackmailing Dalton believing 他杀 Gilbert 得 novella thereby letter；Dalton 说 No、never talked interacted ever、no reason kill、held up both hands sign innocence，说 wanted novella 与 correspondence if exists 但 wouldn't kill、as scholar simply wanted to see it。",
 "figure this out, blackmailing you, believing you killed Gilbert Quackenbush, get your hands on the novella and, thereby, the letter, never talked about it, didn’t interact. Ever, no reason to kill him, held up both hands as a sign of innocence, wanted the novella, correspondence within, wouldn’t kill for it, simply wanted to see it",
 "blackmailing 的勒索词把 Ozzie 的知情写成可变现的把柄，held up both hands 的双手投降随即把 Dalton 写成无武器的学者；simply wanted to see it 的纯粹词则把收藏欲写成观看欲，与 killer ownership 的占有形成对照。",
 "Dalton 的否认先记三层：未谈、未互动、无理由。他的 scholar 人设为 letter 的价值背书，却不为他的清白背书。"),
("Zach scrutinized the onlookers.",
 "release her from suspicion.",
 "Zach scrutinized onlookers，Allie 说's——此段在截断前）；Zach scrutinized onlookers，Xenia 说 in my room，Felicity me too husband walk，Zach 说 Miss Catt informed whereabouts 并问 Frasier，Dalton in room reading，Yale reading gazebo as well，Freddy snidely 问 did anybody see you，Yale snapped birds，Zach cautioned gentlemen，Yale 说 fiancée at work effort to release her from suspicion。",
 "scrutinized the onlookers, In my room, Reading, birds, cautioned, fiancée is at work, release her from suspicion",
 "point blank 的直射词把谋杀写成面对面的行刑，scrutinized 的审视随即把 onlookers 写成被点名的嫌疑人列表；birds 的鸟类回答则把 gazebo 的孤独写成无法作证的自然界，release her from suspicion 的释放词把 Kiki 的上班写成不在场的护身符。",
 "不在场名单先记四人：Xenia 房、Felicity 房、Dalton 房、Yale gazebo。birds 的回答暴露了这份名单的可疑——自然不会作证。"),
("Bates entered the crime scene and inspected the gun from close range.",
 "ordered me to wait up.",
 "Bates 入 crime scene close range inspect gun 说 serial number's been filed off，Zach swell waved hand without turning document everything；Allie watch Bates insert handgun paper bag preserve fingerprints 时 something niggled edges brain、think what is it 却因 Vanna emerged office ordered wait up 而不能。",
 "serial number’s been filed off, Document everything, insert the handgun into a paper bag, fingerprints would be preserved, niggled at the edges of my brain, wait up",
 "filed off 的锉掉词则把枪的身份写成被磨平的过去，niggled at edges of brain 的边缘瘙痒把 Allie 的灵光写成将醒未醒的痒，被 Vanna 的 wait up 当场挠断。",
 "Serial filed off 先记为枪的第二次匿名。它与 paper bag 的保全动作同框，Allie 脑边的痒留给下一章。"),
]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 22. Chapter 22\n\n## 本章导航\n")
out.append("- **一句话概括**：Allie 送蛋糕到 inn 撞见 Grimshaw 持凶器尖叫，Ozzie 在 parlor 被近距离射杀；Yale 的十分钟枪声窗口收窄嫌疑人，Freddy 的湖边目击 alibi 与 Yale 的指控对垒；Allie 与 Noeline 推 Ozzie 知情 Gilbert 凶手与 letter 藏 novella 的假说，Zach 赶到盘问众人并私下向 Allie 表白，枪的 serial number 被锉掉。")
out.append("- **情感弧线位置**：从发现尸体的尖叫进入十分钟窗口的紧张对垒，在 letter 假说的推理峰值后转入 Zach 表白的柔软，最后以 serial filed off 的冷硬证据收束。")
out.append("- **线索结构**：十分钟时间窗、Freddy 湖边 alibi、letter 藏 novella 假说三线交织，serial number 被锉与 Grimshaw fingerprints 成为物证的双面。")
out.append("- **人物弧线**：Grimshaw 从持枪发现者转为 fingerprints 的自白者，Freddy 从被指控者转为有目击的被辩护者，Zach 从盘问者转为表白者。")
out.append("- **叙事手法**：尸体发现的感官冲击进入时间线推理，letter 假说的层层递进完成parlor内的推理秀，私下谈话以表白与锉号双线收尾。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("wagging","摇晃",{"s":"wagging her right pointer finger excitedly.","e":"her right pointer finger excitedly."}),("dangled","悬挂",{"s":"dangled a small handgun by its trigger.","e":"a small handgun by its trigger."}),("blanched","脸色发白",{"s":"And blanched. “Holy heck.","e":"And blanched."}),("above reproach","无可指责",{"s":"Mrs. Doolittle is above reproach.","e":"above reproach."}),("beleaguered","备受困扰的",{"s":"the beleaguered woman mewled.","e":"beleaguered woman mewled."}),("point blank","近距离",{"s":"shot him point blank.","e":"him point blank."})]),
("⭐⭐ 进阶",[("swooned","晕倒",{"s":"My fingerprints …” She swooned.","e":"She swooned."}),("mewled","呜咽",{"s":"the beleaguered woman mewled.","e":"woman mewled."}),("scrutinized","仔细审视",{"s":"Zach scrutinized the onlookers.","e":"scrutinized the onlookers."}),("corroborate","证实",{"s":"she can corroborate seeing me","e":"corroborate seeing me"}),("fait accompli","既成事实",{"s":"might be a fait accompli","e":"a fait accompli"}),("niggled","隐隐作痒（脑边的）",{"s":"something niggled at the edges of my brain.","e":"niggled at the edges of my brain."})]),
("⭐ 常用",[("gun","枪",{"s":"dangled a small handgun by its trigger.","e":"small handgun by its trigger."}),("dead","死了",{"s":"He’s dead!”","e":"He’s dead!”"}),("shot","射击",{"s":"He was shot,” I managed to get out.","e":"was shot,” I managed"}),("room","房间",{"s":"In my room. Reading.”","e":"my room. Reading.”"}),("fingerprints","指纹",{"s":"My fingerprints …”","e":"My fingerprints …”"}),("love","爱",{"s":"I love you,” he said so softly","e":"love you,” he said so softly"})]),
]
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\nOzzie 在 parlor 被近距离射杀，Grimshaw 持枪留下 fingerprints；十分钟窗口与 Freddy 湖边 alibi 对垒，Allie 推 letter 藏 novella 与 Ozzie 知情遇害两条假说，Zach 盘问众人后私下表白，枪 serial 被锉。")
(book/"ch23 chapter 22.md").write_text("\n".join(parts))
print("written",len(blocks))
