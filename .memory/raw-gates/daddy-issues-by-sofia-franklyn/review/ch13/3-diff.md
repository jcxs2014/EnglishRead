# ch13 R3 对账

素读 7 条复验全命中（anchor[start:end]==anchor，python 实测 find 分别为 625/2090/2190/4150/5393/10976/13908，与清单 start 一致）。真值 len=18,286、split=3,229。逐条对 md：

- S1 Dave 点名后叫进办公室建议删名（text/ch13_chapter_twelve.txt:14 "After naming the athlete in our episode, Dave calls us into his office to say he thinks we should edit out the name-drop."）→ 原句2+论证结构。一致（续句 :14 "It’s about the future of our greater relationships. But it’s ultimately our choice, he says." 已进论证结构与词汇表 ultimately 例句；md「悬置删与留」正确，原文未写最终删留）。
- S2 与录音工程师合作两周后弃用（:29 "After two weeks, we discard the engineer and pivot back to our routine."）→ 论证结构证据表。仅转述未切块。一致。
- S3 剪辑平均 12–18 小时（:32 "Our editing sessions take 12–18 hours on average."）→ 原句4。一致。
- S4 听众 65% 女性 / 35% 男性（:44 "Our demo split—65 percent female, 35 percent male—makes our show a rare bird."）→ 仅论证结构「营销数据」环，未切块。一致（md「营销数据」环对应块5 引语之外邻域，已归 R4 块外说明）。
- S5 Erika 目标 40K/70K（:84 "I want you girls at forty, seventy K. That’s my goal."）→ 论证结构+可质疑处1。一致。
- S6 入职两月 200 万下载（:196 "Only two months at the network and we’ve hit two million downloads."）→ 论证结构走红环（「粉丝认出」转述），未切块。一致。
- S7 Muji 自述写 Gluck Gluck 并抄自 Black Twitter（:236 "He’s white, but tells me that he wrote the “Gluck Gluck 9000” joke for Alex and basically pulled it fully from Black Twitter."）→ 论证结构代笔环+可质疑处2。一致（见下编条的归属更正）。

- 漏：无阻断。块外保留均已账面化：移动靶子计数「仅四名同级女性、她们只谈体育」（:11 "There are only four other girls working at our level in the company, and they all talk sports."）→ 论证结构证据表；Dave「商量而非 absolutes」（:20 "he deals in compromises and conversation and not absolutes"）→ 论证结构已转、词汇表 compromises/absolutes 例句逐字；外包工程师 CUT/PICKUP 清单与两周弃用（:26-29）→ 论证结构证据表；标题/简介/epsiode 描述例（:38-41）→ 论证结构；季度评审全程 Erika 尬聊、fifteen K→100K、Pardon My Take/KFC 对照（:78/:84/:90/:96/:105）→ 论证结构+原句6；vlogger 拦截问 review（:108-129 "The review?"）→ 论证结构；节目吞没生活、Mia 隔离（:136-139）→ 论证结构执念环；证件照纹身粉丝（:178 "One guy even gets a tattoo of it."）→ 论证结构证据表；Alex 哥哥肯定（:181-190）→ 原句9 前承（"hearing this from her" 指 Alex:190 "You’re so talented"），md 可质疑处已标单方；Dave 广播骂人 retaliation（:202 "Dave trashes us on his radio show—saying we’re entitled, controlling, and think we’re too good"）→ 可质疑处3。一句话总结与论证脉络涵盖上述链条，未单独切块属取舍（概览块数取舍已明示 12 环），不构成阻断。

- 编：①概览「约 18,796（约 3,229 词）」与真值不符（差 510 字符），已改精确「18,286（text/ 提取件，3,229 词）」；块数取舍「约 3,229 词」同改精确值（提示级，已修；证据 :13 改后文 + python len/split 实测）。②块数取舍「结尾九环」与实际 12 块不符（原句1–12），已改「结尾十二环」（提示级，已修）。③可质疑处2 原作「笑话抄自 Black Twitter、台词由 Muji 逐字编写，都由 Sofia 单方判断」：前半系 Muji 自述（:236 "tells me that he wrote… and basically pulled it fully from Black Twitter"），后半推广系 Sofia 判断（:239 "could not have come from the mind of a white, blond college athlete"），混为单方不确，已改分开标注（阻断级归属，已修）。④一句话总结尾「利润计算随后」无原文词（原文验证词为 downloads/sales/skyrocket，:44 65/35、:175 sales skyrocket），属无据外推，已改「数字与销量的验证随后」（提示级，已修）。余无编造数字/施事：十五 K（:78）、四十至七十 K（:84）、一百 K sweet spot（:96）、12–18 小时（:32）、两周（:29）、两月两百万（:196）均逐字在文。

- 错：施事回原文——点名者为两人的节目、建议者 Dave、livid 者为运动员（:14，主语 he 指代链正确，md 未颠倒）；剪辑主语 we、上传者 Alex（:32 "Alex uploads them to Adobe Premiere"，md 一致）；营销主语 we、ruthless 的是两人而非公司（:44）；评审数字由 Erika 说出、目标为 Erika 的（:78/:84 "That’s my goal"，md 一致，未写成 Dave 目标）；"we're even more laser focused" 主语为两人（:133），md 一致；证件照选图：Sofia 想用 prettier 的、Alex 坚持 ugly 的（:175 "I want to use the one I look prettier in, but Alex swears the ugly one is better because you can see my orange jumpsuit."），原文未写最终采用哪张，md 原作「取舍由搭档拍板」属外推，已改「搭档以发誓口吻坚持难看的那张更好」（提示级，已修）；拒绝派活主语 we、对象 Dave、两项 deliverables（:199 "like the Snapchat show with Kayce and coming into the office just to promote another show’s merch"，md 一致，未把 Kayce 写成另一档节目名）；男声代笔主语 Muji、对象 Alex（:239 "writing her lines word for word"，md 一致）；barometer 的是 Alex 的兴奋（:287 "her excitement is a barometer for our virality"，md 一致，未写成 Sofia 的）；可质疑处2 归属见编条③已修。其余逐块动词主语/受事与原文一致，无归属反转。

修正（就地已改，均为原文有据）：

1. 概览字符数：原「约 18,796（text/ 提取件，约 3,229 词）」→现「18,286（text/ 提取件，3,229 词）」（真值 len=18,286、split=3,229，python 实测；提示级，已修）；块数取舍「约 3,229 词」→「3,229 词」、「结尾九环」→「结尾十二环」（实际 12 块；提示级，已修）。
2. 可质疑处2：原「都由 Sofia 单方判断」→现分开标注 Muji 自述（:236 tells me that he wrote…）与 Sofia 推广判断（:239 could not have come from…）（归属错误，阻断级，已修）。
3. 原句6为什么：原「数字此前从未存在…叙述在这一刻完成权重转移」→现「数字在此前未曾出现…权重在这一刻转移」（:105 "It’s the first time we have real numbers, and the first time we’re being evaluated on quantifiable performance, not office drama or politics."，"从未存在"夸大 first time 语境；提示级，已修）。
4. 原句8中文理解+为什么：原「又学到这是拉动销量最好的办法…男性听众的占比也被点出；取舍由搭档拍板」→现删拉动销量直译、删「占比」误读（:175 "especially from our male demographic" 为销量来源限定非占比）、「拍板」改「以发誓口吻坚持难看的那张更好」（:175 "Alex swears the ugly one is better"，原文未定采用哪张）（提示级，已修）。
5. 原句10句子结构：原「done with 接动名词」→现「done with 接 doing 的动名词」（补字可读；提示级，已修）。为什么：原「热度被明说为派活的资本」→现「后续叙述才点明派活的原因（:199 because of how many eyes (and dollars) we bring）」（引语内无热度资本句，避免把续句写成块内明说；提示级，已修）。
6. 原句12句子结构：原「与并列系表句」残句→现「用 and 连接两个并列系表小句」（:287 "The internet is Alex’s playground and her excitement is a barometer for our virality."；提示级，已修）。
7. 一句话总结：原「利润计算随后」→现「数字与销量的验证随后」（原文验证词为 downloads/sales；提示级，已修）。

R4：12 块逐块人判——块1 moving targets、块2 name-drop 删留、块3 自营剪辑毫秒、块4 工时流程、块5 营销数据、块6 real numbers 换挡、块7 laser focused 转执念、块8 证件照周边、块9 means everything、块10 拒绝 deliverables、块11 male gaze 遍布、块12 playground/barometer，均「是」在讲这句引语；逐块追问动词主语/受事（make us targets 的我们、he thinks we should edit、we stitch、Alex uploads、pour…into marketing、look at each other、turns our drive into obsession、Alex swears、hearing this from her、We tell Dave、Muji is all over、her excitement is a barometer）与原文一致。块5、块10 的引语外邻域（65/35 构成、eyes/dollars 原因）已在论证结构/就地修正中标明，不属错位。

结论：阻断 1（可质疑处2 归属混并，1 处）；提示 8（字数约数差 510、九环计数、从未夸大、拉动直译、占比误读、拍板外推、done with 残句、利润外推、及并列残句共 8 类文字）。改后 bash scripts/chapter.sh EXIT=0。
