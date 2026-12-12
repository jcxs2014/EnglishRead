import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch13_chapter_12.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("Jukebox Joint, known familiarly to locals as the Joint,","annual cookie-decorating party.",
 "Jukebox Joint 本地人亲昵称 Joint，turquoise booths、红椅、expansive counter 配黄凳，红黄turquoise色调一直到 entrance 的 neon sign 与远端 jukebox；彩灯圣诞树站在 jukebox 旁 merry twinkling，Jenny 为不幸孩子收集的 gifts nestled 在最低枝下等 annual cookie-decorating party 分发。",
 "familiarly, turquoise booths, expansive counter, yellow stools, neon sign, twinkling, nestled beneath, distributed",
 "familiarly 的亲昵称呼把一家 diner 写成地标，nestled beneath 的药草般轻放动作则把礼物写成需要被守望的婴儿，节庆的表面下垫着慈善的底色。",
 "Joint 的色调先记牢：turquoise 与红黄的撞色。后面 Kiki 在这里服务、Allie 来送 cookies，场景都靠这套颜色定位。"),
("Jenny was tending to a couple at the counter.","signal she’d be with us shortly.",
 "Jenny 在 counter 照顾客人，像儿子 Zach 一样有 easiness，warm smile infectious、laughter delightful；turquoise uniform 配 bright red apron、soft brown hair 束在 yellow snood 里，看起来比五十八岁年轻；她 spotting Allie 与 Vanna，举两指 signal 稍后就来。",
 "tending to a couple, easiness, infectious, delightful, turquoise uniform, bright red apron, yellow snood, fifty-eight years, signal",
 "infectious 把笑写成会传染的病，easi­ness 则是母子共享的气质标签；two fingers up 的手势在嘈杂 diner 里比喊话更有效，Jenny 的控场能力藏在手势里。",
 "Jenny 的人物轮廓先立：温暖、年轻态、会控场。她后面 confide 的每一句，都要过这层可信的暖意滤镜。"),
("I was more than willing to wait and surveyed the diner.",
 "real menus with daily specials attached.",
 "Allie 乐意等并 survey diner：三位 similarly dressed servers 在场，两位 round curvy，Kiki 的 outfit 挂在身上让她看似比 Jenny 还瘦三个 sizes——Jenny 已 slim；她在 jukebox 旁 table 边 tapping furiously 于 iPad，customers perused menus 并 rattled off requests；直传 kitchen 虽 streamline 流程，Jenny 偏好 old-school real menus 附 daily specials。",
 "surveyed the diner, clad similarly, round and curvy, hung on her, three sizes skinnier, tapping furiously, perused menus, streamline, old-school touch",
 "hung on her 与 three sizes skinnier 把瘦写成衣架上的空荡，tapping furiously 的急促随即把她推向工作失控的边缘；old-school touch 则是 Jenny 对效率与人情的取舍表态。",
 "Kiki 的瘦与急在同一画面：外形空、动作急。后面 Jenny 谈她的 crash diet 与 sting 性格，都有了视觉出处。"),
("She’s always on a crash diet of some sort.",
 "yells at the chef and kitchen staff.”",
 "Jenny 说她总在某种 crash diet、提醒她 depletion vitamins、劝 multivitamin 或至少 B12 帮 thinning hair，她拒绝、说 nothing artificial 入体（air quotes artificial）；她像 honeybee 在桌间 whirlwind，可 honeybee 会 sting，她对 chef 与 kitchen staff yells。",
 "crash diet, deplete her vitamins, multivitamin, thinning hair, nothing artificial, whirlwind, honeybee, sting, yells",
 "air quotes 把 artificial 一词变成了她的信条；honeybee 与 sting 两个词把勤劳与攻击性绑在同一种昆虫身上，人物缺点被一词点透。",
 "Kiki 的标签先记：节食拒药、会 sting 人。后面她在 inn 的急躁与消瘦都能回指这里。"),
("Does she ever talk about her finances?”",
 "what they need.”",
 "Vanna 追问 finances 与 raise；Jenny frowned 不答，笑说她只来一个月、要 raise 太 brazen，hook chin 向 Kiki 说想 grill 她就等 break 五分钟后；Jenny 澄清 grill 的是 Allie 不是 Vanna，说她恒好奇、儿子也说她能揣摩 clients 想要与需要什么。",
 "finances, asked for a raise, brazen, grill her, break in about five minutes, curious",
 "pointed 的自知让盘问的冒犯感先被 narrator 点破，brazen 的评价则把新人身份变成挡箭牌；grill her 的玩笑随即把拷问降级为好奇心，Jenny 的护短藏在玩笑里。",
 "Kiki 的财务状况在这里被挡下。Jenny 的 frown 是第一道门，后面直接问 Kiki 本人是第二道门。"),
("“Erwin Scroggie must be beside himself with grief,” Jenny said.",
 "pinched the novella in a fit of pique.”",
 "Jenny 说 Scroggie 必 beside himself with grief，说他与 Gilbert 上周来 lunch、照例坐 counter、每月如 clockwork，how they could wax on about books，嘴巴一直动、能吃下东西真 wonder；Vanna 猜 Scroggie 可能 fit of pique pinched novella，Allie 心想为何她急着把他当 bad guy。",
 "beside himself with grief, sat at the counter, as they always did, once a month like clockwork, wax on about books, wonder they ate a thing, fit of pique, pinched",
 "like clockwork 把每月一餐写成钟表节奏，wax on 的滔滔不绝与 wonder they ate 的调侃则把两人的交情写成可观察的场景；fit of pique 的猜测随即被 narrator 的疑问顶住。",
 "Scroggie 与 Gilbert 的月度午餐先存档。两人关系越近，Scroggie 的 grief 越真，后面他的保额也被这份关系重新估价。"),
("Don’t judge a book …” Jenny said, not completing the metaphor.",
 "knock me over with a feather.”",
 "Jenny 说 don't judge a book 并未完成 metaphor，说 man 有 generous soul，多年前 lent her seed money；她 eyes moistened，说他 knew 她丧夫、需要 help；Vanna 惊叹 blow me over with a feather，Allie murmur 纠正那句习语是 knock me over with a feather。",
 "generous soul, lent me seed money, lost Zach’s father, needed help, moistened, knock me over with a feather",
 "generous soul 与 lent seed money 把 Scroggie 的慈善落到一笔具体的钱上，moistened 的眼眶则把感激写成身体反应；习语的纠正小插曲在泪光里插了一句轻松，Jenny 的叙述节奏一紧一松。",
 "seed money 是 Scroggie 人设的证据。他借钱给丧夫的 Jenny，这份慷慨与他对父亲辈的 contempt 并存，读者要同时记两面。"),
("Yes, it was so sad. Before that, he was a jovial sort.",
 "from a rare blood disease.",
 "Jenny 说 before that 他是 jovial sort、cracking jokes、极 witty，family move away 把他 broke；她 hand over heart 说 horrible to lose love of your life；Allie 暗想 Jenny 在以己度人：丈夫在 Zach 高中时去世，Noeline 失去两位丈夫，second husband Tegan 的父亲、她 true love 死于 rare blood disease。",
 "jovial sort, cracking jokes, extremely witty, moved away, broke him, lose the love of your life, rare blood disease, piece herself together",
 "jovial 与 witty 的形容词链把年轻 Scroggie 写成另一个人，broke him 的动词随即把转折落在搬家那一刻；rare blood disease 的具体死因则让 Noeline 的丧夫史有了医学的确定性，与 Scroggie 的失恋形成两种失去的对照。",
 "Scroggie 变了一个人：从 witty 到 crusty。后面他对新人粗暴的腔调，要回到这段失恋史里找根源。"),
("I’m not much of an Internet enthusiast,",
 "customers confess things.”",
 "Jenny confide 说她不擅长上网 deep dive 查那女人去了哪，并带点背着 Noeline 说：她认为 Erwin 对 Noeline sweet on her；Vanna went pale 说 no way，Jenny 应 way；Jenny crooked head 向 counter 自比 bartender，说 customers 喝咖啡吃餐时 confess things。",
 "not much of an Internet enthusiast, deep dive, tan my hide, sweet on her, went pale, bartender, chowing down, confess things",
 "tan my hide 的背人语气把这句八卦写成秘密的通风，bartender 的自比随即解释信息源头：counter 是 confession 的场所，Jenny 的情报网络是餐桌。",
 "Erwin 对 Noeline 的心意在这里被第三方坐实。它解释了 Noeline 为何敢 taunt 他不叫 Erwin，也解释他为何肯借展初版。"),
("I worried he wouldn’t recover,” Jenny said.",
 "returned to the land of the living.”",
 "Jenny 说担心他 recover 不了，但他 youthful strong，army 给了他 perspective 与 world of good，再遇 Allie 便 returned to land of the living。",
 "recover, youthful, strong, army, perspective, returned to the land of the living",
 "recover 与 perspective 把恢复写成军队给他的转折，land of the living 的归来一词把 Allie 的出现写成复活点，Jenny 的叙事在感激里收尾。",
 "Zach 的旧伤在这里被母亲完整讲述。后面他对 Allie 的冷处理（不回短信）要回到 Becky 这段关门史里读。"),
("“Sculptures and such.” Kiki’s face lit up with excitement.",
 "There’s no money in it.”",
 "Kiki 说想做 sculptures，face lit up 说按靠 client request 的 personal items：cat prints、dog prints、Christmas tree ornaments、garden pots、vases 之类；但 Yale chides 她、叫 pipe dream、说没钱。",
 "personal items, upon a client’s request, cat prints, dog prints, Ornaments for Christmas trees, Garden pots, Vases, chides me, pipe dream, sculptures",
 "lit up 的脸与 pipe dream 的冷水在同一段对撞，sculpture 清单越具体，Yale 的 chide 越显得残忍。",
 "Kiki 的梦想与放弃同框存档：sculpture 是她真心想要的东西，college 的终止是现实落点。后面她若为钱越界，动机有了出处。"),
]
blocks.append(("A Ukrainian American avant-garde artist and sculptor.",
 "throw good money after bad.”",
 "Vanna 说她是 Ukrainian American avant-garde artist 与 sculptor、已故多年但她 loves his stuff，art history 是她大学 major，Allie 才知；Kiki 说试过 college 不成，母亲说不打算 earn degree 就不 throw good money after bad。",
 "Ukrainian American avant-garde artist, sculptor, art history, major in college, throw good money after bad",
 "avant-garde 与 sculptor 把 Archipenko 的行家身份说清，art history 的背景随即让 Vanna 的 chortle 有了底气；throw good money after bad 的母亲经济学把梦想终止写成投资谚语。",
 "Kiki 的梦想与放弃同框存档：sculpture 是她真心想要的东西，college 的终止是现实落点。"))
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 12. Chapter 12\n\n## 本章导航\n")
out.append("- **一句话概括**：Allie 与 Vanna 送 cookies 到 Jukebox Joint，Jenny 谈 Kiki 的节食与脾气、被问财务时挡下，揭 Scroggie 与 Gilbert 的月度午餐、seed money 与年轻时的恋爱史，并讲 Zach 丧妻 Becky 后 shut down 的旧伤；休息时 Kiki 谈雕塑梦想被 Yale 斥为 pipe dream。")
out.append("- **情感弧线位置**：diner 的暖色日常里逐层打开三个人物的伤口，Kiki 的梦想段落以泪意收束全章。")
out.append("- **线索结构**：Kiki 的进食与财务疑点、Scroggie 的慷慨与失恋双面、Zach 的丧妻史三条人物线并行，novella 本身退居背景。")
out.append("- **人物弧线**：Jenny 从店主转为情报源，Vanna 的 art history 背景意外揭开，Kiki 的梦想在现实面前收声。")
out.append("- **叙事手法**：送货动线带出 diner 场景，闲谈中穿插旧史，休息时间的短谈收束人物。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("familiarly","熟稔地",{"s":"known familiarly to locals as the Joint","e":"as the Joint"}),("infectious","有感染力的",{"s":"Her warm smile was infectious.","e":"Her warm smile was infectious."}),("snood","发网",{"s":"her soft brown hair secured in a yellow snood","e":"in a yellow snood"}),("brazen","厚颜无耻的",{"s":"She’s only been here a month. That would be brazen.”","e":"That would be brazen.”"}),("jovial","开朗的",{"s":"Before that, he was a jovial sort.","e":"he was a jovial sort."}),("confess","坦白，倾诉",{"s":"customers confess things.”","e":"customers confess things.”"})]),
("⭐⭐ 进阶",[("surveyed","环顾",{"s":"I was more than willing to wait and surveyed the diner.","e":"surveyed the diner."}),("skinnier","更瘦的",{"s":"made her appear three sizes skinnier than Jenny","e":"than Jenny"}),("whirlwind","旋风般的",{"s":"She’s a whirlwind of activity, like a honeybee","e":"like a honeybee"}),("sting","蜇，刺伤",{"s":"Unfortunately, the honeybee can sting at times.","e":"can sting at times."}),("clockwork","钟表般规律地",{"s":"once a month like clockwork","e":"like clockwork"}),("moistened","湿润了（眼眶）",{"s":"Her eyes moistened.","e":"Her eyes moistened."})]),
("⭐ 常用",[("operate","PLACEHOLDER_V"),("booths","卡座","turquoise booths, red chairs, and an expansive counter"),("counter","柜台","sat at the counter, as they always did"),("lunch","午餐","were in last week for lunch."),("money","钱","There’s no money in it.”"),("college","大学","tried college,” Kiki said. “It didn’t work out for me.”")]),
]
vocab[2][1][0]=("curvy","丰满的",{"s":"Two of the servers were round and curvy.","e":"were round and curvy."})
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\n送 cookies 到 Joint 时 Jenny 揭开 Kiki 的节食与脾气、挡下财务问题，讲尽 Scroggie 的慷慨与失恋、Zach 丧妻的旧伤；休息时 Kiki 的雕塑梦想被 Yale 斥为 pipe dream，以 serve tables 与 one day at a time 收束。")
(book/"ch13 chapter 12.md").write_text("\n".join(parts))
print("written",len(blocks))
