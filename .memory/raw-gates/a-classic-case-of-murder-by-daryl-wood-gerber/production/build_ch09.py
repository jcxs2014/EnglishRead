import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch09_chapter_8.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("I packed up Darcy, then swung by Dream Cuisine","hurried to Feast for the Eyes.",
 "Allie 收拾好 Darcy 后绕去 Dream Cuisine，Vanna 不在，她发短信，对方秒回已完成并交付所有订单，包括给 Cook & Cook 的 last-minute mincemeat pies；Allie 松口气发 thank-you emoji，从 walk-in refrigerator 取星形 sugar cookies，赶往 Feast for the Eyes。",
 "packed up, swung by, texted, instantly, completed and delivered, last-minute, retrieved, hurried to",
 "instantly 与 thank-you emoji 把同事救场写成即时通讯的节奏，mincemeat pies 的具体订单则把 Vanna 的可靠落到货上，Allie 才能抽身回书店。",
 "Vanna 的缺席被订单交接解释清楚。她不在厨房不是失踪，而是已经把活干完，Allie 的行程因此成立。"),
("Outside the shop, a tall, lean gentleman","musical tradition of carols.",
 "店外一位 tall lean 的绅士穿 forest-green Dickensian garb——社区剧院常演男主的 actor——正在 recite stave 2 的开头；Allie 想起问教授为何 Dickens 把章节称 staves，教授解释在音乐中 stave 是五条横线写音符，Dickens 认为故事 joyful uplifting，用 staves 把故事连到 carols 的音乐传统。",
 "tall, lean, Dickensian garb, reciting, stave 2, group of five horizontal lines, joyful, carols",
 "garb 与 reciting 把书店门口变成露天舞台，stave 的考据随即把章节命名从文学问题转成音乐问题，Dickens 的喜庆意图被一句解释钉住。",
 "staves 的叫法先记牢。后文 party 的朗读与章节定位都用这套音乐词汇，读者别当成普通 chapter。"),
("“Good afternoon,” the actor said before I entered the shop.","I said pleasantly.",
 "Good afternoon 被 Allie 视为 slur，因为 Scrooge 用这个词 dismiss 人，revealing his cold unfeeling heart；她仍以 pleasant 的语气回了这句 Good afternoon。",
 "Good afternoon, considered a slur, dismiss people, cold, unfeeling heart, pleasantly",
 "slur 一词把日常问候在文本世界里转成侮辱的武器，pleasant 的回应则是现实礼貌对文学典故的温柔抵抗，两个语境在同一句招呼里叠住。",
 "这句招呼是本书的语言游戏开关。后面谁说 Good afternoon，谁就在借 Scrooge 的口吻，读者要听出第二层。"),
("Her mother and I were the minority partners—","Tegan had bought her out.",
 "Noeline 与 Allie 是 minority partners：Noeline 因是 Marigold 姐妹、Allie 因与 Marigold 以阅读 bond；Vanna 不喜阅读，拿到 gold coins、现金与另半栋 house，数日内 Tegan 把她 bought out。",
 "minority partners, bonded over, gold coins, bought her out",
 "minority partners 的股权词把家族遗产写成公司结构，bonded 则把 Allie 的入股理由从亲缘换成阅读的私人bond；gold coins 与 bought out 把 Vanna 的退出写成一笔迅速的现金了结。",
 "书店股权图先记清：Tegan 主导、Noeline 与 Allie 持股、Vanna 已退出。后面谁能动会议室与稀有书柜，权限都从这里来。"),
("By the way”—Evelyn cocked her head—“Fern texted me.”","Good on her.",
 "Evelyn 说 Fern 给她发了短信；Allie 母亲不许她叫 Mother 或 Mom，只能叫 given name Fern；两人年轻时是好友、因一个 boy 断交多年，Evelyn 几月前请 Allie 转达，Allie 照做、显然 Fern 响应了，Allie 想 Good on her。",
 "cocked her head, texted me, given name, good friends, ended over a boy, pleaded, reach out",
 "given name 的 insistence 把母女称呼写成一段被礼仪化的距离，ended over a boy 则把多年断交的原因说得轻巧；pleaded 与 reach out 的转达动作让和解的具体路径露出来。",
 "Fern 的称呼规矩是 Allie 家庭的缩影。后面提及母亲时用 Fern 不用 Mom，读者要习惯这套称呼。"),
("“Maybe one of the guest rooms has a loose floorboard,","within an inch of their lives.",
 "Tegan 猜 guest room 可能有 loose floorboard、killer 把书藏在下面，Allie 说或有 wall safe；Tegan 说没线索该问母亲或 Helga，Helga polishing floors、dusting picture frames 到 within an inch of their lives 的程度，但先问 Mom。",
 "loose floorboard, wall safe, polishing, dusting picture frames, within an inch of their lives",
 "within an inch of their lives 的夸张把 Helga 的清洁标准写成排查保证：她打扫到这种程度，inn 里若有藏书暗格，她是最可能先发现的人。",
 "藏书地点先列两个候选：松地板与墙 safe。后面 Noeline 的排查结果会逐一排除，读者先记住这两个猜测。"),
("“I believe someone planted the vial in Freddy’s room.”","transfixed by the crime scene.”",
 "Tegan 认为有人把 vial planted 在 Freddy 房，Allie 同意；Tegan 问是否在他与 Felicity 睡着时，Allie 说 risky、须在众人下楼或围在 foyer 被 crime scene transfixed 时才可能。",
 "planted the vial, risky, transfixed by the crime scene",
 "planted 一词把栽赃写成有预谋的种植动作，transfixed 把窗口压缩到冲下楼的那几分钟，众人被现场吸住的注意力就是栽赃的掩护。",
 "vial 的落点时间被锁定在尖叫之后几分钟。谁有那几分钟的空档，是这条推论的核心问题。"),
("After midnight 4:02","See copy of Great Expectations;",
 "时间线首段：after midnight 到 4:02，Gilbert 被杀、novella 被盗，Helga 来 parlor 收 tea and coffee items 时发现 body 并 screams；4:02–4:05，Allie 冲出、看见 Kiki poked head out、确认 scream、下楼找到 Helga 与 body，Helga 说 guard asleep，Allie 看见桌上有 Great Expectations 的 copy。",
 "After midnight, killed, stolen, collecting, finds body, screams, races out, confirms scream, descends stairs, asleep",
 "时间线用分钟切分把混乱的清晨写成可核对的表格，collecting 的日常动作与 finds body 的发现并置，screams 成为全案时间轴的第一个官方节点。",
 "4:02 是发现时刻，不是死亡时刻。读者要分清两者，死亡窗口仍在午夜至一点。"),
("4:06","Zach stretches time to two a.m.",
 "时间线续：4:06，Kiki 注意到 novella gone，众人 realize guard 喝的是 wintergreen tea；4:07，Allie accuses Ozzie 偷 novella 他否认、Yale suggest Freddy did、Kiki 与 Felicity 陈述 alibis、Allie 让大家去 dining room 等 police；4:08，Allie 与 Noeline 讨论 sleeping potion；4:09，EMTs 到、police 到，EMT 定 TOD 在 midnight and one，Zach stretches time to two a.m.。",
 "notices, gone, realize, accuses, denies, suggest, state their alibis, wait for police, sleeping potion, declares, stretches time",
 "notices 与 realize 把发现的顺序写成逐级确认，accuses/denies/suggest 三个动词则把清晨的指控链压缩成一行行记录；stretches time 一词点明两点是警方的扩大窗口而非原始估计。",
 "时间线的后半是程序时间。谁在 4:06 前后说了什么，后面盘问核对时都要回到这张表。"),
("Then came Kiki, Ozzie, and Yale.” I paused","a woman cried, “Allie, help me!”",
 "Allie 复盘到场顺序时再次卡住：Kiki 说 Ozzie followed Yale，她 staring up to the right 试图 picture sequence，却 drat it all 记不清；她在那条 note 后加 question mark 时，窗外传来女人哭喊 Allie, help me!。",
 "paused, viewed their names, questioned the order, picture the sequence, can’t remember, added a question mark, cried",
 "questioned the order 的自我怀疑与 added a question mark 的动作把记忆的不确定写成纸上的标记，而不是含糊带过；help me 的呼喊在问号落笔的瞬间切入，悬念被外力打断。",
 "问号标记是顺序争议的存档点。Ozzie 与 Yale 谁先下楼，后面单独盘问会给出各自版本，读者先记住 Allie 自己也不确定。"),
]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 08. Chapter 8\n\n## 本章导航\n")
out.append("- **一句话概括**：Allie 回书店帮忙，Vanna 已交完订单；她借 stave 考据与书店股权交代场景，Evelyn 带来 Fern 和解的消息，众人排除 inn 藏书暗格并推断 vial 是在尖叫后被栽赃，Allie 写下 4:02 起的时间线却卡在最后顺序。")
out.append("- **情感弧线位置**：从店外朗读的节庆松弛转入办公室的冷静推理，时间线成形时悬念再被一声 help me 切断。")
out.append("- **线索结构**：时间线分钟级记录、藏书空间排除、vial 栽赃窗口三条线并行，顺序问号待单独盘问核对。")
out.append("- **人物弧线**：Allie 从发现者转为制表推理者，Evelyn 与 Fern 的旧谊重启，Tegan 的股权权威在店务中显形。")
out.append("- **叙事手法**：书店日常的闲笔铺陈推理桌面，时间线手写成表，口供与物证在桌面上对齐。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("bequeathment","遗赠","a position she inherited after her aunt’s passing along with a generous cash bequeathment and half of a house"),("stave","乐谱五线谱行（章节名）","in music a stave was a group of five horizontal lines on which notes were written."),("slur","侮辱性说法","Good afternoon was considered a slur in A Christmas Carol because Scrooge used the term to dismiss people"),("planted","栽赃放入","I believe someone planted the vial in Freddy’s room.”"),("transfixed","被牢牢吸引住的","while they were huddled in the foyer, transfixed by the crime scene.”"),("descend","下楼","Allie descends stairs, finds Helga and body;")]),
("⭐⭐ 进阶",[("reciting","朗诵","was reciting a passage from A Christmas Carol."),("dismiss","摒弃，打发","Scrooge used the term to dismiss people"),("inherited","继承","a position she inherited after her aunt’s passing"),("pleaded","恳求","Evelyn pleaded with me to ask Fern to reach out to her."),("loose floorboard","松动的地板","Maybe one of the guest rooms has a loose floorboard, and the killer hid it beneath that.”"),("huddled","挤作一团","while they were huddled in the foyer, transfixed by the crime scene.”")]),
("⭐ 常用",[("instantly","立即","She responded instantly."),("completed","完成","She’d completed and delivered all of the orders"),("delivered","交付","She’d completed and delivered all of the orders"),("letters","placeholder"),("cookies","曲奇","some star-shaped sugar cookies from the walk-in refrigerator"),("treasure","placeholder2")]),
]
vocab[2][1][3]=("letters","信（此处为短信往来）","Fern texted me.”")
vocab[2][1][5]=("cookies","曲奇","retrieved some star-shaped sugar cookies from the walk-in refrigerator")
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        assert e in flat, (w,e)
        parts.append(f"| {w} | {d} | {e} |")
parts.append("\n## 一句话总结\n回书店的日常里 Allie 借 stave 与股权交代场景，排除 inn 的藏书暗格并推断 vial 在尖叫后被栽赃，写下凌晨四点的时间线时卡在最后到场顺序，窗外一声 help me 切断悬念。")
(book/"ch09 chapter 8.md").write_text("\n".join(parts))
print("written",len(blocks))
