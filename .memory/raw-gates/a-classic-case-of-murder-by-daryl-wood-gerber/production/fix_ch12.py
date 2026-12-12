import pathlib
p = pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch12.py")
t = p.read_text()
reps = [
# block1 start
("Moving into the living room, I pulled my cell phone from my pocket.", "I mustered some courage and texted him"),
# block2 start is already cabin; cn trim parents intro
("Allie 的家是向父母租的、她爱叫 cabin，在 cul-de-sac 尽头、离镇中心约一英里，有 skylights 引自然光、stone fireplace 与小而全能的 state-of-the-art kitchen；父母买下时已 furnished shabby chic 家具与 eclectic art，她加了 rocking chair 并以玩笑挂上书语如买书不能买幸福却能买书，她喜欢被 inspired。",
 "Allie 的家是向父母租的 cabin，在 cul-de-sac 尽头、离镇中心约一英里，有 skylights 引自然光、stone fireplace 与小而全能的 state-of-the-art kitchen；父母买下时已 furnished shabby chic 家具，她加了 rocking chair 并以玩笑挂上书语，她喜欢被 inspired。"),
# block3 Sunday start later
("Bright and early Sunday morning, while I was slipping a batch of gingerbread men into the oven,", "Sheepishly, she worked her lower lip between her teeth."),
# block4 councilman start later, remove day trader from cn/kw handled below
("“So tell me about Councilman Stevenson.”", "Is he the boy who’s a man?"),
# block7 cheesecake start later
("I set aside the cheesecake mixture.", "I wakened the computer and typed a command in the search engine."),
# block8 family start later
("I scrolled down the page, then gave her the rundown.", "Gilbert was married, but his wife passed away five years ago."),
# block10 grid start later
("I launched a new Word document and created columns.", "Freddy is the main suspect because the police found a vial of diazepam in his room"),
# block11 Yale start: square-jawed intro is in cn, anchor start later
("She eyed the document on the computer screen. “Yale Kildare was the square-jawed one next to the redhead at last night’s dinner?”", "Yes. He works as a process server."),
# block12 Ozzie start later
("“Then there’s Oswald, who goes by Ozzie—”", "I’d say jealousy."),
# block13 lender end trim
("caught in the act by Mr. Quackenbush?”", "embarrass the old coot,"),
# tigress kw inside -> within
("sugar and spice, everything nice, tigress lies within, outside, inside", "sugar and spice, everything nice, tigress lies within, outside"),
# cookies vocab example
('("cookies","曲奇","the gingerbread men are for Big Mama’s Diner.")', '("cookies","曲奇","Four dozen double-thick chocolate pecan cookies for Jukebox Joint.")'),
]
for a,b in reps:
    if a not in t: print("MISS", a[:60])
    t = t.replace(a,b,1)
# block3 cn: remove parka/oven intro clause
t = t.replace("周日一早 Allie 把 gingerbread men 送进 oven 时门铃响，Vanna 穿 down parka、leggings、Uggs bundled 站在门外；她 stamp feet 甩雪，进来帮忙 baking 与 deliveries，sheepishly 道歉晚餐发言 rude、说 enjoy partnering，承认抢 mother 的 questioning 是 beyond selfish、是出于 protective exhausted 的母亲；Allie 心想 therapy 做了月余、或许起效了。",
 "Vanna sheepishly 道歉晚餐发言 rude、说 enjoy partnering，承认抢 mother 的 questioning 是 beyond selfish、是出于 protective exhausted 的母亲；Allie 心想 therapy 做了月余、或许起效了。")
t = t.replace("batch of gingerbread men, doorbell chimed, bundled in a down parka, stamped her feet, sheepishly,", "sheepishly,")
# block4 cn/kw day trader removal
t = t.replace("；Vanna 补充他不当 council 时是 day trader、做得不错。", "。")
t = t.replace(", day trader", "")
# block7 cn cheesecake intro
t = t.replace("Allie 放下 cheesecake mixture（打算 whip egg whites 再 fold 进 batter），waken computer 在 search engine 输入命令，跳出 Wikipedia 页：", "Allie waken computer 在 search engine 输入命令，跳出 Wikipedia 页：")
t = t.replace("set aside, whip egg whites, fold them into the batter, search engine,", "search engine,")
# block8 cn/kw scrolled removal
t = t.replace("Allie scroll 后 rundown：", "Allie rundown：")
t = t.replace("scrolled down the page, rundown,", "rundown,")
# block10 cn/kw trim columns intro
t = t.replace("Allie 开新 Word 建 columns，列 inn guests：Yale & Kiki、Ozzie、Freddy & Felicity、Xenia、Dalton，排除 Noeline、Helga 与 Pippa（她熟 Noeline、Helga 且确信 Helga 会 vouch Pippa），加上 Safety First guard Mr. Smith；Vanna 说他不可能 guilty、爱吃 petits fours、 motive 何在，Allie 答 financial gain 并录入各人 alibis、不 weigh 真伪；Freddy 因 vial 与 debt 成 main suspect，但 Allie believe 他 innocent。",
 "Freddy 因 vial 与 debt 成 main suspect，但 Allie believe 他 innocent；录入各人 alibis 时不 weigh 真伪。")
t = t.replace("launched a new Word document, columns, ruled out, vouch for, main suspect,", "main suspect,")
# block11 cn square-jawed intro
t = t.replace("Allie 说 Yale 是 process server、大概收入 decent 但是否 overextended 不知，他与 Freddy 有 beef：老友却没帮他 scholarship 上 law school；", "Allie 说 Yale 是 process server、大概收入 decent 但是否 overextended 不知，他与 Freddy 有 beef：老友却没帮他 scholarship 上 law school；")
# block12 cn boor intro removal: replace cn start
t = t.replace("Allie 列 Ozzie：Vanna 说 he was a boor to Freddy，Allie 应是，并说 I'd say jealousy、也许与 parents 有关、不确定，他想当 uncle 的 favorite nephew，不排除把 pills 藏 Freddy 房去 frame 他——这正是 Freddy 暗示过的；Vanna 问他是否偷 novella 以后再 turn up 当 hero，wiggling head 说 to get in his uncle's good graces，Allie 应 good thought 并把 motive 加入 Ozzie 列。",
 "Allie 说 I'd say jealousy、也许与 parents 有关、不确定，他想当 uncle 的 favorite nephew，不排除把 pills 藏 Freddy 房去 frame 他；Vanna 问他是否偷 novella 以后再 turn up 当 hero，wiggling head 说 to get in his uncle's good graces，Allie 应 good thought 并加入 Ozzie 列。")
t = t.replace("boor, jealousy,", "jealousy,")
# block13 lender cn caught clause removal
t = t.replace("borrower 可能 lash out 偷 novella 来 embarrass 老家伙，却被 Mr. Quackenbush caught in the act。", "borrower 可能 lash out 偷 novella 来 embarrass 老家伙。")
t = t.replace(", caught in the act", "")
# block1 cn Zach intro: remove first sentence part before mustered
t = t.replace("Allie 进 living room 掏手机：Zach 没打没发，她知道他不想要她的 two cents 却 mustered courage 发去折页观察，", "Allie mustered courage 发去折页观察，")
p.write_text(t)
print("done")
