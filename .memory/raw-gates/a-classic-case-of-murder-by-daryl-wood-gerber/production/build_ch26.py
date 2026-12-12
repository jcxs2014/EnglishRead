import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch26_chapter_25.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("Mrs. Grimshaw jerked to a stand, looking mighty guilty,",
 "could purchase this stool.”",
 "Grimshaw 猛地站起来，看起来 mighty guilty，Allie 也吓了一跳，暗想自己是否错了、她是否杀了 Ozzie 并藏了 suppressor，又立刻否定说不可能、图什么呢；她 casually 问你在做什么，Tegan accusatorially 在旁边附和 Yeah 并挤到她身边；Grimshaw 被二人的突然出现 stunned，手按喉咙说自己只是在想能否买下这张 stool。",
 "jerked to a stand, looking mighty guilty, jolted, Was I wrong, hidden the suppressor, No way. To what end, What are you doing, casually, accusatorially, drawing beside me, stunned by our arrival, pressed a hand to her throat, merely wondering if I could purchase this stool",
 "mighty guilty 的极度心虚把 Grimshaw 的站姿写成被抓包的供词，jolted 的惊跳随即把 Allie 的怀疑写成身体的弹射；pressed a hand to her throat 的按喉动作则把她的慌张写成呼吸受阻的自我安抚，purchase stool 的借口在喉结的滚动里显得单薄。",
 "Grimshaw 的心虚先记为被逮个正着的慌张。她 bending over stool 时的姿态，是 Allie 起疑的第一帧。"),
("It’s the perfect size for my library.”",
 "piano is a gem.”",
 "Grimshaw 说这张 stool 是她 library 的 perfect size，floor to ceiling 的书墙、moveable ladder 一个月前 bust 了还没修，这把会 fit the bill 且 much less apt to break，问 wherever did she find it；Tegan 说是 great-grandmother 给她的，Grimshaw 夸 mother good taste 并 adeptly changing subjects，说爱 sofas 的 fabric、piano 上的 metronome 是 gem。",
 "perfect size for my library, Floor to ceiling books, moveable ladder, busted a month ago, fit the bill, much less apt to break, Wherever did she find it, great-grandmother gave it to her, adeptly changing subjects, love the fabric on the sofas, metronome on the piano is a gem",
 "perfect size 的尺寸词把 stool 写成书房的量身定做，busted a month ago 的一个月前损坏随即把 ladder 的缺席写成时间注脚；adeptly changing subjects 的熟练转移则把夸奖写成逃离审问的润滑剂，metronome 的节拍器被夸成 gem，为 Allie 后面的 piano 探索埋下物证的坐标。",
 "Library 与 ladder 先记 Grimshaw 的购房借口。metronome 被夸为 gem，是本章后面 piano 上物证的第一次点名。"),
("Waiting for the right time, the thief returned to the scene of the crime",
 "think the thief was Yale.",
 "Allie 推 thief 等 right time 返回 crime scene，作为 failsafe 在 police 可能再次 rifle guests possessions 时，把 novella transfer 到不同地点而不是藏在 luggage 里，计划 checked out 后 clandestinely fetch；她断定 Yes he，并且 really did think thief was Yale。",
 "Waiting for the right time, returned to the scene of the crime, failsafe, rifle through the guests’ possessions, transferred the novella to a different location, hide it in their luggage, clandestinely fetch it, Yes, he, really did think the thief was Yale",
 "failsafe 的保险词把转移写成预备方案，clandestinely fetch 的秘密取回随即把 novella 写成可延时提取的赃物；Yes he 的男性断定则把 thief 写成单数的 Yale，pronoun 的落点成为推理的句号。",
 "转移假说先记两步：先藏 stool、再转他处。它解释了为何 police 搜查时 stool 为空、novella 却仍在 inn 里。"),
("Yale had overheard her talking to me and deposited the book back into the stepping stool’s compartment?",
 "peeked inside. Nothing. Empty.",
 "Allie 又推：当她问 Noeline stool 是否有 hidden compartment、Noeline searched 并说 empty 时，Yale 是否 overheard 二人谈话，又把书 deposited back 进 stool compartment；她 solicitously 向 Grimshaw stride 请她 move aside，对方照做后，她 lifted secret lid peeked inside，结果 Nothing Empty。",
 "overheard her talking to me, deposited the book back, stepping stool’s compartment, solicitously, striding toward her, please move aside, lifted what I now saw to be the secret lid, peeked inside. Nothing. Empty",
 "deposited back 的回存动作把 novella 写成银行的往返存款，secret lid 的秘密盖子随即把 stool 写成带机关的保险箱；Nothing Empty 的双空词则把机关写成空转的保险库，Allie 的希望在 lid 掀开的瞬间落空。",
 "Stool 回存假说先记被当场证伪：lid 开、内里空。它逼得 Allie 在 parlor 里寻找下一个 hiding place，也就是 piano。"),
("And you thought the word devotion might have been code because it rhymes with sleeping potion?",
 "That’s not what I thought.”",
 "Tegan 猜 Allie 以为 devotion 是 code，因为它 rhymes with sleeping potion，意思可能是她或 Yale 把 vial of pills 栽进了 Freddy 房；Allie staring 着她说 No、That’s not what I thought。",
 "thought the word devotion might have been code, rhymes with sleeping potion, planted the vial of pills in Freddy’s room, stared at her, That’s not what I thought",
 "rhymes with sleeping potion 的押韵词把 devotion 写成安眠药的谐音密码，planted the vial 的栽赃词随即把 Freddy 房里的药瓶写成被安放的道具；stared at her 的盯视则把 Allie 的否认写成对 Tegan 跑偏联想的纠正，code 的猜想被推翻却意外地指向了 key。",
 "Devotion code 先记为 Tegan 的押韵联想。它虽被否定，却把 Allie 的注意力从 stool 引向了 piano 的 keys。"),
("What if Yale stole the novella and by saying the word key,",
 "Bingo!",
 "Allie 猜 Yale 若偷了 novella，说 key 一词时是否 cheekily sharing 他的 hiding place——player piano 的 eighty-eight keys；她 hustled 到 archway 左右 glance、见 coast clear 后 pivot rush 到 piano，remove metronome 与 Dickens bust 放 piano bench，翻开 piano lid 往里 peer，喊 Bingo。",
 "stole the novella, saying the word key, cheekily sharing his hiding place, player piano with its eighty-eight keys, hustled to the archway, coast was clear, pivoted and rushed to the piano, removed the metronome and bust of Dickens, flipped open the piano’s lid, peered inside, Bingo",
 "cheekily sharing 的得意分享把 key 写成凶手对同谋的暗号，eighty-eight keys 的钢琴键数随即把 hiding place 写成可数清的藏匿格；flipped open lid 的掀盖动作则把 piano 写成棺材的开盖，Bingo 的中奖词是 Allie 发现 novella 时的第一声欢呼。",
 "Piano 先记为 key 暗号的兑现点。metronome 与 bust 被移开的动作，为后面的砸人场面留下了两件可用的武器。"),
("Red hair was sticking out of the novella’s pages.",
 "Was Kiki the thief and, thereby, the killer?",
 "Red hair 从 novella pages 里 sticking out；Allie 想起 Jenny 告诉过她与 Vanna，Kiki 因 lean diet suffering hair loss；她暗问自己是否 wrong about Yale、Kiki 是否 thief 从而 killer。",
 "Red hair was sticking out, novella’s pages, suffered hair loss as a result of her lean diet, Was I wrong about Yale, Was Kiki the thief and, thereby, the killer",
 "sticking out 的探出词把头发写成书页外露的标记，lean diet 的节食词随即把脱发写成可查的生理痕迹；thereby 的从而词则把 thief 与 killer 缝成因果链，Allie 的怀疑从 Yale 单向转向 Kiki 的双人模型。",
 "Red hair 先记为 novella 里的第二物证。它把 Kiki 从 alibi 的旁观者拉进 pages 内部，与 Yale 的 piano 藏书形成人、书的双重在场。"),
("Did she ever steal from the till?",
 "sends every dime she makes to her.",
 "Allie 问 Did she ever steal from the till；Jenny 反问 Why would you ask that，Allie 说 trying determine whether she pinched Dickens novella、Was she hard up for money；Jenny 回 facepalm emoji、Allie 问 What、Jenny 答 Yes——Kiki’s mother is struggling，Kiki sends every dime she makes to her。",
 "steal from the till, pinched the Dickens novella, hard up for money, facepalm emoji, Kiki’s mother is struggling, sends every dime she makes to her",
 "pinched 的小偷词把偷书写成顺手牵羊的轻量动作，hard up for money 的手头紧词随即把动机写成现金饥渴；facepalm emoji 的捂脸词则把 Jenny 的回答写成无奈的默认，every dime 的每一分钱把 Kiki 的汇款写成逐分逐厘的输血。",
 "Till 与汇款先记为 Kiki 的财务动机。Jenny 的 facepalm 是整段文字里最短的供词，却是最有分量的确认。"),
("Whoa! According to Yale, Kiki’s mother was wealthy.",
 "charged their vacation on a credit card?",
 "Allie 惊呼 Whoa：据 Yale 说 Kiki mother was wealthy，还 footed bill for their staycation，Kiki 也 intimated mother held purse strings；若 woman dire straits in，则 whole situation on different spin 会 put、They were all struggling to make ends meet？Had Yale and Kiki wanted novella hands on get to badly so believing it was their way out of debt for everyone、charged vacation on credit card their had they？",
 "According to Yale, Kiki’s mother was wealthy, footed the bill for their staycation, intimated her mother held the purse strings, dire straits, different spin on the situation, struggling to make ends meet, way out of debt for everyone, charged their vacation on a credit card",
 "footed the bill 的买单词把母亲写成金主，purse strings 的钱袋绳索随即把家庭财务写成被母亲攥着的绳；dire straits 的绝境词则把金主翻转为负债者，credit card 的刷卡词把 staycation 写成借来的假期，debt 的债务墙在 novella 的吸引力面前显形。",
 "Wealthy 与 dire straits 的翻转先记。Yale/Kiki 撒谎的范围从 alibi 扩到家境，novella 成为唯一的出路假说。"),
("What if Ozzie",
 "betrothed.",
 "Allie 推若 Ozzie 并非 last 下来、若 Yale trailing pack had retreated back upstairs toss telltale vial pills into Freddy trash can、若 Kiki lied order arrival deflect suspicion from Yale、若 she and he team as working been had（lovers for life、High school sweethearts、now betrothed）。",
 "hadn’t come down last, trailing the pack, retreated back upstairs, tossed the telltale vial of pills into Freddy’s trash can, lied about their order of arrival, deflect suspicion from Yale, working as a team, lovers for life, High school sweethearts, betrothed",
 "trailing the pack 的殿后词把 Yale 写成队伍尾随的掉头者，telltale vial 的告密瓶随即把栽赃写成可追溯的物证；deflect suspicion 的转移词则把 Kiki 的谎言写成护盾，sweethearts 的青梅竹马词把二人写成从校园就绑定的同盟。",
 "掉头栽赃的完整链先记：殿后、回楼、投瓶、谎报顺序。它与 ch24 的 U-turn 假说在同一条楼梯上闭环。"),
("What are you doing?” Kiki demanded.",
 "hot liquid landed wide.",
 "Kiki 追问你们在做什么，Allie 说发现了 novella 就是你们藏在这里的那本；Kiki 反问你到底在说什么，眉毛抬得高高的；Allie 说你的头发丝在 novella 里，你和 Yale 是在 tandem 里合作的，Kiki 说你疯了；Yale 大喊 Kiki 向右移，冲上前把茶杯里的东西向 Allie 泼去，好在热液体落偏了。",
 "What are you doing, demanded, found the novella, stashed in here, What the blazes are you talking about, eyebrows lifted, Strands of your hair are in the novella, worked in tandem, You’re crazy, move right, threw the contents of his teacup at me, hot liquid landed wide",
 "popped out 的脱口词把 Kiki 的惊吓写成条件反射，assessed the situation 的评估词随即把她的环视写成犯罪现场的快速清点；poised to capture pictures 的架势则把 Allie 写成持证的记录者，landed wide 的落空词把热茶写成 Yale 投掷失准的证据，lid ajar 的半开盖是她读懂局面的第一个信号。",
 "Kiki 的 Oh 先记为被抓包的生理反应。她环视的三样物证——lid、piano、相机——是她瞬间读懂被发现原因的清单。"),
("Stop right there, Kiki.” Tegan picked up the metronome and threatened to strike her with it.",
 "What’s going on?” Noeline demanded.",
 "Tegan 举 metronome 威胁 strike Kiki 并喊 Stop right there；Mrs Grimshaw shrieked；Noeline wielding utility knife hurried in，neck 上挂着 ribbon strips，Allie gathered 她一直在 office wrapping holiday gifts，Noeline demanded What's going on。",
 "Stop right there, Kiki, picked up the metronome, threatened to strike her with it, shrieked, hurried in wielding a utility knife, Strips of ribbon hung around her neck, wrapping holiday gifts, What’s going on, demanded",
 "threatened to strike 的威吓词把 metronome 从节拍器转成武器，wielding a utility knife 的持刀词随即把 Noeline 写成从 office 抄刀赶来的调度者；wrapping holiday gifts 的包装背景则把 ribbon 写成她刚离开的节日时钟，demanded 的质问在刀光里显得格外有执行力。",
 "Metronome 与 utility knife 先记为两件临时武器。Tegan 与 Noeline 的即兴武装，标记着 parlor 从藏书现场转为对峙现场。"),
("Kiki dodged Tegan and hurtled toward me.",
 "Both landed on their rumps.",
 "Kiki 躲开 Tegan 向 Allie 冲来，Yale 也冲了上来；Helga 像扔飞盘一样把托盘掷向 Kiki，正中她胸口；Vanna 从 Pippa 手里抢过 brownies 托盘把点心倒在地板上，挥着托盘像棒球棒一样打中 Yale 的肚子；Yale 向 pedestal 倒去撞上 Kiki，两人一起坐倒在地。",
 "dodged Tegan and hurtled toward me, flung the tray like a Frisbee, connecting with her chest, grabbed the platter of brownies, dumped the brownies onto the floor, swinging the platter like a baseball bat, smacked Yale in the gut, pitched toward the pedestal, slamming into Kiki, Both landed on their rumps",
 "hurtled toward me 的冲刺词把 Kiki 写成离弦的箭，Frisbee 的飞盘词随即把 Helga 的托盘写成回旋的暗器；baseball bat 的球棒词则把 brownies 铲子写成挥棒的姿势，Both landed on their rumps 的双双坐地把对峙写成闹剧的收尾，pedestal 的碰撞是物理的句号。",
 "Frisbee 与 baseball bat 先记为 Helga 与 Vanna 的即兴武器。两件开店用具的转用，标记着 parlor 冲突从言语升级为肢体的临界点。"),
("Yale and Kiki were in on the theft together,” I said to all concerned.",
 "that you are short on funds.”",
 "Allie 对 all concerned 说 Yale and Kiki were in on theft together（don't know which one stole novella who killed Gilbert and but covering each other for they've been）；她对 Yale 说 You bragged to J.J. at Fair Exchange about exhuming a treasure，You revealed to him that you are short on funds。",
 "in on the theft together, to all concerned, don’t know which one stole the novella, who killed Gilbert, covering for each other, bragged to J.J. at Fair Exchange, exhuming a treasure, short on funds",
 "in on the theft together 的合谋词把二人写成共犯的复合主语，covering for each other 的互相掩护随即把 alibi 写成对彼此的保释；exhuming a treasure 的掘宝词被 Allie 当面引用，把 J.J. 店里的 brag 写成法庭上的自供状，short on funds 的缺钱词是 motive 的最后一块拼图。",
 "合谋总述先记 Allie 的分工未决：谁偷、谁杀未定，互相掩护已定。bragged 原话被回引，Yale 的话成了他自己的证词。"),
("When Gilbert entered to fetch a cup of tea,” I continued,",
 "He didn’t dispute me.",
 "Allie 继续复盘：Gilbert 进来取一杯茶时 Kiki 到了，她看见 Yale 在做什么便立刻行动，抄起 Dickens 半身像把他砸了；Kiki 呜咽了一声；Allie 说 Yale 你拿走了 novella 并把它藏进 antique stool，Yale 没有反驳。",
 "entered to fetch a cup of tea, arrived, saw what you were up to, acted fast, grabbed the bust of Dickens and clobbered him with it, mewled, took the novella, hid it in the antique stool, didn’t dispute me",
 "fetch a cup of tea 的取茶动作把 Gilbert 的入场写成日常的碰撞，clobbered him with it 的重击词随即把 bust 写成意外的凶器；mewled 的呜咽词把 Kiki 的反应写成被点名的哽咽，didn't dispute 的沉默则把 Yale 的默认写成无声的认罪。",
 "Kiki clobber 先记为 Allie 的现场重演：取茶、目击、抄 bust。它把 Gilbert 的死从 Yale 的计划中分出一块归属 Kiki 的冲动。"),
("You have had it in for Freddy for years,",
 "He didn’t respond.",
 "Allie 说 Yale 多年来一直对 Freddy 有积怨，因为他拒绝帮他写 law school scholarships 的 essays；她又想起另一个细节：Yale 曾说自己本该当 Internet tech 而不是 process server，薪水会更好，Yale 没有反驳；她问你是否 clandestinely 给警方发了 email，让他们再次聚焦 Freddy 复杂的财务状况，Yale 没有回答。",
 "had it in for Freddy for years, refused to help you write essays for law school scholarships, Another detail came to mind, become an Internet tech instead of a process server, pay would’ve been better, didn’t refute me, clandestinely send an email to the police, focus on Freddy’s complicated financial situation, didn’t respond",
 "had it in for 的积怨词把 Yale 对 Freddy 的恨写成多年未消的旧账，refused to help write essays 的拒绝词随即把旧账的起因写成升学路上的小事；clandestinely send email 的秘密发信词则把栽赃写成匿名的第二重陷阱，didn't respond 的沉默是 Yale 的最后防线。",
 "Freddy 旧账先记 essays 拒绝这件小事。Allie 的 email 疑问被沉默挡回，evidence 的链条在此处留下一个未答的缺口。"),
("he surmised you had stolen the novella,",
 "arm around her.",
 "Ozzie 推断他偷了 novella，搜遍各处没找到仍约他见面并声称有 proof of your crime；Yale moaned；Allie 又看向 Kiki 问你有枪吗，她摇头但 rapid blinking 出卖了她；Allie 说你们其中一个刮掉了 serial number 并用那把枪杀了 Ozzie，到底是谁；Kiki slumped 到 sofa 上，Yale 精疲力竭地 nestled 在她身边，arm around her。",
 "had proof of your crime, own a gun, wagged her head, rapid blinking gave her away, scratched off the serial number, used that gun to kill Ozzie, slumped onto a sofa, depleted of fight, slung an arm around her",
 "low on cash 的低现金词把 Yale 的窘迫写成 ring 买不起的量化指标，wheedled out 的榨取词随即把 Ozzie 的套话写成无声的勒索前奏；rapid blinking 的快眨则把 Kiki 的摇头写成供词的反面，slumped onto sofa 的瘫坐与 nestled beside her 的依偎把二人的结尾写成从并肩作战到并肩瘫痪的姿态收束。",
 "Gun 的归属先记 Allie 的二选一问：one of you。Kiki 的 blinking 出卖了答案的方向，Yale 的 arm around her 是全场最后的结盟手势。"),
]
blocks=[b for b in blocks if not b[0].startswith(("It’s the perfect size", "Yale and Kiki were in on"))]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 25. Chapter 25\n\n## 本章导航\n")
out.append("- **一句话概括**：Allie 与 Tegan 夜访 inn 先查 gazebo 无果，进 parlor 撞见 Grimshaw 偷看 stool；顺着 devotion 与 key 的联想，她在 player piano 里发现 novella 与 Kiki 的红发，短信得知 Kiki 汇款给 struggling 的母亲；Kiki 与 Yale 到场对峙后投茶、砸 bust、飞盘托盘混战被制服，Allie 当众复盘 Yale 下药偷书、Kiki 抄 bust 杀 Gilbert、Yale 栽赃 Freddy 并持枪杀 Ozzie 的完整链条。")
out.append("- **情感弧线位置**：从 gazebo 空查的失望进入 parlor 撞见的紧张，在 piano 开盖的 Bingo 后转为揭穿的亢奋，最后沉入混战与复盘的硝烟。")
out.append("- **线索结构**：stool 空 lid、piano 藏书、红发、汇款供母四线汇流，devotion/key 的密码联想连接藏匿点，gun 购买记录与 serial 被刮成为待核对的物证线。")
out.append("- **人物弧线**：Grimshaw 从偷看 stool 的嫌疑人转为被排除的旁观者，Kiki 从 alibi 的证人转为 clobber 与投掷的共犯，Yale 从 gazebo 的读书人转为持枪设伏的凶手。")
out.append("- **叙事手法**：空查 gazebo 的失望切入 parlor 的视觉触发，piano 开盖的发现以 Bingo 收束前半，混战的闹剧外壳包裹 Allie 的完整复盘。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("peer beneath","窥看下方",{"s":"crouched, and peered beneath the chair on the left.","e":"peered beneath the chair on the left."}),("clanged","回响（脑中）",{"s":"The word exhume clanged inside my head.","e":"exhume clanged inside my head."}),("accusatorially","指责地",{"s":"Tegan said accusatorially,","e":"said accusatorially,"}),("mighty guilty","非常心虚",{"s":"looking mighty guilty,","e":"looking mighty guilty,"}),("solicitously","殷勤地",{"s":"said solicitously, striding toward her,","e":"said solicitously,"}),("rotated in a circle","原地转圈（思考）",{"s":"I rotated in a circle, thinking about the word devoted,","e":"rotated in a circle"})]),
("⭐⭐ 进阶",[("disentomb","开棺掘出",{"s":"Dig up. Unbury. Disentomb.","e":"Dig up. Unbury. Disentomb."}),("tiptoed","踮脚走",{"s":"I tiptoed to the archway.","e":"tiptoed to the archway."}),("sole occupant","唯一 ocupant",{"s":"Mrs. Grimshaw was the sole occupant.","e":"was the sole occupant."}),("accord? no","x",{"s":"x","e":"x"}),("failsafe","保险措施",{"s":"as a failsafe, in case","e":"a failsafe, in case"}),("hustled","匆忙赶去",{"s":"I hustled to the archway","e":"hustled to the archway"})]),
("⭐ 常用",[("nothing","什么也没有",{"s":"Nothing.”","e":"Nothing.”"}),("basement","地下室",{"s":"Is there a basement?”","e":"a basement?”"}),("stool","凳子",{"s":"could purchase this stool.”","e":"this stool.”"}),("gem","宝石（喻佳品）",{"s":"piano is a gem.”","e":"is a gem.”"}),("bingo","宾果（找到了）",{"s":"Bingo!","e":"Bingo!”"}),("hair","头发",{"s":"Red hair was sticking out","e":"Red hair was sticking out"})]),
]
vocab[1][1][3]=("accoutrements","配件（茶具）",{"s":"cups, and accoutrements were arranged","e":"accoutrements were arranged"})
vocab[1][1][3]=("accoutrements","配件（茶具）",{"s":"cups, and accoutrements were arranged","e":"accoutrements were arranged"})
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\nNight inn 先查 gazebo 空手，再在 parlor 撞见 Grimshaw 偷看 stool；Allie 顺 devotion/key 联想到 piano 开盖发现 novella 与红发，短信确认 Kiki 汇款供母后，Kiki/Yale 到场投茶混战被制服，Allie 当众复盘完整作案链。")
(book/"ch26 chapter 25.md").write_text("\n".join(parts))
print("written",len(blocks))
