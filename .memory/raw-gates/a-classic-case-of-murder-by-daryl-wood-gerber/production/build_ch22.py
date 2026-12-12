import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch22_chapter_21.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("The owner, Cherry, a garrulous woman in her sixties with a smile that could light up Times Square,",
 "She fanned her broad face dramatically.",
 "店主 Cherry 是六十余岁 garrulous woman，笑容可 light up Times Square，wag hand greeting 说要来 January mystery book club（in honor of Marigold 读 The Mysterious Affair at Styles），她爱 drawing-room murder 与 red herrings、迷 Poirot brain wit 说女人会 day and night 追他，并 fanned broad face。",
 "garrulous woman, smile that could light up Times Square, wagged a hand in greeting, January mystery book club, reading The Mysterious Affair at Styles, drawing-room murder, red herrings, Hercule Poirot, women chasing him day and night, fanned her broad face dramatically",
 "garrulous 的健谈词把店主写成话痨档案馆，light up Times Square 的浮夸随即把笑容写成招牌灯；fanned face 的扇风动作则把对 Poirot 的迷恋写成身体表演，书店老板的热情先于警情登场。",
 "Cherry 先记为健谈的情报源。她对 Poirot 的迷恋不是闲笔，后面她提供的监控细节会带着同样的热度。"),
("With no preamble, I said, “Could we see some surveillance footage?”",
 "Fresh eyes and all that.",
 "Allie 无 preamble 问能否看 surveillance footage，Cherry tilt head 问是否 working for police，Allie 脸热否认，Cherry chortle 说 just ribbing、不在乎谁看（caught on camera 即 public property），问是否 suspect alibi 相关；Allie 答 yes，Cherry 说 Detective Bates 同样问过，Allie 意识 police 已 follow 此线，weigh quit 后决定 stay put（fresh eyes）。",
 "no preamble, surveillance footage, working for the police now, cheeks warm, just ribbing you, public property, suspect’s alibi, Detective Bates said the same, followed this lead, quit, stay put, Fresh eyes",
 "no preamble 的直截把探访写成摊牌，public property 的物权词随即把监控录像写成无主之物；fresh eyes 的新眼比喻则把二人留下的理由写成视角而非权限，与 police 的先行形成互补。",
 "Bates 已查过先记。Allie 的 fresh eyes 是自我正当化：她靠的不是权力，是没被 Ozzie 的说辞污染的眼睛。"),
("We’ve got interior and exterior motion-activated cameras, front and back.",
 "you can see Oswald approach.” She paused the video.",
 "Cherry 说店内店外共四台 motion-activated cameras 前后齐全，system memory 约两周不 override；far right screen 分 frames 可回看 past action 不打断 current recording，周五约十点至三点，她 race forward 至 midnight 见 Oswald approach 时 pause。",
 "interior and exterior motion-activated cameras, front and back, total of four, enough memory, doesn’t override for about two weeks, divided into frames, view all the past action, without interrupting the current recording, Friday night, ten p.m., three a.m., raced the video forward, at midnight, Oswald approach, paused the video",
 "motion-activated 的触发词把摄像头写成有感知的守夜人，divided into frames 的分格随即把回放写成漫画分镜；without interrupting 的不打断则把历史与现在写成两条平行轨道，midnight 的暂停把 Ozzie 的到场钉在时间线上。",
 "监控参数先记：四台、两周、周五十点至三点。midnight 的 Oswald 是时间线上的第一个钉子。"),
("At least twice a month. Buys the same thing.",
 "out of business.”",
 "Cherry 说 Oswald 至少每月来两次、总买 Dewar White Label（moderately priced whiskey、tasty enough）；Allie 不喝 hard liquor 问是否很多，Cherry full-throated laugh 使 ample bosom shake，说有人一周买一两瓶、自己不 judge 否则 out of business。",
 "At least twice a month, Buys the same thing, White Label, moderately priced whiskey, Tasty enough, didn’t drink hard liquor, bottle or two a week, full-throated laugh, ample bosom shake, don’t judge, out of business",
 "Buys the same thing 的重复购买把 Oswald 写成固定客户，moderately priced 的中价定位随即把他的消费写成中产常规而非异常；don’t judge 的店规宣言则把 Cherry 的热心与商人的算盘缝在一起，情报是在不评判的面具下流出的。",
 "White Label 先记为 Oswald 的常购酒种。每月两次的频率，让他的 midnight 到场从偶然变成惯例。"),
("This is the front exterior camera.",
 "steal the novella.",
 "Cherry 指 front exterior camera：见 Oswald stop shy of door 前 pacing smoking 三分钟、appears talking up a storm 但无人同行未见 Bluetooth、无 sound 不知内容 looks heated；Tegan 猜或许在 convince himself，Allie 猜在 pep talk 给自己 steal novella 的 courage。",
 "front exterior camera, stop shy of the door, paces and smokes for three minutes, Take note, talking up a storm, no one with him, Bluetooth device, don’t know what he’s saying, looks heated, convince himself, pep talk, courage to steal the novella",
 "stop shy of the door 的却步把进店写成犹豫的门槛，talking up a storm 的暴风比喻随即把独白写成争吵的强度；pep talk 的自我打气词则把独白的内容猜向犯罪的决心，courage 一词把偷书写成需要勇气的动作。",
 "门前三分钟的独白先记。Allie 的 pep talk 解读是假说而非事实，后面 fedora 男的出现会给这段独白另一种解释。"),
("Cherry restarted the video.",
 "waiting for someone?",
 "Cherry 重启：Ozzie 在 receptacle 按灭 cigarette 入店，数分钟后 carrying paper bag 小瓶 scotch 出来又 lit cigarette，debate 方向后 turning left 向 Fair Exchange；wide view 见他停 pawn window 前（main lights off、display illuminated）peered in、check watch，Allie 猜 killing time 等人。",
 "restarted the video, extinguished his cigarette in a receptacle, stepped inside, few minutes later, exited carrying a paper bag, small bottle of scotch, lit up another cigarette, debated which way to go, turning left toward Fair Exchange, pause outside the pawn shop’s window, display window was illuminated, peered in, checked his watch, killing time, waiting for someone",
 "extinguished 与 lit up 的一灭一点把烟写成进店的分界线，display window was illuminated 的亮窗随即把 pawn shop 写成夜里唯一亮着的诱惑；killing time 的杀时间词则把 peering 从看货转成等人，watch 的核对把等待写成有期限的焦虑。",
 "买酒离店后转向 pawn shop 先记。他在亮窗前 peer 的对象，是理解他与下一位男子的会面的钥匙。"),
("Suddenly, a man in a broad-brimmed fedora festooned with a red feather materialized.",
 "marched past him.",
 "突然 broad-brimmed fedora 插 red feather 的男人 materialized，同 Ozzie 体型背对看不清脸；他说什么 Ozzie eyes narrowed、angrily finger 指他 bark response，男人 batted hand away、gave him a shove 并 march past。",
 "broad-brimmed fedora, red feather, materialized, same size as Ozzie, Same build, back turned, couldn’t make out his face, eyes narrowed, angrily aimed a finger, barked a response, batted Ozzie’s hand away, gave him a shove, marched past him",
 "materialized 的显形词把男子写成凭空出现，back turned 的背影随即把身份写成刻意回避；batted away 与 shove 的连击则把对话写成肢体的拒绝，march past 的离场把冲突写成单方面的碾过，他 systemic 的压迫感先于身份登场。",
 "Fedora 男先记三样：红羽帽、背影、推搡。他与 Ozzie 的肢体冲突，是 bloody face 的可能出处。"),
("Who could this guy be?",
 "Maybe he was drunk or verbally abusive.”",
 "她 pulled up photo 问 guy 是谁（Ozzie acted angry、若等人则不是他），Tegan spin phone reexamine 说他似 captivated 于 shop window、fedora guy startled him、或许 drunk 或 verbally abusive。",
 "acted angry, waiting to meet someone, captivated by something in the shop’s window, startled him, drunk or verbally abusive",
 "hold up 的撑住比喻把 alibi 写成一面摇摇欲坠的墙，exact science 的否定随即把时间线写成带误差的仪器；captivated 的被迷动作则把 Ozzie 的怒气从等待解释转成被惊吓的应激，startled 一词把 fedora 男写成惊吓源而非约见对象。",
 "Alibi 的时间窗先记：midnight 成立、两点不成立。这扇窗的开合，决定 Ozzie 是嫌疑人还是被推搡的酒客。"),
("Moving man, receiver, fence. One and the same.”",
 "inside scoop.”",
 "Wallis 说 police 应有 known moving men records（moving man receiver fence 一人），tuck tray jutted hip 猜 J.J. 知道但未必收赃物（legit guy 可能有 inside scoop）。",
 "Moving man, receiver, fence. One and the same, legit guy, inside scoop",
 "state’s evidence 的法律术语把父亲的出卖写成交易，down-low 的低调词随即把母亲的遮掩写成家族的静默协议；inside scoop 的内部消息词则把 J.J. 写成合法外衣下的情报节点，moving man 的搬运工名片把 fence 的行业伪装写实。",
 "Fedora 男被 Wallis 命名为 fence 先记。他的职业第一次被外人认出，Ozzie 与他的关系从偶遇推向交易。"),
("Simply because he needs money doesn’t make him a killer,” I said.",
 "lesson Zach ought to learn.",
 "她说 simply need money 不 make killer，转而 smile 向 Bates 求问题，Bates affable fire away（从未 cold，catch more flies with honey 的 motto 是 Zach 应学的课）。",
 "simply because he needs money doesn’t make him a killer, Fire away, always affable, catch more flies with honey, Zach ought to learn",
 "working overtime 的加班比喻把 Zach 的沉默写成舌头的劳作，side job 的兼职词随即把 Freddy 的勤奋写成脱罪的旁证；remained mute 的失语则把 Zach 的拒绝写成菜单后的盾牌，honey 的甜谕把 Bates 的亲和写成策略而非性格。",
 "Bates 的 honey 先记为与 Zach 的冷面互补。Allie 向他提问，是绕过菜单盾牌的侧翼进攻。"),
("Bates and Zach silently conferred with facial expressions.",
 "Before this friction started?”",
 "Bates 与 Zach silently conferred with facial expressions 后，Zach jutted hand 派 Brendan 找 server；Allie slips vacated chair 道歉 outburst，说 having feelings for detective frustrating，Zach 回 feelings for curious caterer（至少未叫 nosy），她问可否说 law office 前 intended 的事（before friction started），他 screwed up mouth 但未说 no。",
 "silently conferred with facial expressions, jutted a hand, find our server, slipped into his vacated chair, sorry for my outburst, feelings for a police detective, frustrating, feelings for a curious caterer, nosy, friction started",
 "silently conferred with facial expressions 的无声会议把警局的默契写成脸部电报，vacated chair 的空位随即把谈判桌写成可入座的缺口；friction started 的摩擦词把二人的别扭写成物理的发热，screwed up mouth 的撇嘴则把许可写成不情愿的默认。",
 "Allie 入座先记为半许可的状态。Zach 未叫她 nosy，是关系解冻的第一格冰。"),
("She was prowling around the inn and paying acute attention to the stepping stool in the parlor.",
 "confirming her alibi.",
 "Allie 说 Xenia prowling inn 并 acute attention stepping stool、interest bogus、midnight Zoom not visible 或无 solid alibi，她去 shop in Asheville；她解释 encounter assistant Udita 并 questioning 是否 impersonated boss on Zoom，加 learning whereabouts trying to conceive child 后 believed Xenia conducted call confirming her alibi。",
 "prowling around the inn, paying acute attention to the stepping stool in the parlor, interest seemed bogus, solid alibi, wasn’t visible on the midnight Zoom call, shop in Asheville, encounter with Xenia’s assistant, Udita, impersonated her boss on the Zoom call, trying to conceive a child, believed Xenia had conducted the call, confirming her alibi",
 "prowling 的潜行词把 Xenia 的出现写成兽类的巡视，acute attention 的敏锐随即把注意力写成雷达的锁定；bogus 的假货判定则把 stool 的借口写成赝品，impersonated 的冒充词把 Zoom 的面孔问题写成身份盗用，conceive 的生育细节则给不在场证明配上私密的日历。",
 "Xenia 的 stool 借口先记为 bogus。Udita 的 conceive 窗口被 Allie 接受为 alibi 的旁证，但 Tegan 的 cajole 质疑会在下一句被 Zach 点头。"),
("It doesn’t matter. It’s empty.",
 "came up empty.”",
 "Allie 说 compartment doesn't matter、it's empty，但 thief/killer 或 stashed book elsewhere 躲 police search、hubbub cooled 后 retrieve；问是否 inspect beneath furniture parlor、behind books freestanding bookcases、inside player piano 与 bench、wall safes，Zach 答 yes 并 dramatically sigh 说 even checked wall safes but came up empty。",
 "It doesn’t matter. It’s empty, stashed the book someplace else, police searched, hubbub about the theft and murder cooled down, retrieve it, inspect beneath all the furniture in the parlor, behind books on the freestanding bookcases, inside the player piano and the piano bench, wall safes, came up empty",
 "stashed 与 retrieve 的藏取动词把 novella 写成可延时提取的存款，hubbub cooled down 的热度词随即把 theft 的喧嚣写成会降温的天气；came up empty 的空手词则把 inn 的家具清单写成零余额的账户，wall safes 的保险箱被排除在最后一格。",
 "Stool 空、家具空、保险箱空先记三空。书的藏匿点不在 inn 的明面家具里，Allie 的 elsewhere 猜想指向 inn 之外。"),
("According to Wallis, this guy in the fedora interacting with Ozzie is a known moneyman, meaning—”",
 "Yes, sir.”",
 "Allie 说 according to Wallis fedora guy 是 known moneyman，Bates 接 meaning Ozzie might have handed off novella、geezer 自称 slacker 向 Zach 道歉，Zach 说 forget it；Allie broadly smile disarm 说 concerned citizen help 或是好事，Zach mouth quirk 说 perhaps 并 motion fingers 让 send image，她 yes sir。",
 "interacting with Ozzie, known moneyman, handed off the novella to him, slacker, Forget it, smiled broadly to disarm Zach, concerned citizen, mouth quirked up on one side, Perhaps, Send me the image, Yes, sir",
 "known moneyman 的熟面孔词把 fedora guy 写成业内常客，handed off 的交割动作随即把推搡写成赃物的过户；slacker 的自贬则把 Bates 的漏看写成可赎的失职，disarm 的缴械词把 Allie 的笑写成谈判的武器，quirked mouth 的半笑是 Zach 的最终让步。",
 "Handed off 先记为 Bates 的解读而非事实。它把 Ozzie 与 fence 的关系从冲突推向交易，待 J.J. 的 inside scoop 核对。"),
("In short order, I baked four dozen scones for Blessed Bean,",
 "was Pippa’s favorite flavor.",
 "她迅速 baked 四打 scones 给 Blessed Bean、两打 gingerbread cupcakes 配 cinnamon cream cheese frosting 给 Ragamuffin、三 loaves banana bread 给 Big Mama Diner、lemon chiffon cake 饰 sugared raspberries 与 green royal icing leaves 给 Pippa（light yet perfect holidays、lemon 是 Pippa favorite flavor，Helga message 告知）。",
 "four dozen scones for Blessed Bean, gingerbread cupcakes with cinnamon cream cheese frosting for Ragamuffin, three loaves of banana bread for Big Mama’s Diner, lemon chiffon cake, sugared raspberries, green royal icing leaves, Pippa’s favorite flavor",
 "took a run 的晨跑把周三写成恢复正常的节拍，catch on 的被抓包词随即把生日蛋糕写成不能自制的惊喜；sugared raspberries 的糖衣细节则把 Pippa 的蛋糕写成如珠宝的装饰清单，favorite flavor 的偏好词把订单从工作转成心意。",
 "周三的烘焙清单先记四单。雪停后的正常运转，与 inn 里 bloodcurdling shriek 的临界点形成静默的对位。"),
]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 21. Chapter 21\n\n## 本章导航\n")
out.append("- **一句话概括**：Allie 与 Tegan 去 Liquor Loft 看监控，发现 Ozzie 在 murder 夜买酒后与 fedora 红羽男推搡；Wallis 认出该男是 fence；Allie 在 Brewery 向 Zach 与 Bates 汇报 Ozzie 酗酒、Xenia stool 与 Zoom 疑点，Bates 承认漏看 handed off 一幕；次日 Allie 烘焙四单赶去 inn 时听见血腥尖叫。")
out.append("- **情感弧线位置**：从酒铺的轻快探访进入监控室的紧绷，在 Brewery 的汇报中转为与 Zach 的摩擦与和解，最后停在周三烘焙的日常与尖叫的突兀断裂。")
out.append("- **线索结构**：监控时间线（midnight 买酒、door 前独白、pawn 窗 peering、fedora 推搡）与 Wallis 的 fence 命名、Zach 的 inn 三空搜查（stool、家具、保险箱）并行，handed off 假说待 J.J. 核对。")
out.append("- **人物弧线**：Cherry 从健谈店主转为情报源，Wallis 从 server 转为关键证人，Bates 从 honey 亲和转为自认 slacker，Allie 从被请离者转为被默认入座的 concerned citizen。")
out.append("- **叙事手法**：监控回放的帧格叙事还原夜行路线，Brewery 桌边汇报完成信息交接，烘焙清单的日常节奏被尖叫切断。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("hidden gem","隐秘佳品",{"s":"felt more like a hidden gem than a place to grab a bottle.","e":"a hidden gem than a place to grab a bottle."}),("garrulous","健谈的",{"s":"a garrulous woman in her sixties","e":"a garrulous woman in her sixties"}),("preamble","开场白",{"s":"With no preamble, I said","e":"no preamble, I said"}),("public property","公共财产",{"s":"that makes it public property.","e":"public property."}),("red herrings","误导线索",{"s":"all the red herrings,” Cherry added.","e":"the red herrings,” Cherry added."}),("motion-activated","运动感应的",{"s":"interior and exterior motion-activated cameras","e":"motion-activated cameras"})]),
("⭐⭐ 进阶",[("override","覆盖（录像）",{"s":"it doesn’t override for about two weeks.","e":"override for about two weeks."}),("peered","窥看",{"s":"He peered in. To see what?","e":"He peered in. To see what?"}),("materialized","凭空出现",{"s":"red feather materialized.","e":"feather materialized."}),("bravado","虚张声势",{"s":"you need some bravado if you sell insurance","e":"some bravado if you sell insurance"}),("stellar","出色的",{"s":"She had a stellar memory.","e":"a stellar memory."}),("exact science","精确科学",{"s":"isn’t an exact science.”","e":"an exact science.”"})]),
("⭐ 常用",[("gem","宝石",{"s":"hidden gem","e":"hidden gem"}),("hand","手",{"s":"wagged a hand in greeting","e":"a hand in greeting"}),("camera","摄像头",{"s":"front exterior camera.","e":"exterior camera."}),("watch","手表",{"s":"He checked his watch.","e":"checked his watch."}),("image","图像",{"s":"Send me the image.”","e":"the image.”"}),("run","跑步",{"s":"so I took a run.","e":"took a run."})]),
]
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\nLiquor Loft 监控还原 Ozzie midnight 买酒、门前独白与 pawn 窗前与 fedora fence 的推搡，Wallis 认出 fence 身份；Brewery 里 Bates 承认漏看 handed off，Zach 默认 Allie 入座汇报 Xenia 与 stool 三空；次日烘焙四单后血腥尖叫打断日常。")
(book/"ch22 chapter 21.md").write_text("\n".join(parts))
print("written",len(blocks))
