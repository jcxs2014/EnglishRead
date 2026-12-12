import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch27_chapter_26.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("reached the end of the book.",
 "written in 1843.",
 "配合主持人推进，Zach 翻到书的末尾时说 Oho 并问这是什么；他从 cover 与 final page 之间抽出 envelope，把书放下取出里面的 sheet of paper，读完后把纸转向 Allie；Allie 看过后 mouth fell open——那是 Charles Dickens 于 1843 年写给 Erwin Scroggie 的一封信。",
 "reached the end of the book, envelope tucked between the cover and final page, set the book aside, withdrew a sheet of paper, rotated the paper in my direction, mouth fell open, letter from Charles Dickens to Erwin Scroggie written in 1843",
 "tucked between the cover and final page 的夹藏位置把信写成 novella 的暗格藏品，mouth fell open 的合不拢嘴随即把 Allie 的震惊写成生理的失态；1843 年的落款年份则把这封信钉在《圣诞颂歌》出版前一年，letter 的价值在日期里现形。",
 "Envelope 先记为 novella 的第三层藏匿：先 stool、再 piano、信藏在书末。它解释了保额为何远超 novella 本身的价值。"),
("The tale concerns a man once hardened of heart",
 "sharp, memorable, and decisive.",
 "Dickens 说这部作品讲一个 once hardened of heart 的男人，最终认识 empathy 与 compassion 的 blessing；为这个 memorable character 寻找名字时，他 quite unbidden 回到 Scroggie 的姓氏上——sharp、memorable 而 decisive。",
 "The tale concerns a man once hardened of heart, comes to know the blessing of empathy and compassion, seeking a name for this memorable character, returning, quite unbidden, to your own, sharp, memorable, and decisive",
 "hardened of heart 的铁石心肠把主人公写成需要融化的寒冰，quite unbidden 的不请自来随即把借名写成潜意识的自动补全；sharp memorable decisive 的三词排比则把 Scroggie 的姓氏写成天生适合 uncharitable 的音色。",
 "借名的原因先记 Dickens 的自述：名字是自己找上门的。它把 Scrooge 的命名从巧合写成命运的自动完成。"),
("Please understand, dear sir, that the character as he first appears bears little likeness to your own worthy self,",
 "some kinship.",
 "Dickens 请 Scroggie 理解：角色初次出现时与他本人 little likeness，但当角色 transformation 成 goodness 的男人时，他希望对方能找到某种 kinship。",
 "Please understand, dear sir, character as he first appears bears little likeness, your own worthy self, transformation to a man of goodness, find some kinship",
 "little likeness 的毫不相像把借名写成无辜的误会，worthy self 的尊称随即把对方写成德高望重的绅士；kinship 的亲缘词则把 transformation 的弧光写成血缘的感应，Scrooge 从恶到善的转折成为二人之间的暗线。",
 "Little likeness 先记为 Dickens 的免责声明。它为 Scroggie 后来的 full-fledged human being 转变完成了文学上的伏笔。"),
("Should you object in the slightest, I shall, of course, rework the matter.",
 "faithful and obedient servant,",
 "Dickens 说若对方有丝毫 object，他当然会 rework matter；若对方 grant goodwill，他会把这看作 across the sea 收到的诸多 kindnesses 之一；信末以每份 esteem 表达并署名 dear sir 的 faithful and obedient servant。",
 "object in the slightest, rework the matter, grant me your goodwill, count it among the many kindnesses, received across the sea, every expression of my esteem, faithful and obedient servant",
 "rework the matter 的重写承诺把借名写成可撤回的提案，across the sea 的跨洋词随即把 goodwill 写成漂洋过海的善意；faithful and obedient servant 的仆人落款则把名作家写成对方的谦卑仆从，礼仪的极端反衬了借用的大胆。",
 "Rework 承诺先记为 Dickens 的退路。Scroggie 一百多年后同意展示这封信，等于替祖先兑现了当年的 goodwill。"),
("Zach, no wonder Scroggie insured the novella for so much money,” I said.",
 "glad you’re safe.”",
 "Allie 说难怪 Scroggie 为 novella 保了那么多钱，必须告诉他已经 found；Zach 说 You mean you found it，Allie 不确定他是否在 chiding 她；他 shake head 说 Never mind、不需要知道 play by play，一手 slung around her waist 把她拉近，说 so glad you're safe。",
 "no wonder Scroggie insured the novella for so much money, inform him we found it, You mean you found it, chiding me, play by play, slung an arm around my waist, pulled me close, glad you’re safe",
 "no wonder 的难怪词把保额写成信件价值的注脚，play by play 的逐帧解说随即被 Never mind 叫停，把推理过程写成不必上交的隐私；slung arm around waist 的拉近动作则把表扬写成肢体的占有，safe 的平安词是整桩案子的终点。",
 "保额之谜先记被信件解开。Zach 的 Never mind 是对 Allie 方法论的默认放行，腰间的手则是他给出的官方认可。"),
("may I assume it’s all right for the literary dining party to proceed this Saturday?",
 "ready to turn a corner on life.",
 "Tegan 问 Detective 是否可以 assume Saturday 的 literary dining party 照常 proceed、novella 也能展示，Zach 说取决于 Scroggie、那是他的物品；Scroggie 在门口听见 name invoked 后走入，即使 leaning on lion's head cane 也 struck powerful man 之感，是 ready to turn a corner on life 的人。",
 "assume it’s all right, literary dining party to proceed this Saturday, display the novella, be up to Scroggie, his items, hear my name invoked, head cane, powerful man, turn a corner on life",
 "proceed this Saturday 的周六推进词把派对写成被案件压住的待办事项，his items 的归属词随即把展示权写回所有者手中；turn a corner on life 的转弯词则把 Scroggie 的入场写成人生路口的拐弯，lion's head cane 的狮头拐杖是他权威的随身图腾。",
 "Scroggie 的转弯先记在 cane 的狮头上。他从 thwacking 的商人转向 full-throated laugh 的绅士，派对的命运系于他的一念。"),
("Scroggie caught sight of the novella, and a smile grew on his face.",
 "Allie and her friends did.”",
 "Scroggie 看见 novella 后 smile grows，说 Well well 你找到它了 Zach、about time，又说看见 Bates hauling away inn 的两名 guests，问是否可以 surmise 他们是 stole it 并 killed dear friend Gilbert 的 culprits；Zach 说 Yes sir、但 find it 的不是他，而是 Allie 与她的朋友们。",
 "caught sight of the novella, smile grew on his face, About time, hauling away two of the inn’s guests, surmise they are the culprits, stole it and killed my dear friend Gilbert, Yes, sir, Allie and her friends did",
 "smile grew 的笑容生长把 Scroggie 的欣慰写成植物的舒展，hauling away 的押送词随即把 Kiki/Yale 写成被拖走的货物；surmise they are the culprits 的推测词则把指控写成带礼貌的语法，dear friend Gilbert 的亲昵词把受害者的身份写成 Scroggie 的私交。",
 "Culprits 的认定先记 Scroggie 与 Zach 的默契版本。Allie 的功劳被 Zach 当众转授，Hashtag AlliesClueCrew 的自嘲在此落地。"),
("However, I believe if you’d like to share it as well as the novella at the literary dining party this Saturday,",
 "return it directly following the event.”",
 "Zach 说若 Scroggie 愿意在 Saturday literary dining party 上展示信与 novella，police department 会派 armed officers guard 并在活动后 directly return。",
 "share it as well as the novella, literary dining party this Saturday, willing to guard it with armed officers, return it directly following the event",
 "part and parcel 的不可分割词把信写成 novella 的共生体，armed officers 的武装护卫随即把展示写成押运任务；directly following event 的活动后直送词则把安保写成闭环流程，Scroggie 的 darkened 脸色在 guarded 的承诺下缓和。",
 "Guard 约定先记警方与 Scroggie 的交换条件。他用展示权换安保，信的最终归宿在 Dickens Society。"),
("Upon my soul, as Ebenezer Scrooge himself would say,",
 "quoting A Christmas Carol.",
 "Scroggie 引用 Ebenezer 自己 would say 的台词：轻如羽毛、幸福如天使、快乐如学童、兴奋如醉汉，随即 full-throated 大笑说让 merriment 开始、信将展示出来，它分享着家族的 wonderful history，这是值得珍藏的一刻，你们尽管用吧；Allie 接上 A merry Christmas to everybody。",
 "Upon my soul, Ebenezer Scrooge himself would say, light as a feather, happy as an angel, merry as a schoolboy, giddy as a drunken man, full-throated laugh, let the merriment begin, on display, wonderful history of my family, moment to be treasured, A merry Christmas to everybody",
 "full-throated laugh 的全喉大笑把 Scroggie 写成从 miser 转向 merry 的现场版 Scrooge，wonderful history of my family 的家族史词随即把 letter 写成家传宝物；moment to be treasured 的珍藏时刻词则把展示写成家族仪式的公开环节，Allie 的接词把小说台词写成现场的祝词。",
 "Merriment begin 先记为 Scroggie 的开场白。他引用自己祖先名字的角色，完成了从债务人到受益人的身份翻转。"),
("Many in attendance who were eager to take a peek at the novella and an original letter written by Charles Dickens were waiting patiently in a line that led into the parlor.",
 "keeping the viewers orderly.",
 "许多 attendee eager to take peek at novella and original letter（by Charles Dickens）而 patiently waiting in line led into parlor；两名 armed policemen as promised protecting documents，Mr Smith（曾被临时怀疑是 original heist accomplice 的 security guard）在场 in charge of keeping viewers orderly。",
 "eager to take a peek at the novella, original letter written by Charles Dickens, waiting patiently in a line that led into the parlor, armed policemen were protecting the documents, security guard, accomplice in the original heist, in charge of keeping the viewers orderly",
 "take a peek 的窥探词把看信写成偷看圣物，led into the parlor 的队伍动线随即把 parlor 写成圣殿的入口；keeping viewers orderly 的秩序词则把 Mr Smith 从被怀疑的 accomplice 写成秩序的维护者，armed policemen 的武装词是展示场的安全底线。",
 "Smith 的角色翻转先记：从嫌疑人到秩序员。排队看信的队伍，是 inn 从 crime scene 转回 party venue 的视觉证明。"),
("Dressed in a black frock coat, black cherry jacquard vest, and black puff tie and striped trousers,",
 "great applause.",
 "Scroggie 穿 black frock coat、black cherry jacquard vest、black puff tie 与 striped trousers（只差 top hat 就 perfectly fit 1800s），以 gruff good-natured voice 宣布 letter 现在与 novella 并排 display、soon be sent to Dickens Society for posterity，引来 great applause。",
 "black frock coat, black cherry jacquard vest, black puff tie and striped trousers, fit perfectly in the 1800s, top hat, gruff but good-natured voice, on display alongside the novella, sent to the Dickens Society for posterity, great applause",
 "frock coat 的燕尾服与 jacquard vest 的提花背心把 Scroggie 写成行走的 1800s 广告，top hat 的缺席随即把他的装扮写成差一顶帽子的完成度；for posterity 的留给后世词则把展示写成捐赠的预告，great applause 的掌声是全场对这份捐赠的收据。",
 "Dickens Society 先记为信的最终归宿。Scroggie 的宣布把私人藏品写成公共遗产，inn 的派对成为移交的仪式现场。"),
("Others were making a beeline into the dining room to taste the magnificent feast Helga and Pippa had prepared,",
 "stalwart companion.",
 "其他人直冲进 dining room 去品尝 Helga 与 Pippa 准备的 magnificent feast，里面有 Vanna 获奖级的 roast goose、Brussels sprouts 和 cranberry sauce；Allie 把自己提供的 dozens cookies、one hundred individual figgy puddings 和 one hundred cranberry gingersnap tarts 摆进 living room，她在 ghost kitchen 花了整整一天才把这一切弄好，Darcy 是她忠实的陪伴。",
 "making a beeline into the dining room, magnificent feast Helga and Pippa had prepared, Vanna’s prize-worthy roast goose, Brussels sprouts, cranberry sauce, dozens of cookies, one hundred individual figgy puddings, one hundred cranberry gingersnap tarts, ghost kitchen, stalwart companion",
 "beeline 的直冲词把人群写成飞向蜜源的蜜蜂，prize-worthy roast goose 的获奖鹅词随即把 Vanna 的主菜写成比赛的水平；one hundred 的百数排比则把 figgy puddings 与 gingersnap tarts 写成工业化的甜点产量，ghost kitchen 的幽灵厨房词把 Allie 的整日劳作写成无店面的生产。",
 "Feast 清单先记三主菜加三甜点。Darcy 的 stalwart companion 是 Allie 一整天 ghost kitchen 劳作的唯一见证者注脚。"),
("She sipped and said, “Mmm. Delicious.",
 "in the coming months.”",
 "Tegan 抿了一口 punch 后说 Mmm 真美味，Mom 对 turnout 高兴极了，人们反复说明天就会打电话为自己或家人预订未来几个月的房间。",
 "sipped and said, Mmm. Delicious, over the moon with the turnout, been saying repeatedly, reserve a room, coming months",
 "over the moon 的月亮词把 Mom 的欣喜写成登月的亢奋，repeatedly saying 的反复词随即把预订写成口耳相传的回流；reserve a room 的订房词则把派对的成功写成未来的客流，coming months 的未来月份把 inn 的复苏写成日历的延伸。",
 "Moon 与 reserve 先记派对的商业回暖。两桩 murders 的 drawback 被 turnout 的人流稀释，Noeline 的 free stay 赌局在数字上兑现。"),
("Well, count me in,” she said.",
 "proud of y’all.”",
 "Grimshaw 说 Well count me in、might even ask Noeline rent room on regular basis（home away from home）、new costumes purchase to、new books read to possibly reread or、fun much so will This、Marigold would be so proud of y’all。",
 "count me in, rent one of the rooms on a regular basis, home away from home, New costumes to purchase, New books to read, reread, so much fun, proud of y’all",
 "count me in 的入伙词把 Grimshaw 写成常客的预订者，home away from home 的第二故乡词随即把 Amber Lantern【/ sacrificial】写成她的义妹之家；reread 的重读词则把 novella 写成可反复消费的文本，Marigold proud 的骄傲词把派对写成亡者家族的荣耀回收。",
 "Regular basis 先记 Grimshaw 的长期投资意向。她的 home away from home 是 inn 从凶宅转为度假地的宣言。"),
("One of the ghosts swept up to us in an ethereal manner, as if gliding on skates.",
 "Santa energy.",
 "一个 ghost 以 ethereal 的方式向我们 swept up 过来，仿佛在冰面上滑行；Allie 判断他是 Ghost of Christmas Present，他穿着 white fur trim 的 green velvet robe，腰间系着 fake pinecones 与 ivy 做的 belt，头戴 holly wreath、手持 LED torch，带着 jovial Santa energy 微笑。",
 "swept up to us in an ethereal manner, gliding on skates, Ghost of Christmas Present, green velvet robe trimmed with white fur, cinched with a belt of fake pinecones and ivy, holly wreath with tiny berries adorned his head, LED torch, jovial Santa energy",
 "gliding on skates 的滑冰比喻把 ghost 的飘移写成冰面的滑行，fake pinecones and ivy 的假松果常春藤随即把装扮的廉价感写成节日的诚意；jovial Santa energy 的圣诞老人精力则把 ghost 写成最不吓人的那一个，LED torch 的现代光源与 velvet robe 的古典质地并置。",
 "Ghost 先记 Quinlan 的新角色。他从 elf 的恶作剧转为 Present 的馈赠，actor 的转型在同一夜完成两次。"),
("“Please, no more investigations that put you in harm’s way.”",
 "promise anything.”",
 "Zach 请 Allie 不要再做任何把她置于 harm 危险中的调查了；Allie 低声说她会尽力，但她不能保证什么也不会发生。",
 "no more investigations that put you in harm’s way, do my best, can’t promise anything",
 "in harm's way 的危险路径词把调查写成走在刀刃上的行动，do my best 的全力词随即被 can't promise anything 的无法保证当场收回；softly kissed 的轻吻把警告写成情书的语气，mistletoe 的槲寄生在 arch 上把全文的爱情线收束为一个吻的句点。",
 "Harm's way 先记 Zach 的最后警告。Allie 的 can't promise anything 是全书最后一句台词，她的侦探本性在吻里获得续命。"),
]
blocks=[b for b in blocks if not b[0].startswith("Well, count me in")]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 26. Chapter 26\n\n## 本章导航\n")
out.append("- **一句话概括**：Zach 与 Bates 逮捕 Kiki 与 Yale，Allie 发现 novella 里藏着 Dickens 1843 年写给 Scroggie 的信（Scrooge 名字的由来）；Saturday 派对上 Scroggie 当众宣布捐赠信件、给 Freddy 加薪并承担医疗费，Ghost Quinlan 与 Zach 的 mistletoe 之吻收束全书。")
out.append("- **情感弧线位置**：从逮捕的紧张进入发现信件的震撼，在 Saturday 派对的欢腾中转为 Scroggie 转变的暖意，最后停在 mistletoe 之吻的甜蜜收尾。")
out.append("- **线索结构**：信件的借名自述揭开保额之谜，Scroggie 的当众转变（捐赠、加薪、怜爱 Tinsley）与 Noeline 的约会线并行，派对的 turnout 证明 inn 复苏。")
out.append("- **人物弧线**：Scroggie 从 miser 商人转为 full-fledged human being，Freddy 从被栽赃者转为受眷顾的侄儿，Allie 从 concerned citizen 转为被默认的侦探伙伴。")
out.append("- **叙事手法**：信件原文的长段引用完成谜底揭晓，派对场景以 costume 与 feast 的群像收束各线，mistletoe 的轻吻以全书最后一句台词作结。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("tucked between","夹在……之间",{"s":"envelope tucked between the cover and final page.","e":"tucked between the cover and final page."}),("perused","仔细阅读",{"s":"I perused it, and my mouth fell open.","e":"perused it, and my mouth fell open."}),("unbidden","不请自来地",{"s":"returning, quite unbidden, to your own,","e":"quite unbidden, to your own,"}),("kinship","亲缘，相似性",{"s":"find some kinship.","e":"some kinship."}),("obedient","顺从的",{"s":"Your faithful and obedient servant,","e":"faithful and obedient servant,"}),("part and parcel","不可分割的一部分",{"s":"part and parcel of the retrieved goods.","e":"part and parcel of the retrieved goods."})]),
("⭐⭐ 进阶",[("gliding on skates","如滑冰般滑行",{"s":"as if gliding on skates.","e":"gliding on skates."}),("ethereal manner","空灵的方式",{"s":"in an ethereal manner, as if gliding on skates.","e":"an ethereal manner"}),("jovial","开朗的",{"s":"smiling with jovial Santa energy.","e":"with jovial Santa energy."}),("sprig","小枝（槲寄生）",{"s":"with a sprig.","e":"a sprig."}),("stalwart","忠实的",{"s":"my stalwart companion.","e":"stalwart companion."}),("prize-worthy","获奖级的",{"s":"Vanna’s prize-worthy roast goose,","e":"prize-worthy roast goose,"})]),
("⭐ 常用",[("letter","信",{"s":"a letter from Charles Dickens","e":"letter from Charles Dickens"}),("money","钱",{"s":"for so much money,” I said.","e":"so much money,” I said."}),("party","派对",{"s":"literary dining party this Saturday,","e":"dining party this Saturday,"}),("energy","精力",{"s":"jovial Santa energy.","e":"Santa energy."}),("kiss","吻",{"s":"kissed me softly on the mouth.","e":"me softly on the mouth."}),("socks","袜子",{"s":"doesn’t eat my socks.”","e":"my socks.”"})]),
]
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\nZach 逮捕 Kiki 与 Yale 后挖出 novella 里 Dickens 1843 年的借名信，解开保额之谜；Saturday 派对上 Scroggie 宣布捐赠、给 Freddy 加薪付医疗费，Quinlan 扮 Ghost 逗趣，Zach 在 mistletoe 下轻吻 Allie 收尾全书。")
(book/"ch27 chapter 26.md").write_text("\n".join(parts))
print("written",len(blocks))
