import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch14_chapter_13.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("After making deliveries, Vanna headed to a lunch date—she was cagey about with whom;",
 "drove to Feast for the Eyes.",
 "送完货后 Vanna 去 lunch date、对对象 cagey，Allie suspected 是 councilman；Allie 收集 Darcy 与 extra chocolate pecan cookies，驱车去 Feast for the Eyes。",
 "making deliveries, lunch date, cagey about with whom, suspected the councilman, collected Darcy, extra chocolate pecan cookies, drove to Feast for the Eyes",
 "cagey 一词把 Vanna 的保密写成钓鱼者的耐心，suspected 的猜测随即被 narrator 自己标明只是怀疑；cookies 的携带则把下午的拜访写成礼物而非空手。",
 "Vanna 的 lunch 对象仍是悬念。Allie 的怀疑先存档，后面 Parker 的名字会一次次被验证或推翻。"),
("When I entered, it felt like I’d walked into a Christmas wonderland.",
 "browsed titles.",
 "Allie 进店像走进 Christmas wonderland：Chloe 加了更多 decorations、在 book tree 上 sprinkled tinsel，把《A Christmas Carol》quotes 用 sprigs of holly spruced up；Mariah Carey 的 All I Want for Christmas Is You 在 speakers 里放，两位 mystery readers sashaying 着 beat 浏览书名。",
 "Christmas wonderland, added more decorations, sprinkled the book tree with tinsel, spruced up, sprigs of holly, sashaying to the beat",
 "wonderland 的比喻把书店写成节庆国度，sprinkled 与 spruced up 的装饰动词层层叠加；sashaying 的舞步则把购物写成派对，谋杀案的阴影被店内温度暂时推开。",
 "书店的节庆密度先记牢。后面 Candace 的歌声与 Can-Can 的由来，都长在这片热闹里。"),
("Stella Burberry, a regular customer, trailed her.",
 "What a dramatic change.",
 "Stella Burberry 是 regular customer，这次没把 hair 盘在头顶如常、反而 chopped off 到一英寸长，Allie motion 表示 love 新 hairdo，她 smile；这是 dramatic change。",
 "regular customer, trailed her, piled on top of her head, as was her norm, chopped it off, inch long, dramatic change",
 "piled on her head 的日常盘发与 inch long 的骤短形成发型对撞，dramatic change 一词点明这不是理发是宣言；motion 与 smile 的无声交流则把夸赞写得轻巧。",
 "Stella 的短发是她的视觉标记。后面她再出场，读者靠这一英寸的头发就能认出她。"),
("On the table in front of the counter was a gorgeous array of fruit and cheese and a spray of red flowers.",
 "toward the door.",
 "Tegan 说 mom 认为 inn guests 吃不多、该分享 perishables，桌上有 fruit cheese 与 red flowers 的 gorgeous array；她把 purchase 装袋递给带两 toddlers 的 mother，送孩子 happy reading。",
 "weren’t eating much, share the perishables, gorgeous array, finalizing a sale, shepherded her children toward the door",
 "perishables 的易腐词把分享的理由写成功能性的，shepherded 的牧羊动作把母亲带孩子写成牧群移动。",
 "Perishables 的转移说明 inn 的客人没胃口。谋杀的余波已经写进饮食习惯，后面晚餐的勉强正常都有来处。"),
("“Date? You were dressed up. It wasn’t for dinner. Coffee, maybe?”",
 "She pinched my arm.",
 "Allie 追问 date：Tegan dressed up 不是为 dinner、可能是 coffee，Tegan 说 you don't know him；Allie 自封 wingman 说应 check him out，Tegan 说 nothing casual let it go 并 pinch 她胳膊，Allie wince 同意。",
 "dressed up, dressed up, wingman, check him out, let it go, pinched my arm",
 "wingman 的自封随即被 pinched 的身体回击封口；let it go 的拒绝说得越轻，越显得那晚不轻。",
 "Tegan 的 date 仍是黑箱。她保护的不是隐私那么简单，pinch 的力道说明这话题不能碰。"),
("Do you have a Miss Havisham getup?",
 "donated time to good causes.",
 "Stella 问有没有 Miss Havisham getup，Lillian guffaw 说你不是 old prune、不会让你穿；Stella 揣她开玩笑，两人是好朋友、常为 good causes 捐时间。",
 "Miss Havisham getup, guffawed, old prune, won’t let you wear it, nudged her in jest, good causes",
 "old prune 的毒舌把 Havisham 的老处女形象挡在门外，nudged in jest 的推搡随即证明这是熟人间的玩笑；熟人间的玩笑把拒绝写得轻松。",
 "Miss Havisham 被否决先记。后面 party 上谁穿哪套行头，Stella 的这一件已经有了答案：不会是那套。"),
("I had a small soiree the other night,",
 "not to tell her husband.”",
 "Lillian 说前夜 small soiree 喝了 wee bit too much，Candace 在 coffee table 上跳舞留名 Can-Can，她 bent arm 做 low kick 模仿，giggling 说 wish 有 camera、Candace 让她 promise 不告诉 丈夫。",
 "small soiree, wee bit too much, coffee table, low kick, camera, promise not to tell her husband",
 "wee bit too much 的下流自谦把醉态写轻，low kick 的身体模仿随即把那晚的疯狂具象化；promise not to tell 的约定则给八卦上了封条，Allie 的假 pout 是封条外的敲门声。",
 "Can-Can 的由来先存档：醉酒桌舞。它解释绰号，也暗示 Candace 的另一面藏在丈夫面前不能示人。"),
("“Tonight. Seven-thirty. Figure on seven to eight people.”",
 "ready for filling.",
 "Lillian 说今晚 soiree 七点半、七到八人，赶来邀几位 women 去 beg 她们在 theater 做 volunteer，feeding 她们 sweeten lure，问能否 manage、不必 fancy、heavy hors d'oeuvres 就行、pretty please 并 daintily curl 一缕头发、batted eyelashes；Allie 笑应 sure，说今晚无 event 且有 plenty pre-made bite-sized pastry shells 待填。",
 "Tonight, Seven-thirty, seven to eight people, last minute, beg to volunteer, sweeten the lure, manage, fancy, Heavy hors d’oeuvres, pre-made bite-sized pastry shells",
 "sweeten the lure 把喂食写成诱饵的甜头，daintily 与 batted eyelashes 的撒娇动作随即把请求写成表演；pre-made pastry shells 的现成库存则让 Allie 的答应有了物质基础。",
 "今晚的 catering 插单先记时间与人数。它占用 Allie 的夜晚，后面她与 Zach 的时间线在这一格交错。"),
("Got time?",
 "unicorns are real.",
 "Allie 收到 Zach 短信问 Got time？她回 Yes，对方回 Precinct. Now.；Lillian 问 Is it a love note？Allie cheeks blazed 说 hardly，terse tone 让她想自己可能 in hot water；她 pep talk 自己：叫去 workplace 不代表 trouble，他可能忙到只能在 precinct 谈、把 investigative proceedings 集中一处，unicorns are real 的自嘲随即拆穿安慰。",
 "Got time, Precinct. Now, love note, blazed with heat, terse tone, hot water, pep talk, investigative proceedings, unicorns are real",
 "terse tone 三个词把短信的冷硬写足，unicorns are real 的自嘲随即拆穿 pep talk 的自欺；love note 的玩笑被 blazed with heat 的脸红顶回去，Allie 的心跳先于理智。",
 "Zach 的召唤是本章下半程的开关。Precinct 而非咖啡馆，说明这次谈话是程序性的，不是约会。"),
("Organizing is what you do before you do something,",
 "for any emergency.",
 "Allie 深吸气四次数完呼出，想到 A. A. Milne 名言 organizing 是事先做的事、做时就不会全 mixed up，常被误归 Winnie-the-Pooh；她爱到在 kitchen 挂了 inscribed plaque 提醒自己 prepared for any emergency。",
 "Organizing is what you do before you do something, not all mixed up, plaque inscribed, reminder, prepared for any emergency",
 "organizing 的定义把准备写成做事前的前置动作，plaque 的物证随即把这句名言钉在厨房墙上；swathed on lip gloss 的仪式则把赴约前的紧张包装成体面。",
 "Milne 名言是 Allie 的处事信条。她用 organized 对抗失控，后面嫌疑表的列格正是这条信条的操作化。"),
("Mine was vertical. His ran horizontally.",
 "He’d dubbed the collection “Suspects.”",
 "Zach 的 timeline 横排、与 Allie 的 vertical 版不同，记了 Gilbert 与 guests 到 inn 的 hours、大约 murder time 与发现 body；时间下方 affixed 了每位 guest、guard、Scroggie、Helga、侄女、Noeline、Tegan 与她本人的 photographs 或 sketches，集合被 dubbed Suspects。",
 "ran horizontally, approximate time of the murder, discovery of the body, affixed, photographs or sketches, dubbed",
 "ran horizontally 与 vertical 的方向对撞把两人的推理风格写成版面差异，dubbed Suspects 的命名随即把照片墙的性质说透：不是证人墙，是嫌疑墙。",
 "Allie 出现在 Suspects 里。这意味着她自己在 Zach 的框架里也是一名嫌疑人，震惊点在下一块引爆。"),
("Note: Noeline Merriweather provided a list of items",
 "Person of interest: Freddy Bobb; motive: debt",
 "Note 说 Noeline 提供空间内常见物品清单、全部 accounted numbered、nothing else stolen；Suspects 问 Everyone at inn? Possible intruder? Outside conspirator?，Motive 写 financial gain 与 other，Person of interest Freddy Bobb、motive debt。",
 "accounted for, numbered, Nothing else stolen, Possible intruder, Outside conspirator, Person of interest, debt",
 "板上的条目用冒号短语罗列，把混乱的证据压成清单体；accounted for 与 numbered 的程序词说明空间排查已完成，nothing else stolen 则把失窃范围锁死在 novella 一件。",
 "白板是 Zach 的案件框架：武器、失物、可疑茶在上，头发与纤维在下。Allie 的折页观察不在板上，她的牌还没打。"),
("None. Those who knew him said he was the nicest guy in the world.”",
 "No employees.”",
 "Zach 说 none、认识他的人说他是 nicest guy in the world（mimed quotation marks around nicest guy）、他 alone 工作无 employees。",
 "nicest guy in the world, quotation marks, worked alone, No employees",
 "quotation marks 的手势把 nicest guy 写成引用的套话，worked alone 随即把 Gilbert 的工作关系缩到零，敌人名单因此为空。",
 "Gilbert 无仇先记。指纹的缺席地图在下一章的盘问里再展开。"),
]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 13. Chapter 13\n\n## 本章导航\n")
out.append("- **一句话概括**：书店节庆日常里 Vanna 的 lunch date 与 Tegan 的 date 之谜交替，Lillian 带来服装与今晚 catering 插单；Zach 短信召 Allie 到 precinct，白板上 Suspects 与 Clues 框架揭开，Gilbert 无仇、指纹只在凶器链上缺席，Allie 逐项盘问 alibi 与毛发证据。")
out.append("- **情感弧线位置**：从书店的节庆暖场滑入 precinct 的冷程序，Allie 的好奇在盘问中逐步转为被怀疑者的自证。")
out.append("- **线索结构**：白板框架搭起武器、失物、茶与毛发四类证据，折页线索仍压着未报，Zach 的指纹范围成为新焦点。")
out.append("- **人物弧线**：Allie 从围观者被列入 Suspects，Zach 以程序压住她的推理欲，Candace 的 Can-Can 另一面在闲谈里露出。")
out.append("- **叙事手法**：书店日常的闲笔铺垫，短信召唤切入办公室，白板特写与问答推进证据链。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("cagey","谨慎保密的",{"s":"she was cagey about with whom","e":"about with whom"}),("sashaying","摇摆着走",{"s":"were sashaying to the beat as they browsed titles","e":"as they browsed titles"}),("dramatic change","显著变化",{"s":"What a dramatic change.","e":"What a dramatic change."}),("perishables","易腐食物",{"s":"thought we should share the perishables.”","e":"share the perishables.”"}),("terse","简短冷硬的",{"s":"By the terse tone, I might be in hot water.","e":"I might be in hot water."}),("affixed","粘贴了",{"s":"Zach had affixed photographs or sketches","e":"photographs or sketches"})]),
("⭐⭐ 进阶",[("sprig","小枝",{"s":"sprigs of holly","e":"sprigs of holly"}),("twirl","转圈",{"s":"did a quick twirl, the skirt of her red dress fluting out","e":"the skirt of her red dress fluting out"}),("pinched","捏，掐",{"s":"She pinched my arm.","e":"She pinched my arm."}),("guffawed","放声大笑",{"s":"Lillian guffawed. “You are not an old prune","e":"You are not an old prune"}),("crooned","轻声哼唱",{"s":"She crooned the word.","e":"She crooned the word."}),("sashaying","摆动步态走",{"s":"were sashaying to the beat as they browsed titles","e":"sashaying to the beat"})]),
("⭐ 常用",[("entered","进入","When I entered, it felt like I’d walked into a Christmas wonderland."),("door","门","The customer shepherded her children toward the door."),("glow","PLACEHOLDER_V"),("texting","发短信","it was Zach texting."),("office","办公室","From his office, Zach caught sight of me"),("board","白板","dry-erase board behind his spartan desk")]),
]
vocab[2][1][2]=("buzzed","嗡嗡响（手机）",{"s":"My cell phone buzzed.","e":"My cell phone buzzed."})
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\n书店节庆里 Vanna 与 Tegan 的 date 之谜交替，Can-Can 的由来被揭开，今晚 catering 插单落定；Zach 在 precinct 亮出横排时间线与 Suspects 白板，Gilbert 无仇、指纹只在凶器链上缺席，Allie 的折页牌仍压着未打。")
(book/"ch14 chapter 13.md").write_text("\n".join(parts))
print("written",len(blocks))
