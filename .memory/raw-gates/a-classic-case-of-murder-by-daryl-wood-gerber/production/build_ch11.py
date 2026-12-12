import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch11_chapter_10.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("Noeline said, “No, he has been reassigned.","Until I spoke with Zach.",
 "Noeline 说 guard 已被 reassigned，novella 没了就不需要他，握着 wineglass stem；Tegan glowered 着 Allie，像催她说 guard 那本 Great Expectations 的 dog-eared page，但 Allie 想先把信息留给自己，等先跟 Zach 谈。",
 "reassigned, wasn’t needed, gripped the stem, glowered, urging me to tell, dog-eared page, keep that information to myself",
 "reassigned 一词把 guard 的撤下说成职务调动而非追责，glowered 的瞪视随即把折页线索推到台前；keep to myself 与 until spoke with Zach 的延后，说明 Allie 在公开晚餐上选择了保密。",
 "折页线索被 Allie 压住先报给 Zach。读者先记住她手里有一张没打出的牌，后面它何时亮出会影响盘问顺序。"),
("Chatter began in earnest,","slept the day away.",
 "muted 请大家说说 cleared 后各自做了什么，Ozzie mutter 说不确定 everyone 都 cleared，Xenia nervous 追问；muted 的 chatter 像怕 stir up hornet's nest：Yale 与 Kiki 长走、Freddy 与 Felicity 工作、Xenia 在房里打 business calls、Dalton reading，Ozzie 的 disheveled 样子让 Allie 想他是否睡了一天。",
 "chatter, muted, hornet’s nest, disheveled, slept the day away",
 "braving a smile 把主持人的强撑写在脸上，hornet's nest 的比喻则点明这桌闲谈的危险：音量越低，越怕碰到马蜂窝；disheveled 与 slept 则把 Ozzie 的一天留成空白。",
 "Cleared 一词在桌上被当场质疑。警方的放行只是程序状态，不是清白判词，众人心知肚明。"),
("It’s my recipe,” Vanna added.",
 "Didn’t we all know people like that?",
 "PLACEHOLDER", "x", "x", "x"),
("Why are your parents so cold? a girl had asked in junior high.",
 "you wouldn’t be so miserable.",
 "PLACEHOLDER2", "x", "x", "x"),
("“What are joints of meat?” Kiki arched an eyebrow.","she got the message.",
 "Kiki 问 joints of meat 是什么，Helga 笑说通常烤的大块带骨肉、像今晚 lamb roast；Vanna 说 Helga 用的是她的 recipe，Noeline tap 她手腕 curt 表态，Vanna cheeks bloomed pink 收声。",
 "joints of meat, contains a bone, lamb roast, bloomed pink, got the message",
 "bloomed pink 的脸红替 Vanna 收住了 bragging，curt shake 的手势把母亲的制止写成无声的家规，菜单闲谈的边界在这一拍被划清。",
 "菜单在此被确认保留。谋杀案的阴影下还能谈 lamb roast，这份正常化是 Noeline 的坚持。"),
("Pippa pushed through the swinging door cradling a decanter",
 "Plenty.”",
 "Pippa cradling decanter 穿 swinging door、hip-check 门防 slam，pour 给每位 guest 与 Tegan、Allie，Noeline 与 Vanna declined；Allie sip 后 swooned，说 spice 恰到好处，问放了多少 cloves，Helga grin 说 plenty。",
 "swinging door, cradling a decanter, hip-checked, swooned, exactly the right amount of spice, cloves, plenty",
 "cradling 与 hip-checked 把端酒写成身体调度，swooned 的夸张反应则把 smoking bishop 的风味推到顶点，plenty 的回答把香料的慷慨写足。",
 "Punch 的香料是这场晚餐的情绪峰值。峰值之后物证将被亮出，读者与 guest 一样被打了措手不及。"),
("“How dare you search my room,” Xenia huffed.",
 "and Xenia went to bed.",
 "PLACEHOLDER3", "x", "x", "x"),
("That’s how he described it,” she continued. “The Dickens item. To be obscure, obviously. Item.”",
 "any of us females,” Kiki added.",
 "Xenia 说 Dalton 就是这样描述的：Dickens item，为 obscure 才这么叫、item 一词被她 stresses；她 catching snippets 只听见 let her、停顿后 burn、let her burn，认定他在 pin murder 在她身上；Felicity 说 or me，Kiki 加 or any of us females。",
 "described it, Dickens item, obscure, obviously, snippets, Let her burn, pin the murder, females",
 "snippets 一词先承认听见的是碎片，Let her burn 的重复强调却把碎片钉成证据；obscure 的解释把 item 一词说成有意含糊，pin the murder 则把指控的性质说透。",
 "Xenia 的指控靠碎片拼成。她听见的原话有多少、剪掉多少语境，是 Dalton 回应时要拆的第一块。"),
("“Who was on the call with you?” she demanded.",
 "Not much of an alibi, is it?”",
 "Vanna 追问通话对象，Dalton 说 none of your business 并 lifted his chin；Vanna 说也许 police 想知道，Kiki 与 Felicity echo，Vanna 问午夜到两点的 alibi，Ozzie 替他说 reading，Vanna fake laugh 说 not much of an alibi。",
 "on the call with you, none of your business, lifted his chin, alibi, reading, fake laugh",
 "lifted his chin 把 Daltons 的拒绝写成姿态而非言辞，none of your business 随即把谈话权限收回；fake laugh 的讥讽则戳破 reading 这个 alibi 的厚度。",
 "Dalton 的通话对象仍是黑箱。他越拒绝，越说明那通电话里有不能公开的部分。"),
("“Speaking of cute,” I said under my breath,",
 "by the way.”",
 "Allie 低声问 Tegan later 去哪、是不是 hot date，指 sparkly sweater 与 snazzy boots 追问 who is he；Tegan pull face 说 no one、liar 后 cheeks bloomed with color，Allie 问是否桌上的人，Tegan cough laugh 后接受 I'll get it out of you，称 Allie 追真相像 dog with a bone 并 thwack 她胳膊，说 that's a compliment。",
 "hot date, sparkly sweater, snazzy boots, pulled a face, liar, bloomed with color, dog with a bone, sussing out the truth, compliment",
 "bloomed with color 的脸红替 Tegan 回答了 no one，dog with a bone 的比喻则把 Allie 的追问方式写成狗叼骨头不放；compliment 的收尾把审问转成闺蜜玩笑。",
 "Tegan 的 date 是全章唯一轻松的悬念。她越否认，读者越要记住 sparkly sweater 这件衣服，后面她再出现时以此识别。"),
]
blocks[2]=("“It’s my recipe,” Vanna added.",
 "Didn’t we all know people like that?",
 "Vanna 说 asparagus soup 是她的 recipe、能按 dietary needs 做整餐与 individual dinners，还加一句 served dignitaries；Allie 差点 choke on soup，心想 since when，她以前只做 party catering；Tegan fisting unfisting hands 像要 clock 半姐妹、rapid blink 示意 cool it，Vanna oblivious；Allie 想到自己 charming 与 obnoxious 两面、charming 与 obnoxious 两面。",
 "recipe, individual dinners, dietary needs, purely a party caterer, served dignitaries, nearly choked, clock her half sister, charming side, obnoxious side",
 "nearly choked 的身体反应拆穿 Vanna 的 dignitaries 吹嘘，purely a party caterer 的限定则把她的专业边界划清；charming 与 obnoxious 两面被她自己并置，尖刻的来源指向童年。",
 "Vanna 的夸口与 Allie 的童年回望在同一段并置。读者先记住 Allie 的嘴不是天生，是被 cold 的家庭环境逼出来的。")
blocks[3]=("Why are your parents so cold? a girl had asked in junior high.",
 "you wouldn’t be so miserable.",
 "PLACEHOLDER3", "x", "x", "x")
blocks[3]=("Fern and Jamie—my father also preferred I use his given name and not Dad—were academics",
 "you wouldn’t be so miserable.",
 "童年插叙后半：Fern 与 Jamie 是 academics、没计划当 parents、Allie 是 surprise，physical contact 不是 norm；同学 taunt cold cold cold，Allie 回说 if you spent less time picking on my family and more time working on yourself, you wouldn’t be so miserable。",
 "given name, academics, surprise, physical contact, norm, taunted, miserable",
 "given name 的称呼规矩把家庭距离写进名字本身，academics 与 surprise 则解释了这份冷的来历；miserable 的回击把童年口舌的锋芒原样保留。",
 "Allie 的性格底色在这里补全。她对父母的冷、她的尖刻、她对正常家庭的渴望，都从这一段童年对话里长出来。")
blocks[6]=("“How dare you search my room,” Xenia huffed.",
 "and Xenia went to bed.",
 "PLACEHOLDER6", "x", "x", "x")
blocks[6]=("“How dare you search my room,” Xenia huffed.",
 "Helga hushed her.",
 "Xenia huffed 质问如何 dare search 她的房，Helga polite 说不是 purposely 搜、是像对待所有房一样 cleaned，every guest 签 inn policy 同意 daily room cleaning，房里 state of disarray，被 Helga hushed。",
 "how dare you, search my room, purposely, cleaned, inn’s policy, daily room cleaning, disarray, hushed",
 "purposely 的否认与 daily cleaning 的制度解释把搜房写成程序而非针对，disarray 的凌乱却被 hushed 压下，物证的来历在程序词里被合法化。",
 "missive 与房间凌乱是 Xenia 的新疑点。Allie 接下来对 Xenia 的推论，就从这间凌乱的房开始。")
blocks.insert(7, ("Perhaps she’d slipped into the parlor to steal it,",
 "and Xenia went to bed.",
 "Allie 推测她或许 slipped 进 parlor 偷书，Gilbert caught on 想 thwart 她却 meet his own demise；Felicity 说过 Xenia 雇了 clerk，她是否让 clerk 午夜 motor 到 inn 在 driveway 等她，杀人后把 novella 交给 clerk 速离、自己回床。",
 "slipped into the parlor, caught on, thwart, demise, clerk, motor to the inn, driveway, sped away",
 "slipped 与 thwart 两词把 Gilbert 从受害者翻成被灭口的撞见者，clerk 与 driveway 的接应环节则把推论补成完整链条，推论的危险性陡增。",
 "同谋推论需要 clerk 这一环来闭合。若 clerk 不存在，这条链就会断在 driveway 上。"))
blocks=[b for b in blocks if b[2]!="x"]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 10. Chapter 10\n\n## 本章导航\n")
out.append("- **一句话概括**：晚餐桌上 guard 已被 reassigned、众人 muted 谈 alibi，Vanna 的 dignitaries 吹嘘被 Allie 拆穿并引出童年回望；Pippa 亮出 Gilbert 写给 Xenia 的 missive，Xenia 反指 Dalton 的 let her burn 电话，Dalton 拒绝交代通话对象。")
out.append("- **情感弧线位置**：从 muted 的晚餐开场经菜单的短暂 amiably，到物证亮出后的当众指控，情绪在后半程骤然收紧。")
out.append("- **线索结构**：missive 的 again 与 confer、Dalton 的 item 电话、reading alibi 三条新线并行，折页线索仍被 Allie 压着未报。")
out.append("- **人物弧线**：Allie 的尖刻被追溯到 cold 父母的童年，Vanna 的夸口被连续拆穿，Xenia 从被搜房者转成指控者。")
out.append("- **叙事手法**：晚餐动线推进，童年插叙补人物底色，物证在甜点时刻亮出，指控与拒绝收束全章。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("reassigned","被重新分配","No, he has been reassigned. With the novella gone, he wasn’t needed.”"),("glowered","怒视","Tegan glowered at me as if urging me to tell them about the dog-eared page"),("insufferable","难以忍受的","Some of my acquaintances probably thought I was insufferable at times."),("self-sufficient","自立的","They want me to be self-sufficient."),("missive","信件，函件",{"s":"found a missive in your room, sent to you from Gilbert Quackenbush","e":"from Gilbert Quackenbush"}),("confer","商议",{"s":"He couldn’t wait to confer with you this evening.”","e":"confer with you this evening.”"})]),
("⭐⭐ 进阶",[("muted","低声的，压抑的","Chatter began in earnest, but it was muted, as if no one wanted to increase the volume"),("swooned","陶醉得晕过去","I took a sip and swooned."),("curtly","简短粗鲁地",{"s":"“Yes,” he said curtly, “it was me she heard","e":"it was me she heard"}),("obscure","含糊的，隐晦的","To be obscure, obviously."),("thwart","挫败，阻止",{"s":"tried to thwart her, only to meet his own demise","e":"only to meet his own demise"}),("snazzy","时髦的",{"s":"The sparkly sweater, the snazzy boots?","e":"the snazzy boots?"})]),
("⭐ 常用",[("dinner","晚餐","tell us what else you did today, once the police cleared you.”"),("soup","汤","I nearly choked on my soup."),("madly","疯狂地","PLACEHOLDER_V"),("punch","潘趣酒","cradling a decanter of the punch."),("again","再次","looking forward to seeing you again.”"),("tonight","今晚","He couldn’t wait to confer with you this evening.”")]),
]
vocab[2][1][2]=("hushed","使安静，制止",{"s":"It was in a state of disarray,” Pippa said. Helga hushed her.","e":"Helga hushed her."})
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {e} |")
parts.append("\n## 一句话总结\n晚餐上 guard 已撤、众人 muted 谈 alibi，Vanna 的吹嘘引出 Allie 的童年回望；Pippa 亮出 Gilbert 给 Xenia 的 missive 后 Xenia 反指 Dalton 的 let her burn 电话，Dalton 拒绝交代，章末停在他的沉默上。")
(book/"ch11 chapter 10.md").write_text("\n".join(parts))
print("written",len(blocks))
