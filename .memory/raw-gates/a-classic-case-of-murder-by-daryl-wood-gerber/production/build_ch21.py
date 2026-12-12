import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch21_chapter_20.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("Zach did not reconnect with me because the receptionist buzzed him and Felicity through to the rear offices.",
 "Rae huffed and stomped out of Legal Eagles.",
 "Zach 未与 Allie reconnect：receptionist buzz 他与 Felicity 至 rear offices，Rae 想 follow，被 Felicity 用 palm impeded access 说 You're not allowed；Rae huffed 并 stomped 出 Legal Eagles。",
 "did not reconnect, buzzed him and Felicity through, rear offices, impeded her sister’s access with her palm, You’re not allowed, huffed, stomped out of Legal Eagles",
 "buzzed through 的蜂鸣把会见写成系统放行，impeded with her palm 的掌心阻拦随即把姐妹的界限写成身体动作；stomped out 的重踏则把离场写成不服判决的退庭。",
 "Felicity 的 palm 先记为她对 Rae 的第一次公开设防。Zach 与 Felicity 的 rear offices 会见，在门外留下一个被排除的 Rae。"),
("I, on the other hand, stood frozen in my spot, worried about my relationship with Zach.",
 "sent Zach after his cousin?",
 "Allie frozen 在原地担心与 Zach 的关系：他 heated stare 可 charred steaks，她问是否真 upset（此前二人还 theorized together）；她断定不可能，他在 mission grill Freddy，问是否找到 novella、pin theft 并 arrest murder、Ozzie 是否 drummed plot 把 Zach 引向 cousin。",
 "stood frozen in my spot, worried about my relationship with Zach, heated way he’d stared at me, charred steaks, really upset, theorized together, on a mission, grill Freddy, pin the theft on Freddy, arrest him for murder, drummed up a plot, sent Zach after his cousin",
 "frozen 与 charred steaks 的冷热对撞把关系写成被目光灼伤的静止，pin the theft 的钉子动词随即把指控写成可固定的罪名；drummed up a plot 的炮制词则把 Ozzie 的动机写成 engineered 的阴谋。",
 "Zach 的 stare 先记为职业冷面而非私怨。Allie 的猜测列里 Ozzie 的 plot 排在 Freddy 的债务之前。"),
("Chill, Allie.",
 "Was Freddy under someone",
 "Allie 自我 chill：Zach 或只学到 Freddy finances 需 clarification，欠钱不等于 thief 或 killer；她 mulled Scroggie lending practices，想象 whopping interest rates，问他处 lenders 是否相同、Freddy 是否 under someone's thumb（段末截断于 someone）。",
 "Chill, merely learned more about Freddy’s finances, clarification, didn’t make him a thief or a killer, lending practices, whopping interest rates, under someone",
 "Chill 的自我命令把焦虑压成祈使句，whopping 的夸张词随即把 Scroggie 的利息写成重击的原本；under someone's thumb 的拇指成语则把债务关系写成被压制的身体感。",
 "Freddy 的债务先记双轨：钱的缺口与 Scroggie 的拇指。后面 Rae 查账时，拇指的一侧会具体化。"),
("My cell phone buzzed. Tegan was calling.",
 "forwarding it to you now.”",
 "Allie 向 receptionist 挥手告别、请 Freddy 回电（若 Zach 没 haul him off to jail）并把 mobile 贴耳；Tegan 说 worried about Mom、Vanna aiming showdown，想她 sell inn quit business，texted 但看不懂其计划（Vanna 拼写 incapacity），正 forwarding。",
 "cell phone buzzed, calling, waved good-bye, haul him off to jail, mobile to my ear, worried about Mom, aiming for a showdown, sell the inn, Quit the business, incapable of using spellcheck, forwarding it to you now",
 "buzzed 的手机震动把办公室的冷场切断，aiming for a showdown 的对决词随即把 Vanna 的游说写成枪口对准母亲；incapable of using spellcheck 的能力贬损则把短信的难懂归因于发送者而非内容。",
 "Vanna 的 showdown 先记为母女对决的预告。Allie 被指定为 wingman，等于被推上谈判桌的陪审席。"),
("The adults were standing, and the children were sitting on the floor facing the Christmas tree.",
 "The adults applauded.",
 "adults 站立 children 坐地板面向 Christmas tree，看 female mime 穿 nutcracker costume 一人演 Nutcracker Suite：Clara 与 Mouse King showdown，她 hurled imaginary shoe 又 nimbly 转身以脸接 shoe，children 笑 adults 鼓掌。",
 "sitting on the floor, female mime, nutcracker costume, Mouse King, hurled an imaginary shoe, swung around to receive the imaginary shoe in her face, applauded",
 "filled 的满员动词把客厅写成临时剧场，hurled 与 receive the shoe in her face 的自掷自接随即把 mime 的身体喜剧写到脸上；twinkling 的闪烁词则把 Vanna 的在场感写成电灯泡的亮度。",
 "Nutcracker 的儿童场先记为 inn 的公关活动。它与 murder 的阴影形成明暗对照，后面的 showdown 会在此客厅外上演。"),
("Mother thought having a multigenerational event at the inn might help squelch the bad vibes the murder has created.”",
 "cookies, punch, and a show.”",
 "Vanna 说 mother 以为 multigenerational event 可 squelch murder 造成的 bad vibes（Allie 想 Grimshaw 宣称无 bad vibes 如她拥有 beachfront property on Mars）；mother 盼 show of goodwill 与 coupons for free one-night stays 鼓励 future bookings，邀 kindergarten class 与 parents 来 cookies、punch 与 show。",
 "multigenerational event, squelch the bad vibes, beachfront property on Mars, show of goodwill, coupons for free one-night stays, encourage people to book future holidays, kindergarten class, cookies, punch, and a show",
 "squelch 的压制动词把 vibes 写成可被踩灭的火苗，beachfront property on Mars 的不可能置产随即把 Grimshaw 的宣称写成空头支票；coupons 的优惠券词则把 goodwill 落到一晚免费的可计算单位上。",
 "Noeline 的公关先记手段：活动、善意、免费券。Allie 的 Mars 吐槽标出这套手段在内部人眼里的成色。"),
("She needs to lure guests who aren’t locals,” I suggested.",
 "sell this place for a sweet price.",
 "Allie 建议 lure 非本地客（Vanna 说她知道、会 advertising）；Vanna 称 bit much、已劝 toss in towel（expenses 高、cancel 不止、splayed hands）；Allie 说 she's not selling，Vanna 提 friend（Allie 接 councilman），Vanna glower 说 friend 亦是 Realtor；Allie 暗想 Councilman Stevenson 日交易员兼 Realtor 并点出他想 listing，Vanna 说 mother 可 sweet price 卖出。",
 "lure guests who aren’t locals, advertising, toss in the towel, expenses are too high, splayed her hands, She’s not selling, The councilman, Realtor, day trader and a Realtor, sweet price",
 "lure 的诱钓动词把客源写成猎物，toss in the towel 的投降手势随即把劝卖写成认输的劝降；sweet price 的甜词则把 double 的回报写成糖衣，listing 的委托词悬在段外等待点破。",
 "Vanna 的劝卖动机先记为双倍回报的甜头。councilman 兼 Realtor 的身份，是后面核查他与 inn 利益的入口。"),
("I rested a hand on my pal’s shoulder. “Chill.”",
 "anything she doesn’t want to do.”",
 "Allie 按 Tegan 肩说 chill，望其 Star Wars sweater 以 Yoda 与 British wartime motto mashup 说 Calm you shall keep and carry on you must，Tegan nod 说 good one；Allie 安慰 Vanna 不会 convince mother 做不想做的事。",
 "rested a hand on my pal’s shoulder, Chill, Star Wars sweater, mashup of Yoda, British wartime motto, Calm you shall keep, won’t convince your mother",
 "drew up short 的急停把冲入写成撞墙前的刹车，mashup 的混搭词随即把 Yoda 与 wartime motto 缝成一句安慰；every word like its own sentence 的断句则把命令写成钉子，一颗一颗钉进门框。",
 "Tegan 的立场先记：母亲不卖。她与 Allie 的 Yoda 默契，是姐妹争吵里唯一的同盟信号。"),
("Judiciously, I guided Tegan and Vanna across the foyer to the archway by the parlor.",
 "put a pin in this for a future time.”",
 "Allie 谨慎地把 Tegan 与 Vanna 从 foyer 带到 parlor 旁的 archway，提议把这场争吵像大头针一样钉住留到日后，意思是先搁置卖店与否的争执改日再谈。",
 "Judiciously, guided, archway by the parlor, put a pin in this",
 "judiciously 的谨慎修饰把 Allie 的调解写成外交手势，put a pin in this 的大头针词则把争吵钉在原地以备日后。",
 "Allie 的调解先记为降温而非裁决。她把 pin 钉下，等于把 inn 的存亡问题推迟到下一个场合。"),
("She lowered her voice and said with a grin, “I moseyed over.”",
 "Sweet, right?”",
 "Vanna 压低嗓音 grin 着说自己 moseyed over（慢悠悠蹭过去偷听），被 Tegan 斥后 flick 她手臂说听到二人谈 key；Allie 追问 key to what（safe、building 还是藏 novella 的 off-site 处），Vanna 说二人爱的音乐与 devotion 才是 long life together 的 key（Sweet right、press hand to heart）。",
 "lowered her voice, grin, moseyed over, flicked Tegan’s arm, talking about the key, To a safe? To a building?, stashed it somewhere off-site, music of their love and devotion was the key to a long life together, Sweet, right",
 "bent close together 的靠近姿势把 whispering 写成私密的密封，moseyed over 的闲逛动词随即把窃听写成散步的顺带；music of love 的抒情词把 key 从金属件换成隐喻，Allie 的 off-site 猜想被浪漫的答案当场消解。",
 "Yale/Kiki 的 key 先记为情话而非钥匙。Vanna 的 gossip 价值在于误导：她以为挖到料，其实只听到情侣的私语。"),
("Aw, big deal. You heard two lovebirds cooing.” Tegan blew a raspberry.",
 "bumped into me.",
 "Tegan 把 gossip 贬为 lovebirds cooing 并 blew a raspberry；Vanna 说 romantic 想那种爱（scowl 问 Don't you），Tegan grouse thought I had it、Allie 亦然、二人 more discerning now 并 high-five；Tegan 正问 speaking of which how's 时，porch 有 woman shrieked，Allie race 出门 halt，Vanna 与 Tegan bumped into 她。",
 "big deal, two lovebirds cooing, blew a raspberry, romantic, want that kind of love, scowled at her sister, thought I had it, more discerning now, high-fived, shrieked, raced through the front door, drew to a halt, bumped into me",
 "blew a raspberry 的吹唇音把 romantic 贬成一坨气，more discerning now 的自夸随即把失败的爱情写成鉴赏力的升级；shrieked 的尖叫则把客厅的闲谈一刀切到 porch，halt 与 bumped 的连撞把三人写成叠罗汉的围观者。",
 "尖叫先记为求婚的前奏。Tegan 与 Allie 的 discerning 默契，在求婚现场会被 Youn 的浪漫直接打脸。"),
("You will? Really?” Yale popped to his feet,",
 "for the onlooking adults’ edification.",
 "Yale popped feet 把 ring slip 上 Kiki outstretched left hand fourth finger 并 embrace 说 happiest man in world，大家 clapped；Ozzie strolling path 上 hollered Get a room，Yale sour look 说 cut it out，Ozzie 回 you cut it out（Three Steri-Strips 贴 bruised face、斥 PDA），Vanna 为 onlookers 翻译 public display of affection edification。",
 "popped to his feet, slipped the ring onto the fourth finger, happiest man in the world, clapped, hollered, Get a room, sour look, Cut it out, Three Steri-Strips, bruised face, PDA, Public display of affection, edification",
 "popped to his feet 的弹起把求婚的迟疑写成弹簧，hollered 的喊叫随即把祝福写成起哄；edification 的教化词则把粗俗缩写包装成对公众的教育，Vanna 的翻译把 Ozzie 的刻薄转成市政公告。",
 "求婚的浪漫先记被 Ozzie 的 heckle 切开。PDA 的缩写争执，是二人关系张力的第一个公开样本。"),
("A pair of binoculars hung around his neck.",
 "Was his conduct the behavior of a guilty man?",
 "pair binoculars 挂 neck、canvas backpack dangled shoulder（是否有 flask liquor？他曾说 murder 夜进 town 买 real alcohol 因 inn 只供 wine，police 是否查 alibi）；Allie wished 能告诉 Zach 他 unsteady 可能 brawl，问 conduct 是否 guilty man 行为。",
 "binoculars hung around his neck, canvas backpack dangled over one shoulder, flask of liquor, real alcohol, all they served at the inn was wine, checked out his alibi, unsteady, brawl, behavior of a guilty man",
 "reeled 与 steadied 的晃动-站稳把醉态写成可测的倾斜，binoculars 与 backpack 的双肩装备随即把他的行头写成侦察与藏酒的混搭；guilty man 的判词则把晃悠从生理问题转成道德问题，待 Zach 裁定。",
 "Ozzie 的装备与步态先记。binoculars 是他偷窥的道具签名，后面他的每一次出现都要带上这两件行头核对。"),
("Ozzie wedged past the throng to enter the inn,",
 "Please assist me.”",
 "Ozzie wedged past throng 入 inn，意外 ramming Noeline 把她推向 Kiki，Yale shot hands 防 collision 后追他说 You Buddy Hold up；Kiki 说 let him go babe、he's a boor、别给 time of day、请 Yale 回来；Noeline 说 heavens 不需要这个，要与两位 gentlemen 谈话并请 bystanders assist。",
 "wedged past the throng, accidentally ramming into Noeline, shot out his hands, prevent a collision, You. Buddy. Hold up, Let him go, babe, He’s a boor, Don’t give him the time of day, I do not need this, word with you both, assist me",
 "wedged 的楔入动词把 Ozzie 写成挤进人群的钉子，ramming 的撞击随即把求婚现场写成事故现场；shot out his hands 的急救手势则把 Yale 的求婚戒指手转成防撞的手，boor 的粗鲁标签把 Ozzie 定性为场合的破坏者。",
 "Ozzie 的冲撞先记为求婚当日的第二次失态。Noeline 请 bystanders 介入，把私人冲突升级为公共秩序问题。"),
("Over the years, Tegan and I had buddied up on a number of exploits.",
 "but I don’t have a good feeling about this.”",
 "多年 buddy exploits 让她跟进 sketchy territory 不止一次，二人曾玩 Harriet the Spy、frenemy TPing 时告知 parents；Tegan resigned 应允但说 bad feeling。",
 "buddied up, sketchy territory, Harriet the Spy, TPing a student’s house, told her parents, resigned, don’t have a good feeling",
 "blurry daze 的模糊词把谋杀写成醉酒的脱轨，solid lead 的坚实词随即把 Allie 的需求写成可交付的证据；Harriet the Spy 的童年典故则把二人探案写成旧职业的复业，resigned 的认命语气把 Tegan 的应允写成被拖下水的叹气。",
 "Allie 的新假说先记：醉酒偷书后失手杀人。它需要 Zach 的尊重作为燃料，Tegan 的 bad feeling 则是第一声刹车。"),
]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 20. Chapter 20\n\n## 本章导航\n")
out.append("- **一句话概括**：Zach 与 Felicity 去 rear offices 要谈 Freddy，Rae 被 palm 拦下；Tegan 紧张母亲被 Vanna 劝卖 inn，请 Allie 当 wingman；inn 里儿童 Nutcracker 活动与卖 inn 争吵交错，Yale 当众向 Kiki 求婚，Ozzie 带伤醉态闯入并冲撞 Noeline，Allie 推他醉酒偷书杀人的假说并拉 Tegan 入伙查他。")
out.append("- **情感弧线位置**：从 Legal Eagles 的冷场进入 inn 的卖与不卖争吵，在求婚的尖叫与掌声中升温，最后沉入 Ozzie 醉态与新假说的紧张。")
out.append("- **线索结构**：Zach 审 Freddy 的 finances 线、Vanna 劝卖与 councilman listing 线、Yale 求婚的浪漫线三线并行，Ozzie 的 binoculars/backpack 与 brawl 说辞成为新嫌疑焦点。")
out.append("- **人物弧线**：Felicity 从被保护者转为设防者，Tegan 从紧张女儿转为掀桌护母者，Allie 从 wingman 转为入伙查 Ozzie 的主动侦探。")
out.append("- **叙事手法**：办公室冷场切到 inn 公关活动，争吵被 pin 推迟，求婚尖叫打断 gossip，醉态观察收束为新假说。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("impeded","阻碍",{"s":"Felicity impeded her sister’s access with her palm.","e":"her sister’s access with her palm."}),("charred","烧焦的",{"s":"could have charred steaks.","e":"charred steaks."}),("lacking punctuation","缺少标点",{"s":"misspelled, and lacking punctuation.","e":"lacking punctuation."}),("squelch","压制，扑灭",{"s":"might help squelch the bad vibes","e":"squelch the bad vibes"}),("moseyed","慢悠悠走",{"s":"moseyed over.","e":"moseyed over."}),("mewling","呜咽般哼声",{"s":"she could still be heard mewling with joy.","e":"mewling with joy."})]),
("⭐⭐ 进阶",[("stomped","重重踩",{"s":"Rae huffed and stomped out of Legal Eagles.","e":"stomped out of Legal Eagles."}),("showdown","对决",{"s":"I think Vanna is aiming for a showdown.","e":"aiming for a showdown."}),("wingman","僚机，助手",{"s":"Be my wingman.”","e":"Be my wingman.”"}),("multigenerational","跨世代的",{"s":"having a multigenerational event at the inn","e":"a multigenerational event at the inn"}),("toss in the towel","认输，放弃",{"s":"I’ve told her to toss in the towel.","e":"to toss in the towel."}),("sidled","侧身蹭近",{"s":"emerged from behind a velvet curtain and sauntered toward me.","e":"velvet curtain and sauntered"})]),
("⭐ 常用",[("palm","手掌",{"s":"with her palm.","e":"her palm."}),("phone","电话",{"s":"My cell phone buzzed.","e":"cell phone buzzed."}),("show","表演",{"s":"acted out the story of Clara on Christmas Eve","e":"the story of Clara on Christmas Eve"}),("ring","戒指",{"s":"pinching a diamond ring between two fingers.","e":"a diamond ring between two fingers."}),("room","房间",{"s":"Get a room!”","e":"Get a room!”"}),("spy","间谍（玩耍典故）",{"s":"playing Harriet the Spy.","e":"Harriet the Spy."})]),
]
vocab[1][1][5]=("careening","猛冲",{"s":"nearly careening into her half sister","e":"careening into her half sister"})
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\nZach 审 Freddy 时 Rae 被 palm 拦下，Tegan 请 Allie 当 wingman 护母卖店；inn 儿童活动里 Vanna 劝卖与 Tegan 阻拦争吵，Yale 求婚成功后 Ozzie 醉态冲撞闯入，Allie 推出他醉酒偷书杀人的假说拉 Tegan 入伙。")
(book/"ch21 chapter 20.md").write_text("\n".join(parts))
print("written",len(blocks))
