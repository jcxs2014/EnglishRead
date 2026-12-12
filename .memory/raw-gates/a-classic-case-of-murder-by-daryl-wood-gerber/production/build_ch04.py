import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch04_chapter_3.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("“Everything is fine,” Noeline assured Pippa.","hastened to the kitchen.",
 "碎茶具后 Noeline 安慰 Pippa 说一切都可替换、没有 heirloom，Pippa 仍紧张得发抖；Helga 拿扫帚簸箕进来，两人清理，Helga 低声安抚，收拾完承诺晚间照计划备好茶与咖啡便匆匆去厨房。",
 "assured, replaceable, heirloom, vibrating, broom and dustpan, sotto voce, hastened",
 "replaceable 与 heirloom 一组对照把 Noeline 的安心话说到极致，vibrating 却泄了 Pippa 的真实状态；Helga 的 sotto voce 安抚是这场手忙脚乱里唯一稳住局面的动作。",
 "开章先处理上一章的碎裂后果。读者记住 Pippa 的紧张和 Helga 的镇定，后面厨房线里两人的分工都从这里来。"),
("“Lillian is coming at six with costumes,” I said.","The costumes were fabulous.”",
 "Allie 说 Lillian 六点带 costumes 来，她有服装店 Puttin’ on the Glitz，也帮社区剧院做戏服，眼光好；她会推着 period costumes 的衣架来，客人可自选，她一分钱不收，去年剧院演过 Dickens 的《The Mystery of Edwin Drood》，Allie 与 Tegan 看过，costumes 极好。",
 "costumes, dress shop, eye for color, period costumes, inclined, charging a penny",
 "路人般的入住提醒，被写成一整条服装供应链：谁出衣、谁出钱、哪部剧穿过，settle Saturday soiree 的衣装问题在客人进门前就先落了地。",
 "Lillian 虽未现身，她的衣架是周六派对的道具库。后面谁换哪套 Victorian 服装，先记她这条供应线。"),
("Tegan pointed to the mistletoe and ogled me.","“Cut it out.”",
 "Tegan 在 mistletoe 下拿 Allie 开玩笑说 care for a smooch，Allie 打她胳膊并说 my heart belongs to one man；Tegan 连喊 Zach 的名字假装晕倒、模仿两人亲抱，Allie 让她住手。",
 "mistletoe, ogled, smooch, fake swooned, spun away, cut it out",
 "smooch 与 fake swooned 把玩笑演成小品：Tegan 的肢体表演越闹，Allie 的 my heart belongs to 一句越显得认真，甜与闹在同一拍里完成。",
 "玩笑对象 Zach 要单独记：他是 Allie 慢慢交往的男友，名字被喊出来时她的认真已经藏不住了，后面每当他以 detective 身份出现，读者都已知道他与 Allie 的私人距离。"),
("Zach Armstrong was a detective","Big surprise.",
 "Zach Armstrong 是 Bramblewood 警局 detective，两人认识不久、进展很慢，近几个月却分享了超乎 Allie 预料的多；他曾短暂结婚、妻子因 COPD 并发症去世，他有一位前小舅子，而 Allie 原以为那是已故妻子的兄弟，直到他说自己有个在纽约的 fashion designer 妹妹。",
 "detective, slowly, married briefly, complications, COPD, ex-brother-in-law, fashion designer",
 "短婚、病逝、前亲戚三条背景连珠炮式交代，再用 Big surprise 的反转收尾：叙述者先猜错关系、再被纠正，Zach 的家庭图第一次被完整摆上桌。",
 "Zach 的警察身份还没在本章行动，但背景先备齐。后面每当他以 detective 身份出现，读者都已知道他与 Allie 的私人距离。"),
("Scroggie leaned in but didn’t lower his voice.","Believe what you will.",
 "Scroggie 声称有人说他的祖先启发 Dickens 想出 Scrooge 之名，Gilbert 放声笑他别胡闹；Tegan 则像个图书管理员那样考据说，Dickens 以 scrouge 为名源于 squeeze 的动作，正合角色 miserly 的天性；Scroggie 笑着说各信其说吧。",
 "inspired, guffawed, ridiculous, scrouge, squeezing, miserly, chuckled",
 "ancestor 启发的家族神话与 scrouge 词源学正面对撞，一边是血统叙事，一边是书斋考据；Believe what you will 一句把争论悬置，趣味收尾而不给结论。",
 "书名之争是这个家族与 Dickens 关系的缩影：Scroggie 乐意把祖先挂上文学史。读者记住这份虚荣，后面他护书时的 pride 就有了出处。"),
("“I purchased a glass showbox.","in that instance?",
 "Tegan 买了 airtight 的玻璃展盒，说比 Scroggie 现有的 Plexiglas 盒更好，将放在 pedestal 上，pedestal tuck 在房间深处、guard 始终坐在旁边；Allie 心里补一句除非去洗手间，Noeline 有无 backup plan。",
 "airtight, pedestal, tucked, seated beside, at all times, backup plan",
 "强调 airtight 与 at all times 的绝对话，被 narrator 的 bathroom break 一句轻轻戳破：保证说得越满，缺口越显眼。",
 "安防图先画出来：展盒、基座、guard 三件套。再记住那个洗手间缺口，它是本章安防线唯一的裂缝。"),
("Smith, professional yet warm, surveyed the setup.","It’s the sentimental value.”",
 "Mr. Smith 专业又和善地打量这套 setup，说书很 skinny；Scroggie 自豪地说这是 Dickens 的 novella，让他 guard this with your life；Smith 问它 how valuable，Scroggie 手按胸口说重要的是 sentimental value 不是数字。",
 "professional, setup, skinny, novella, guard this with your life, valuable, sentimental value",
 "skinny 是门外汉对薄 novella 的直白反应，与 Scroggie 的自豪形成喜剧落差；with your life 的重托与随后 sentimental value 的轻描，把书的地位在两句之间推到最高又收回最低。",
 "Smith 这个名字 narrator 随即吐槽是化名套路。guard 的真假与底细，后面读者要一直存疑。"),
("“Vanna, honestly? You have to get with the program.”","“Boar’s head.”",
 "Allie 听 Vanna 说还没读过书，斥她得跟上进度，掰着指头数需要 turkey、geese、game、poultry、brawn、great joints of meat、sucking pigs，又背出 sausages、mince pies、plum puddings、oysters、chestnuts 一长串；Vanna 让她停下回问 brawn 是什么，答 boar’s head，于是她断然拒绝。",
 "get with the program, fixings, ticked items, memorized, salivated, brawn, boar’s head",
 "掰指头与一口气背出长长菜单，把 Allie 的 Dickens 食单功力演出来；brawn 在清单里体面地排着，被一句 boar’s head 揭底后立刻被否，厨房斗嘴的喜剧落点就在这一问一答。",
 "菜单斗嘴是厨房权力分配的序幕。谁掌勺、谁定菜，后面 Helga 与 Pippa 的上岗都从这张单子开始谈。"),
("“I didn’t say that.”","person he’s ever known.”",
 "Allie 抓住 Vanna 的 slip 追问 yesterday my boy 是不是 boyfriend，Vanna 否认又改口说 this man I know 说她是他认识的最 fun 的人。",
 "halted abruptly, teased, dare, stubbornly",
 "boy 一词被否认、改口、重复，语言越描越黑；从 boy 到 man 的改口，把她想掩饰的往来亲手摆到台面上。",
 "Vanna 的 boy/man 先只留一个口子：只知她与某个 man 有往来，姓名职业都不给。读者别替她补，后面她会自己漏更多。"),
("The square-jawed man in the other couple said,","He was a process server.",
 "方脸男人当面质问 Freddy 是不是 game the system、stack the odds 在其他员工身上、靠叔叔 play favorites 才赢到 staycation；Allie 听得脸色发白，因为她在 Legal Eagles 见过这男人一两次，他是送文件上门的人 process server。",
 "square-jawed, game the system, stack the odds, play favorites, blanched, process server",
 "三个动词短语连珠炮，把 staycation 写成一场被操纵的牌局；blanched 是 Allie 的旁观反应，先替 Freddy 感到被冒犯，process server 的身份则解释他为何能当众发难。",
 "Freddy 赢 staycation 的方式从这一刻起成为可疑点。质问者的指控后面会被 Ozzie 换一种说法再说一遍。"),
("Ozzie pulled a card from his pocket","“Gotcha.”",
 "Ozzie 自称做 insurance，递名片又问这地方 policy 好不好；Noeline 冷脸说 coverage excellent、房间在二楼、bad knees 可用电梯、inn 内不许抽烟，Ozzie 应了一声 Gotcha。",
 "insurance agent, excellent coverage, bad knees, elevator, no smoking, tense",
 "insurance 的职业身份让他的开场白句句带报价表气；Noeline 的 excellent coverage 与禁烟令句句是墙，冷脸接待与他的 slick 推销形成对照。",
 "Ozzie 是本章的搅局者。先记住他做 insurance、膝盖不好这两件，后面的估值话都是从这个身份里长出来的。"),
("I said, “The novella is in the parlor,","It’s got value all right.",
 "Allie 说 novella 在 parlor、晚饭前不许看、guard 在守着；Ozzie 说 guard 是好主意、那东西 worth a pretty penny，Allie 以为他误会了，说 Scroggie 说它没多少价值、purely sentimental；Ozzie 反驳他低估 lots of stuff，自己查过确有价值。",
 "novella, guard, pretty penny, mistaken, sentimental, shortchanges, value",
 "pretty penny 与 sentimental 的估值冲突被推到台面：一个按钱算、一个按情算；shortchanges 一词把 Scroggie 的吝啬估价点破。",
 "Ozzie 对书的估值与 Scroggie 公开冲突，这条分歧是后面所有保险与盗书念头的源头。"),
("“What a boor,” Tegan said under her breath.","he would wind up the victim.”",
 "Ozzie 拖着旧 suitcase 离开，Tegan 低声骂他 boor，说若这是谋杀小说的开头，他会成为 victim。",
 "boor, under her breath, murder mystery, wind up, victim",
 "boor 一词收束全章对 Ozzie 的印象，紧跟着的 murder mystery 条件句把玩笑话说成预言；wind up 是最终落到那个下场，人物的命运被一句闲话提前写好。",
 "这是全章的尾音。读者先把这句玩笑记住——谋杀小说的 victim，位置已经有人占了。"),
]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 03. Chapter 3\n\n## 本章导航\n")
out.append("- **一句话概括**：Pippa 撞翻茶具后被收拾干净，初版经鉴定为真并装进玻璃展盒，Mr. Smith 上岗守书；随后厨房定菜单、客人们陆续入住，Ozzie 登场搅局，Tegan 笑言他像谋杀小说的受害者。")
out.append("- **情感弧线位置**：从碎裂后的手忙脚乱收稳到入住前的热闹，Ozzie 的粗鄙把气氛最后一格推向不祥的玩笑。")
out.append("- **线索结构**：安防线由展盒、基座、guard 三件套搭起，唯一裂缝是 guard 离岗无人替班；人物线里 Freddy 中奖的合法性被两次质疑。")
out.append("- **人物弧线**：Allie 与 Zach 的交底关系补全，Vanna 的 boy/man 露出口子，Noeline 对 Scroggie 的旧情以调侃方式浮现。")
out.append("- **叙事手法**：鉴定、定菜单、办入住三场戏按动线推进，严肃安防与厨房斗嘴、入住闲谈交错，节奏一张一弛。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("heirloom","传家宝","“Everything is fine,” Noeline assured Pippa. “Everything is replaceable. Nothing is an heirloom.”"),("imperiously","颐指气使地","“I have written up a menu for Saturday,” Vanna said imperiously."),("antiquarian","古籍专家","placeholder"),("miserly","吝啬的","“Actually,” Tegan said like the librarian she had intended to become until the bookstore path opened to her, “I heard Mr. Dickens named him Scrooge because the word, which is derived from the verb to scrouge, sounds like the act of squeezing and aligns perfectly with the character’s miserly nature.”"),("burly","壮硕的","A burly man with a lush head of hair tramped into the foyer."),("sentimental","情感的，纪念的","“It’s not the number that matters to me, man.” Scroggie placed a hand over his heart. “It’s the sentimental value.”"),("boor","粗汉，粗鄙的人","“What a boor,” Tegan said under her breath. “If this was the beginning of a murder mystery, he would wind up the victim.”"),("untoward","不祥的，出格的","Like I said, I hope you have enough insurance, in case, you know, anything untoward happens.")]),
("⭐⭐ 进阶",[("vibrating","发抖，紧张得发颤","Despite Noeline’s words, Pippa was clearly vibrating with nervous energy."),("dustpan","簸箕","Helga hurried out of the room and returned with a broom and dustpan."),("taunting","嘲弄","Honestly, given the way Noeline was taunting him by not using his surname to address him, I wondered if they’d been more than friends at one time."),("squeezing","挤压","which is derived from the verb to scrouge, sounds like the act of squeezing and aligns perfectly with the character’s miserly nature.”"),("airtight","密封的","“Yes, of course.” Tegan’s cheeks reddened. “I purchased a glass showbox. It’s airtight. I think it’s better than the Plexiglas box you have. It will sit atop this pedestal.” She motioned to it. “As you can see, the pedestal is tucked well into the room, and the guard will be seated beside it at all times.”"),("accost","上前指责","How dare this guy accost Freddy, who wouldn’t hurt a fly."),("blanched","脸色发白","I blanched. How dare this guy accost Freddy, who wouldn’t hurt a fly."),("officiously","自以为是地","Officiously, he brushed a hank of dark hair off his face and assessed me with placid eyes as if daring me to question whether he had been guilty of anything in his life.")]),
("⭐ 常用",[("fine","没事的","“Everything is fine,” Noeline assured Pippa."),("replaceable","可替代的","“Everything is replaceable. Nothing is an heirloom.”"),("arriving","即将到达","“When are the inn’s guests arriving, Mom?” Tegan asked. “Any time,” she replied."),("fabulous","极好的","“The costumes were fabulous.”"),("fragile","脆弱的","In another form. I dare not touch this one. The pages are fragile.”"),("approve","认可","“Fine.” Scroggie examined the platform. “Looks solid. Sturdy. I approve.”"),("menu","菜单","“Does it include all the fixings mentioned in A Christmas Carol?” I asked. “I haven’t read the book.”"),("victim","受害者","“If this was the beginning of a murder mystery, he would wind up the victim.”")]),
]
# fix antiquarian placeholder (not in ch04): replace triple row 3
vocab[0][1][2]=("guffawed","放声大笑","Gilbert guffawed. “Don’t be ridiculous.”")
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        ee=ex(e.split()[0], e.strip()[-25:]) if False else e
        assert ee in flat, (w,ee[:80])
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\n碎茶具被收拾干净，初版鉴定为真、装盒上岗，厨房菜单与客人们的入住随之展开；Ozzie 以估值与保险的算计搅局，Tegan 一句他会成为 victim 的玩笑收尾。")
(book/"ch04 chapter 3.md").write_text("\n".join(parts))
print("written")
