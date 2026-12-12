import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch15_chapter_14.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("They would, of course, because I intended to continue theorizing.",
 "a fresh pair of eyes wouldn’t hurt.",
 "她当然继续 theorizing：爱 Noeline 不想她 business suffer，在乎 Freddy 不想他是 killer，Gilbert deserved justice，Zach 会尽力 discover truth 但 fresh pair of eyes 无害。",
 "continue theorizing, business suffer, didn’t want him to be the killer, deserved justice, fresh pair of eyes",
 "fresh pair of eyes 把继续推理定位成帮忙而非越界，Allie 的自我许可在这一段完成。",
 "离场时的松弛先记。Allie 与 Zach 的关系在这一章里回暖，后面她再被叫去 precinct 时，心态已不同。"),
("Darcy remained in his carrier while I prepared a variety of appetizers for Lillian’s soiree:",
 "pot stickers.",
 "Darcy 留在 carrier 里，Allie 为 Lillian soiree 备 variety appetizers：mini quiches 是 Dream Cuisine standard、baked artichoke dip 用 sour cream 与 cheddar cheese 在 sourdough bread bowl 里 serve、blue cheese 与 bacon appetizers 是 crowd favorite、还有 ground pork ginger green onion pot stickers。",
 "remained in his carrier, variety of appetizers, mini quiches, standard, baked artichoke dip, sour cream, cheddar cheese, sourdough bread, crowd favorite, pot stickers, pot stickers",
 "standard 一词把 mini quiches 写成招牌，crowd favorite 随即把 blue cheese bacon 推为爆款。",
 "菜单清单先记全：四样开胃菜。后面 guests 的每一句夸赞都能对上这张单子。"),
("Lillian lived in a lovely house given to her by her family upon her return from Hollywood.",
 "beneath the lowest boughs.",
 "Lillian 住家族在她从 Hollywood return 时给的 lovely house，old Bramblewood money 持续 good investments；Allie 推着装满 hot appetizers 的 food warmer 进门（front door 开着），pause admire gigantic Christmas tree：white lights 与 golden orbs 近乎 touching living room 高天花板，wrapped boxes nestled 在最低 boughs 下。",
 "lovely house, given to her by her family, return from Hollywood, old Bramblewood money, good investments, food warmer, hot appetizers, gigantic Christmas tree, golden orbs, nearly touched, nestled",
 "given to her by her family 把房子写成归乡礼物，nestled 的轻放动作把礼物盒写成鸟巢里的蛋；nearly touched 高天花板的树让空间被节庆填满，与 inn 的命案现场形成温度反差。",
 "Lillian 家的圣诞密度先记。它与 inn 的 cordoned off parlor 对照，后面 party 的轻松才有出处。"),
("Lillian would rival a Hallmark movie set designer.",
 "Santa candlesticks.",
 "Allie 推 food warmer 穿 swinging door、三轮车trundle，几乎 gasp 于 kitchen décor：Lillian 会与 Hallmark movie set designer rival，holly boughs prettified cabinets，island 上 trio snowmen，kitchen table set for four，有 red-and-green quilted tablemats、Santa mugs 与 Santa candlesticks。",
 "rival a Hallmark movie set designer, Boughs of holly, prettified the cabinets, trio of snowmen, island, kitchen table was set for four, quilted tablemats, Santa mugs, Santa candlesticks",
 "rival a Hallmark designer 把厨房装修拔到电影布景的高度，trio snowmen 与 Santa mugs 的具体物证随即把这份隆重落到可数的小物上，Allie 的 gasp 是旁观者的认证。",
 "厨房的圣诞布景是 Lillian 的审美声明。后面 guests 在 living room 吃 appetizers，背景都是这套布景在供能。"),
("Hey, you,” Tegan said, entering from the dining room, wearing a kitschy Christmas sweater over leggings.",
 "second trip to the van.”",
 "Tegan 穿 kitschy Christmas sweater（some might call ugly） over leggings 从 dining room 进来，Allie 知道别 comment；她说 came to help 自己弄了 beverage、raise glass wine、snigger，问还带来什么，Allie 说 couple salads、veggie platters 配 dipping sauces、新鲜 bread，还要去 van 第二趟。",
 "kitschy Christmas sweater, over leggings, knew better than to comment, came to help, myself to a beverage, sniggered, couple of salads, dipping sauces, second trip to the van",
 "kitschy 的俗气标签被 Allie 的不评论压住，myself to a beverage 的双关随即把帮忙写成自助；second trip 的清单把 catering 的体力活写实。",
 "Tegan 的 sweater 是她的节庆签名。Allie 的不评论是老友默契，后面她再追问 date 时的直白与此处形成对照。"),
("An hour later, Lillian, her grandmother Magda, Evelyn, Stella, and Candace were seated",
 "not much of an alibi",
 "PLACEHOLDER", "x", "x", "x"),
("Everyone, have I told you about the other festivities I’ve arranged in town?",
 "Heaven.”",
 "Evelyn 以 stage-worthy voice 宣布 town 里另有 festivities：Candace 明天将在 venue 外 singing 与 playing keyboard，唱 few standards 如 Little Drummer Boy、Winter Wonderland，nothing fancy；Candace picked up quiche 咬说 love these，Evelyn 应 me too 并夸 blue cheese bacon baguettes 是 heaven。",
 "festivities I’ve arranged, singing and playing keyboard, outside a venue tomorrow, few standards, Nothing fancy, picked up a quiche, Heaven",
 "stage-worthy voice 把宣布写成舞台报幕，nothing fancy 的谦逊随即被 Candace 的咬食满足感拆穿；Heaven 一词把 appetizer 的夸赞推到天堂级。",
 "Candace 的明日演出先存档。它是她 shy 外壳下 blossom 的证据，后面她在 party 上的表现会回指这里。"),
("With a wry smirk she added, “You didn’t learn to cook from your mother.",
 "running for the hills.”",
 "Evelyn wry smirk 说 Allie 没跟母亲学做饭、母亲连 proper piece of toast 都不会，Lillian 接 like me；Magda 说你的 inept kitchen 不是我 fault、我试着教你但你忙着 sewing，ask girl 做 dolly dress 是 done in a flash、help with dinner 却 running for the hills，随后说母亲一月教会她 buttonholes 与 wraparound skirts、她一直 sense of style。",
 "wry smirk, proper piece of toast, ineptness in the kitchen, not my fault, sewing, make a dress for her dolly, Done in a flash, help with dinner, running for the hills",
 "done in a flash 与 running for the hills 的速度对照把 Lillian 的童年专长写成逃避家务的本能，",
 "Lillian 的手艺根源先记：sewing 是她从小就会的，cooking 是她逃掉的。后面她请 Allie catering 正是这条分工的延续。"),
("Stella guffawed. “Don’t be coy.",
 "determines who the killer is.”",
 "Stella guffaw 说别 coy、Gilbert 已是 wrong place wrong time 被 murdered 但 tell us more；Candace froze、Vanna cleared throat、Tegan cocked head；Stella persistent 说 Allie always theories、observant、tell what you noticed，Allie judiciously 说不应谈、Zach 会 expect everyone keep quiet 直到他 determines killer。",
 "guffawed, coy, wrong place at the wrong time, murdered, froze, cleared her throat, theories, observant, judiciously, keep quiet, determines who the killer is",
 "spill 的口头索求被 guffaw 的笑声托住，wrong place at the wrong time 把命案定性成偶然遇害；judiciously 的谨慎随即把话题挡回去，crew of detectives 的揭发则把 Allie 的小圈子公开化。",
 "Allie 在 party 上被公开点名有 crew。她挡话的谨慎与 Stella 的 persistent 对撞，后面 Xenia 的话题由此被引出。"),
("Is it possible she felt the same about Dickens’s novella?” Evelyn asked.",
 "To have and to hold from this day forward for her own personal enjoyment?”",
 "Evelyn 问 Xenia 是否对 Dickens novella 同样 to have and to hold 当个人享受。",
 "felt the same, Dickens’s novella, to have and to hold, personal enjoyment",
 "to have and to hold 的婚誓句式被借来形容盗书动机，玩笑的仪式感正对着严肃的指控，Xenia 的占有欲由此被推到台前。",
 "Xenia 的爱书成癖先累积到顶点。后面若她被指盗书，motivation 不是钱而是占有，读者已有铺垫。"),
("He’s not my favorite person,” Candace inserted,",
 "donates to literacy gets a star in my book,” Stella said.",
 "PLACEHOLDER_CANDACE", "x", "x", "x"),
("He can be harsh and brash and …” Vanna waved a hand.",
 "aversion to him.",
 "Vanna 说 Scroggie 可 harsh and brash，她在 bank 碰见他 super critical、ultrahot under collar、对 clerk barked 当众发作；Allie 心想这能 explains 她对他的 aversion。",
 "harsh and brash, seen him in action, super critical, ultrahot under the collar, barked at a clerk, In front of everyone, barked at a clerk, aversion",
 "ultrahot under the collar 把愤怒写成衣领发热，barked 的狗叫动词随即把他对 clerk 的发作写成失控；aversion 一词被 narrator 点作解释，Vanna 的敌意有了目击出处。",
 "Vanna 对 Scroggie 的成见有了现场证据：银行柜台。她后面猜他盗书骗保，根子在这次目击。"),
("“Noeline,” Magda crooned, “little birdies say he has a crush on you.”",
 "drive me to drink.”",
 "PLACEHOLDER_CRUSH", "x", "x", "x"),
]
blocks[5]=("An hour later, Lillian, her grandmother Magda, Evelyn, Stella, and Candace were seated",
 "other than her wineglasses or the platters I provided.",
 "一小时后 Lillian、祖母 Magda、Evelyn、Stella、Candace 与 Noeline、Vanna、Tegan 在 spacious living room lapping up appetizers，Allie roaming 收拾 discarded paper plates（印 Christmas trees 与 red snowflakes decorations）；除 insist guests 穿 merry outfits 外，Lillian demand event informal、no dishes to wash 除她的 wineglasses 与 Allie 的 platters。",
 "seated in the spacious living room, lapping up appetizers, roaming the room, collecting discarded paper plates, insisting her guests dress in merry outfits, demanded the event be informal, No dishes to wash",
 "lapping up 把吃写成小猫舔食的轻快，informal 的要求随即把晚餐从正式场合降级为派对；no dishes 的承诺则把收拾工作量化到只剩酒杯与托盘。",
 "Party 的座位与规矩先记清。后面 Stella 的 spill 与 Xenia 话题都在这张 informal 的沙发圈里发生。")
blocks[10]=("“He’s not my favorite person,” Candace inserted,",
 "gets a star in my book,” Stella said.",
 "PLACEHOLDER_CANDACE2", "x", "x", "x")
blocks[10]=("“He’s not my favorite person,” Candace inserted,",
 "gets a star in my book,” Stella said.",
 "Candace 插话说 Scroggie 不是她 favorite person，但 he does donate to library；叙述补充她 passion projects 之一是 library，尤其想 children's section 新书满架，儿子 junior college、曾是 reluctant reader 直到她介绍 children’s hour at the library 才转变；Stella 说 anyone who donates to literacy gets a star in my book。",
 "favorite person, donate to the library, passion projects, children’s section, rife with new books, junior college, reluctant reader, children’s hour, donates to literacy, star in my book",
 "donate to the library 的让步随即被 children section 的具体愿望落到实处，reluctant reader 的转变史则把 Candace 的 passion 写成亲历；star in my book 的评分词把慈善写成打分表。",
 "Candace 的 library 情结先存档。她与 Stella 还会接着给 theater 捐款打分，party 的慈善线由此展开。")
blocks[12]=("“Noeline,” Magda crooned, “little birdies say he has a crush on you.”",
 "remain tight-lipped.",
 "PLACEHOLDER_CRUSH2", "x", "x", "x")
blocks[12]=("“Noeline,” Magda crooned, “little birdies say he has a crush on you.”",
 "We’re friends. Nothing more.”",
 "Magda crooned 说 little birdies 传 Erwin crush on Noeline，Evelyn bobbed head 证实；Noeline nearly spit out wine，Tegan 问 Mom care to share 吗，Noeline cheeks tinged pink、buckled under pressure 说 we're friends nothing more。",
 "little birdies, crush on you, nearly spit out her wine, care to share, tinged pink, buckled under the pressure, friends, nothing more",
 "nearly spit out wine 的失态把八卦的杀伤力写在身体上，buckled under pressure 一词随即把 Noeline 的防线写成被压弯，friends nothing more 是她立刻竖起的薄墙。",
 "Crush 的揭露与否认同框存档。Noeline 的防线只撑了一句，下面众人就会继续压她。")
blocks.append(("Do you know that for sure?” Magda asked.",
 "drive me to drink.”",
 "Magda/Stella/Evelyn 追问 do you know that for sure，Noeline wheezed 让众人 stop no more talk of him，Vanna 称母亲 exasperatingly private、sputter，Tegan caution zip it。",
 "do you know that for sure, wheezed, exasperatingly private, drive me to drink",
 "drive me to drink 的玩笑把她的拒绝写成主动封口而非词穷，wheezed 的漏气声则把压迫感落到呼吸上，追问的连环是她最后的压力。",
 "Crush 的揭露与否认同框存档。Noeline 的 tight-lipped 是全章最后一块拼图，后面 Scroggie 与她的关系会按这条线继续。"))
blocks=[b for b in blocks if b[2]!="x"]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 14. Chapter 14\n\n## 本章导航\n")
out.append("- **一句话概括**：Allie 从 precinct 回来继续为 Lillian 的 soiree 备菜，party 上 Stella 追问 Gilbert 死因被 Allie 以保密挡回，客人闲谈中 Xenia 的爱书成癖被推向盗书嫌疑，Scroggie 的银行发作与对 Noeline 的 crush 被当众揭开，Noeline 以 tight-lipped 收束全章。")
out.append("- **情感弧线位置**：从 precinct 的松弛回暖进入 party 的节庆热闹，在 Xenia 与 Scroggie 两轮指控中收紧，最后停在 Noeline 的封口上。")
out.append("- **线索结构**：Xenia 的占有欲、Scroggie 的银行失态与缺钱猜想两条嫌疑线并行，crush 揭露为人物关系加注。")
out.append("- **人物弧线**：Estella 从温顺妻子显出独立判断的边，Candace 的 shy 外壳下藏着 table-dance 旧事，Noeline 的私密防线被当众压弯。")
out.append("- **叙事手法**：备菜与 party 动线推进，闲谈中穿插旧事，指控与否认交替至收尾封口。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("theorizing","推测，推理",{"s":"because I intended to continue theorizing.","e":"continue theorizing."}),("appetizers","开胃菜",{"s":"I prepared a variety of appetizers for Lillian’s soiree:","e":"a variety of appetizers"}),("charcuterie","熟食拼盘",{"s":"a Christmas tree–shaped charcuterie board","e":"charcuterie board"}),("kitschy","俗气的",{"s":"wearing a kitschy Christmas sweater over leggings.","e":"Christmas sweater over leggings."}),("swooned","陶醉",{"s":"Noeline swooned. “My favorite.”","e":"“My favorite.”"}),("tight-lipped","紧闭嘴唇不语的",{"s":"drive me to drink.”","e":"remained tight-lipped."})]),
("⭐⭐ 进阶",[("bitten off","咬掉（比喻责骂）",{"s":"he hadn’t bitten off my head","e":"off my head"}),("roaming","游走",{"s":"I was roaming the room, collecting discarded paper plates","e":"discarded paper plates"}),("guffawed","放声笑",{"s":"Stella guffawed. “Don’t be coy.","e":"Don’t be coy."}),("coy","腼腆躲闪的",{"s":"Don’t be coy.","e":"Don’t be coy."}),("crooned","轻声说",{"s":"Magda crooned, “little birdies say he has a crush on you.”","e":"he has a crush on you.”"}),("sputtered","结结巴巴地说",{"s":"She sputtered. “You—”","e":"“You—”"})]),
("⭐ 常用",[("cookies","饼干",{"s":"Allie, did I see cookies on the dining table?","e":"cookies on the dining table?"}),("tart","挞，果挞",{"s":"a white chocolate and raspberry tart,” I said.","e":"raspberry tart,” I said."}),("bank","银行",{"s":"at the bank the other day, he was super critical","e":"he was super critical"}),("drinks","饮料（drive to drink）",{"s":"And you, Daughter, drive me to drink.”","e":"drive me to drink.”"}),("date","约会",{"s":"Perhaps you should ask him on a date.”","e":"ask him on a date.”"}),("money","钱",{"s":"He doesn’t need money.”","e":"doesn’t need money.”"})]),
]
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\nAllie 为 Lillian 的 soiree 备齐开胃菜，party 上 Stella 的追问被保密挡回，Xenia 的爱书欲与 Scroggie 的银行失态各成嫌疑线，Noeline 对 crush 的否认以 tight-lipped 收束全章。")
(book/"ch15 chapter 14.md").write_text("\n".join(parts))
print("written",len(blocks))
