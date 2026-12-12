import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch25_chapter_24.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("What is it about the stairs",
 "shivered audibly.",
 "Allie 一边走一边想楼梯到底哪里让她不安；Tegan 说要陪她步行回家（她自己没开车，住她西边两街区），Allie 说车是开来了但需要走路清醒头脑，朝北快步走，过了一家店后思路逐渐清晰，又 mutter 楼梯；Tegan 双臂环抱自己躯干冷得发抖并轻声问到底怎么回事。",
 "What is it about the stairs, walking home, clear my head, headed north, brisk pace, thoughts gelled, muttered again, wrapped her arms around her torso, shivered audibly",
 "clear my head 的清醒动词把散步写成思维的通风，gelled 的凝结比喻随即把模糊的念头写成逐渐成形的胶状物；wrapped arms around torso 的抱身动作则把寒冷从天气写到身体，楼梯的疑问在体温里被重复。",
 "楼梯之问先记从剧场门口一路走到 Fair Exchange 前。Allie 的思路是在走路里凝结的，脚步就是推理的标点。"),
("I think the last person had the best opportunity to make a U-turn,",
 "remember every detail of that morning?”",
 "Allie 推最后一个下楼的人最有机会掉头、做完 planted substance 的手脚、再回到人群里；如果能 pin down 那个人是谁，或许就能发现杀 Gilbert 的线索；她呻吟着拍大腿，说自己怎么能记得一整张烘焙订单却记不住那天早上的每个细节。",
 "last person had the best opportunity, U-turn, do the deed, return to the group, pin down, clue as to who killed Gilbert, moaned, smacked my thigh, picture an entire list of baked goods orders, remember every detail of that morning",
 "U-turn 的掉头词把嫌疑写成可逆的动作，pin down 的钉住词随即把身份写成待固定的靶心；smacked my thigh 的拍腿动作则把自责写成身体的惩罚，baked goods orders 的订单清单被用作记忆力的反证。",
 "最后一人的掉头机会先记为假说。它把 Freddy 房里 vial 的栽赃与 Gilbert 的死缝在同一条下楼序列里。"),
("First down the stairs came Xenia in a robe.",
 "The fence.”",
 "第一个下楼的是穿着长袍的 Xenia；随后是完全穿戴整齐的 Dalton，Allie 当时以为他按伦敦时间早醒；接着 Felicity 与 Freddy 都穿着睡衣出现；再下来的是 Kiki，她花了时间梳头发还把长袍披在睡裙外面；Tegan 打响指问 Allie 在不在，Allie 睁开眼说在，被问去了哪里、是否走神时，她已停在 Fair Exchange 前，意识到自己刚才想的是 fence。",
 "First down the stairs came Xenia in a robe, fully clothed, London time, awoke early, both in pajamas, taken the time to brush her hair, robe over her negligee, snapped her fingers, yoo-hoo, zoned out, in front of Fair Exchange, The fence",
 "fully clothed 的全副武装与 pajamas 的睡衣状态形成下楼速度的对照，brush her hair 的梳头动作随即把 Kiki 的晚到写成有意讲究；snapped fingers 的响指把走神的 Allie 拉回现实，Fair Exchange 前的停步则把 fence 一词从潜意识推到台面。",
 "下楼顺序先记五人：Xenia、Dalton、Felicity/Freddy 并列、Kiki 最后。顺序的尾巴 Kiki，正是掉头假说的落点。"),
("At the Brewery, Zach said I was pushing the envelope when I asked him about the moneyman—the fence—who might or might not have purchased the stolen novella.",
 "elf tossed down the chimney?”",
 "Allie 说在 Brewery 时 Zach 曾说她 pushing the envelope，因为她问了 moneyman——也就是 fence——是否可能买下 stolen novella；她敲着下巴试图分辨这句话为何浮现，emvelope 一词闪过后她 jerked head upright 喊出 Letter；Tegan 说她吓到自己了，追问 heck 到底在说什么，是不是 elf 扔下烟囱的 Dear Santa letter。",
 "pushing the envelope, moneyman—the fence—, purchased the stolen novella, tapped my chin, discern why that phrase had come to me, jerked my head upright, Letter, scaring me, Dear Santa, elf tossed down the chimney",
 "tapped my chin 的敲下巴把思考写成身体的节拍器，jerked head upright 的猛抬头随即把 Letter 从潜水里拽出水面；Dear Santa letter 的红鲱鱼则把真正的 letter 假说藏在玩笑里，elf 烧信的画面与 novella letter 的假说在同一词上重叠。",
 "Envelope 到 Letter 的联想先记为 Allie 的词根跳跃。它不是证据，是她脑中把信封与信件接线的瞬间。"),
("No. The word letter.",
 "Impulsively, I went inside.",
 "Allie 说不是那封信，而是 letter 这个词本身；她提醒 Dalton 曾说 Let her burn，被追问时承认他相信 Dickens 有一封personal letter 存在且没有被烧，那封 letter、那份 document 被 secreted 在 novella 里面；Tegan 用安抚的语气说 Okay，还有别的吗，Allie 答 No dang it；pawn shop 的灯亮着，Allie impulsively 走进去。",
 "The word letter, Let her burn, believed one of Dickens’s personal letters existed, hadn’t been burned, secreted in the novella, appeasing, Impulsively, I went inside",
 "secreted 的藏匿动词把 letter 写成 novella 里的暗格宝物，appeasing 的安抚语气随即把 Tegan 的配合写成哄孩子的耐心；Impulsively 的冲动词则把进店写成未经计划的身体先行，灯亮着的 pawn shop 成为推理的下一个站点。",
 "Letter 藏 novella 的假说先记 Dalton 的承认。它是 Allie 进 pawn shop 的真正门票，而不是买东西的借口。"),
("I want to talk to J.J. about the night of the murder when Ozzie was standing outside the shop’s display window.”",
 "Hi, J.J.,” I said as I approached the counter.",
 "Allie 说想跟 J.J. 谈 murder 那晚 Ozzie 站在店橱窗外的事；店当时关门，但 J.J. 或许知道 Ozzie 与 fence 争论了什么，哪怕 Wallis 说过他 honorable、不跟 moneymen 打交道；她走到 counter 前打招呼。此前她已在脑中排练了 J.J. 的外貌（秃头、络腮胡、挂链眼镜、loupe 等）并被 Tegan 在耳边问现在做什么。",
 "talk to J.J. about the night of the murder, standing outside the shop’s display window, shop was closed, clue what Ozzie and the fence argued about, honorable, didn’t deal with moneymen, Hi, J.J., approached the counter",
 "clue what argued about 的线索词把谈话目的写成争论内容的打捞，honorable 的正派词随即把 J.J. 写成不与 fence 交易的例外；approached the counter 的靠近动作则把 Allie 从街边的围观者写成柜台前的询问者，橱窗的玻璃成为她与夜晚之间的薄膜。",
 "J.J. 的 honorable 先记为 Wallis 的担保。Allie 问他不是买赃，而是问争论内容，这个角度绕过了他的立场。"),
("Actually, I came to ask a question,” I replied.",
 "So Detective Bates tells me.”",
 "Allie 说其实是来问一个问题：名叫 Ozzie Crockett 的男人上周五午夜左右在店外停留， seemed fixated 于橱窗里的东西；J.J. 答 So Detective Bates tells me。此前她已评估柜中 rings chains pendants earrings（有的便宜、有的可能卖好价）并应了他的买不买问询、夜猫子与 hot date 的玩笑。",
 "came to ask a question, guy named Ozzie Crockett, last Friday night around midnight, fixated on what was in the window, Detective Bates tells me",
 "fixated on 的凝视词把 Ozzie 的停留写成着魔的锁定，around midnight 的午夜时刻随即把他与 Gilbert 死亡的夜晚对齐；Detective Bates 的转述则把警方线与 Allie 线在 pawn shop 门口接通，Bates 已先行一步。",
 "Bates 已问过先记。Allie 的问题与 Bates 的问题重叠，说明橱窗这一站是警方与私探的共同路线。"),
("Camera broke. It’s on the to-do list,",
 "feel I accomplished something without doing a thing.” He chuckled.",
 "J.J. 说 camera broke、已在待办清单上，但他也知道待办清单如何变成不做清单；他说自己列一张、盯着看， somehow 就感觉完成了些什么却什么也没做，并 chuckled。此前 Allie 已问 surveillance footage（希望看到 Ozzie 的脸与他 zeroed in 的东西）、J.J. 已 alas no such luck lắc头。",
 "Camera broke, to-do list, become to-don’t lists, stare at it, accomplished something without doing a thing, chuckled",
 "to-do list 的待办词被 to-don't list 的反转词拆穿，stare at it 的盯看动作随即把计划写成自我感动的仪式；chuckled 的轻笑则把破损的摄像头写成店主的自嘲，监控的缺席成为本章的第一个空洞。",
 "Camera broke 先记为监控证据的缺口。Allie 想看的 Ozzie 脸，只能靠 Liquor Loft 的录像与 J.J. 的记述拼凑。"),
("For the record, I don’t work with fences.” J.J. tattooed the counter with his thumbs.",
 "who isn’t?”",
 "J.J. 在柜台上以拇指 tattooed 并声明事项：他不与 fences 打交道，这是 legit establishment，父亲不会允许别的（rest his soul、devotee of truth and fair exchange、hence shop name）；他问 Ozzie 死了是真的吗，Tegan 答 Yes Murdered，他 clicked tongue 说 Shame、不是 bad guy、quirky 但谁不是呢。",
 "For the record, don’t work with fences, tattooed the counter with his thumbs, legit establishment, wouldn’t have had it any other way, devotee of the truth and a fair exchange, clicked his tongue, wasn’t a bad guy, Quirky, but who isn’t",
 "tattooed the counter with his thumbs 的拇指纹章把声明写成盖章动作，devotee of the truth 的真理信徒词随即把父亲的遗训写成店铺的宪法；clicked his tongue 的咂舌则把 Ozzie 的死写成惋惜的声响，quirky 一词把他的怪异写成普遍人性。",
 "J.J. 的 legit 先记父亲的 fair exchange 遗训。他的声明为后面的 Yale 故事提供了可信度——他不是 fence，就不会编造买家的故事来套近乎。"),
("I’ve sold a few weapons that size in the past year.”",
 "tell you.”",
 "J.J. 说过去一年卖过几把此尺寸的枪；J.J. 答 Nope；Allie 继而问橱窗里那阵列是否有人近期买过大小如 turquoise Ruger 的小手枪、serial number 是否被刮掉，J.J. 说过去一年卖过几把此尺寸的、没有刮号的（that’s not kosher、有人事后刮号他就无法告诉）。",
 "serial number scratched off, None with the SN scratched off, That’s not kosher, eliminated the serial number afterward",
 "suppressor 的消音器词紧跟 gun 出现，把武器写成套装的购买意向；not kosher 的犹太洁食词被借用来表示不合规，随即把刮号写成店铺的红线；couldn't tell you 的无知声明则把 serial 的去向推给买家事后行为，为 Yale 的 shaved serial 留了缝隙。",
 "Gun 与 suppressor 的来源先记：J.J. 没卖刮号枪。Yale 若用枪，枪必须来自别处或事后处理。"),
("When I handed him his purchase, he got this gleam in his eyes and said he was coming into money soon,",
 "everyone would read ’em and weep.”",
 "J.J. 说把 purchase 交给他时 Yale 眼中 gleam 一闪，说他 coming into money soon，有钱到手就会回来买 bigger better ring（hot little hands 里的钱）；Allie 问什么 kind of dollar signs（maybe inheritance？），他 guffawed 说 super-duper、secret treasure，exhumed 并 sold 时 everyone would read ’em and weep。此前二人已谈 Ozzie 周一 dusk 左右来店、朋友 Yale something 推荐他来看看 stock（Yale 为 girlfriend 买过 ring）、Yale 在求婚前已来过店、word of mouth 做生意最好、Ozzie 买 fourteen carat gold mariner chain（steal 价格、J.J. 对每位顾客都这么说）、聊起 buddy Yale Kildare（good-looking dude quite joker、How so 时 J.J. chuckled slyly 说他拿 coin purse 用 dimes quarters 付 ring 钱、claimed low on finances break into piggy bank、angle 是让他 cut price、他没 cut 并 winked）。",
 "handed him his purchase, gleam in his eyes, coming into money soon, bigger and better ring, hot little hands, dollar signs, inheritance, super-duper, secret treasure, exhumed, would read ’em and weep",
 "gleam in his eyes 的眼神闪光把 Yale 的得意写成可视的贪婪，hot little hands 的烫手词随即把未来的钱写成已在掌心的热度；exhumed 的掘出词把 secret treasure 写成埋在地里的待挖之物，read ’em and weep 的哭读双关则把 treasure 从金饰换成书本，novella 的身影浮出水面。",
 "Yale 的 secret treasure 先记原话：exhume、sell、read ’em and weep。Allie 的下一步推理将把 treasure 译成 novella 与 letter。"),
("Did you tell Ozzie about the exchange?”",
 "niggled at the edges of my brain.",
 "placeholder", "x", "x", "x"),
("Bluffing, he phoned Yale and warned him that he had proof Yale had stolen the novella and killed Gilbert",
 "to the gazebo with a book.",
 "Allie 推理 Ozzie 在 bluffing：他打电话给 Yale 警告说有 proof Yale 偷了 novella 并杀了 Gilbert，若不 split proceeds from the sale 就 turn him in to police；Yale 同意 meet 但 armed 前来，杀 Ozzie 后 realizing 需要 foolproof alibi，rushes to gazebo with a book。此前她已想 Ozzie 必 realize what had gone down、race back inn search novella、rummaging Yale room、inspect property looking flower beds disturbed、empty 时 devised blackmail plan。",
 "Bluffing, phoned Yale, warned him that he had proof, stolen the novella and killed Gilbert, split the proceeds from the sale, turn him in to the police, agreed to meet him, came to the meeting armed, needed a foolproof alibi, rushed to the gazebo with a book",
 "Bluffing 的虚张声势词把 Ozzie 的电话写成没有底牌的诈唬，foolproof alibi 的万无一失词随即把 Yale 的 gazebo 读书写成精心布置的舞台道具；split the proceeds 的分赃词则把 blackmail 写成合伙生意，book 的道具属性在本章结尾完成闭环。",
 "Blackmail 假说先记 Allie 的完整剧本：诈唬、约见、持枪、gazebo 造不在场。剧本的每一环都待 J.J. 与警方的后续核对。"),
("did Yale buy a gun from you?” I asked.",
 "Then he lay in wait.",
 "Allie 问 Yale 是否从 J.J. 买过 gun，J.J. 答 Nah；Allie 暗想或许作为 process server 的 Yale 本就拥有 gun、见 Ozzie 前 shaved off serial number，并 fitted gun with silencer（as I’d surmised）；若真如此 suppressor 如今在哪里？在 belongings 里？在身上？藏在 gazebo 里？她试着 picture showdown：知道 fiancée 在 work 不会 interfere，他告诉 Ozzie 在 parlor 见面，然后 lay in wait。",
 "buy a gun from you, owned one, process server, shaved off the serial number, fitted the gun with a silencer, where was the suppressor now, In his belongings, On his person, hide it in the gazebo, picture the showdown, fiancée was at work, wouldn’t interfere, meet him in the parlor, lay in wait",
 "shaved off the serial number 的剃除词把枪的身份写成被刮胡子的伪装，silencer 与 suppressor 的同义词轮换随即把消音器写成两种称呼的同一物件；lay in wait 的埋伏词则把 parlor 写成猎场的设伏点，fiancée at work 的缺席成为设伏的前提条件。",
 "Yale 持枪的可能先记来源三选：自带、事后刮号、gazebo 藏 suppressor。J.J. 的 Nah 只排除了一种来源。"),
("Hey, you gals want to buy something?” J.J. asked.",
 "to revisit the crime scene.”",
 "J.J. 问两个姑娘想买点什么（another Celtic knot？A bust of Will Shakespeare？）；Allie 说 not today、got to go、see you soon，grabbed Tegan elbow steered her outside；Tegan 问 Where are we going，Allie 答 To the Amber Lantern，Tegan groused Could you be more cryptic，Allie 说 We need to revisit the crime scene。",
 "want to buy something, Celtic knot perhaps, bust of Will Shakespeare, Not today, steered her outside, Where are we going, Amber Lantern, more cryptic, revisit the crime scene",
 "steered her outside 的引出动作把 Tegan 写成被拖离柜台的伙伴，more cryptic 的难解词随即把 Allie 的目的地写成谜语；revisit the crime scene 的重访词则把 Amber Lantern 写成待重新勘查的现场，剧场的 stairs 灵光在此落地为行动。",
 "重返 inn 先记为本章的收束动作。Allie 的 cryptic 是推理速度的伪装，她的脚步已先于解释抵达现场。"),
]
blocks[11]=("Did you tell Ozzie about the exchange?”",
 "started humming with possibilities.",
 "Allie calmly 问 J.J. 是否把这段 exchange 告诉 Ozzie；J.J. 说 sure did 并说 Ozzie played along as he relayed story（一问一答：secret treasure？Yeah；need exhume it？Yeah；telling truth think do you？）；J.J. thwacked counter 大笑，说 Nah——lots people think they've discovered fortune，但 when I appraise it most times worth bupkes，并 slap counter second time 说 Bupkes! What a word，says it all doesn't it；Allie 的 mind started humming with possibilities。",
 "tell Ozzie about the exchange, played along, relayed the story, secret treasure, needed to exhume it, telling the truth, thwacked the counter, discovered a fortune, appraise it, worth bupkes, slapped the counter a second time, humming with possibilities",
 "played along 的配合词把 Ozzie 写成顺着 Yale 故事往下演的听众，bupkes 的一文不值词随即把 secret treasure 写成空头支票的反讽；thwacked 与 slapped 的连拍柜台动作则把 J.J. 的笑写成肢体的节拍，humming 的嗡鸣词把 Allie 的推理写成刚启动的引擎。",
 "Bupkes 先记为 J.J. 对 treasure 的估价。它与 Yale 的 super-duper 形成估值落差，Ozzie 的 blackmail 是否基于误估，成为下一章的核查点。")
blocks=[b for b in blocks if b[2]!="placeholder"]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 24. Chapter 24\n\n## 本章导航\n")
out.append("- **一句话概括**：Allie 从剧场出来反复想 stairs，复盘 Gilbert 死那晨的下楼顺序并疑最后一人有掉头栽赃 Freddy 的机会；她与 Tegan 进 Fair Exchange 问 J.J.，得知 Yale 曾吹 secret treasure 要 exhume 卖出读哭众人，J.J. 把故事转述给 Ozzie 后，Allie 推 Ozzie blackmail Yale 并被反杀的完整剧本，决定重返 inn 勘查 gazebo。")
out.append("- **情感弧线位置**：从剧场散场的寒意进入走路清醒的推理焦灼，在 pawn shop 的柜台前转为紧绷问询，最后在 blackmail 剧本的成形中收束为重返现场的决意。")
out.append("- **线索结构**：下楼顺序的掉头假说、Yale 的 secret treasure 原话、Ozzie 的 blackmail 电话与 Yale 的 gazebo alibi 三线汇流，gun/suppressor 来源成为待核查的物证线。")
out.append("- **人物弧线**：Allie 从走神者转为推理的引擎，Tegan 从陪走者转为被拖入伙的记录者，J.J. 从夜猫子店主转为关键证人，Yale 在缺席中被 Allie 立成完整的嫌疑人剧本。")
out.append("- **叙事手法**：步行复盘的意识流切到 pawn shop 的柜台问答，J.J. 的转述嵌套成故事里的故事，Allie 的剧本在脑中成形后以重返现场的动作收束。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("gelled","成形（思路）",{"s":"my thoughts gelled.","e":"thoughts gelled."}),("sieve","筛子（喻记性差）",{"s":"memory like a sieve.”","e":"like a sieve.”"}),("zoned out","走神",{"s":"You zoned out.”","e":"zoned out.”"}),("loupe","放大镜",{"s":"squinted through a loupe positioned","e":"through a loupe positioned"}),("fixated","着迷地盯着",{"s":"seemed fixated on what was in the window.","e":"fixated on what was in the window."}),("bupkes","一文不值",{"s":"most times it’s worth bupkes.’”","e":"worth bupkes.’”"})]),
("⭐⭐ 进阶",[("brisk pace","快步",{"s":"headed north at a brisk pace.","e":"at a brisk pace."}),("U-turn","掉头",{"s":"best opportunity to make a U-turn,","e":"opportunity to make a U-turn,"}),("appeasing","安抚的",{"s":"She said the word like she was appeasing me.","e":"like she was appeasing me."}),("impulsively","冲动地",{"s":"Impulsively, I went inside.","e":"Impulsively, I went inside."}),("chuckled","轻笑",{"s":"He chuckled.","e":"He chuckled."}),("gleam","闪光（眼中）",{"s":"he got this gleam in his eyes","e":"gleam in his eyes"})]),
("⭐ 常用",[("stairs","楼梯",{"s":"The stairs,” I muttered again.","e":"The stairs,” I muttered"}),("fence","围栏（转指 fence）",{"s":"“The fence.”","e":"The fence.”"}),("letter","信",{"s":"“Letter!” I cried.","e":"Letter!” I cried."}),("shop","商店",{"s":"outside your shop last Friday night","e":"your shop last Friday night"}),("gun","枪",{"s":"purchase a gun and a suppressor","e":"a gun and a suppressor"}),("scene","现场",{"s":"to revisit the crime scene.”","e":"the crime scene.”"})]),
]
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\nAllie 步行复盘下楼顺序疑最后一人掉头栽赃，进 pawn shop 从 J.J. 口中得到 Yale 的 secret treasure 原话与 Ozzie 的跟风反应，推出 Ozzie blackmail Yale 被持枪反杀、gazebo 造 alibi 的完整剧本，拉 Tegan 重返 inn 勘查。")
(book/"ch25 chapter 24.md").write_text("\n".join(parts))
print("written",len(blocks))
