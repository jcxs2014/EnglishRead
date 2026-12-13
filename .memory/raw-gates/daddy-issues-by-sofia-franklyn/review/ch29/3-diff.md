# ch29 R3 对账

素读 8 条复验：锚点均为原文逐字（`1-suread.json` check「anchor[start:end]==anchor 逐条通过」）。原文真值 python 实测 len=3642、split=681（3,748 为 UTF-8 字节数）。逐条对 md：

- S1 Sarah 国际婚介所、勉强同意第一次约会（text/ch29_chapter_twenty_eight.txt:11 原文 "I meet a man through my friend Sarah, who works for an international matchmaking service. I reluctantly agree to a first date."）→ 论证结构引入行。一致。
- S2 Tribeca Fouquet's、住欧洲来自美国、在金融业工作（:14 "We meet at Fouquet’s in Tribeca, where I get his story. He lives in Europe but is from America; he works in finance"）→ 原句 1。一致。
- S3 几天后短信 housewarming gift、坚持停两秒或留门卫（:14 续 "until he texts me a few days later saying he has a “housewarming gift.”"；:20 "He’s persistent."；:23 "I’ll literally just stop by for two seconds and give it to you. Or I can leave it with your doorman."）→ 论证脉络已转述。一致。
- S4 豪华高层换成 prewar co-op（:17 "I’ve traded the luxury high-rise for a prewar co-op."）→ 原句 2。一致。
- S5 公交站坐谈、公交一辆接一辆仍继续谈（:47 "We sit at the bus stop and talk. Each time a bus pulls in and lets people off, I think we’ll say our goodbyes, but we don’t. Bus after bus, we keep talking."）→ 原句 3 + 证据表楼下见面行。一致。
- S6 第一版童年书、妈妈几乎每天读（:56 "a first-edition copy of my favorite childhood book, The Missing Piece Meets the Big O by Shel Silverstein. I remember telling him about it on our dinner date, how my mom read it to me nearly every day"）→ 原句 4。一致。
- S7 抱别后已发 ChatGPT 分析链接（:83 "he’s already texted a link to a ChatGPT analysis—What does it mean when a girl tells you her favorite childhood book?"）→ 块数取舍行明示未单独切块（短段）。一致（取舍已账面化）。
- S8 三十二岁第一次真正坠入爱河（:87 "When I fall in love for real for the first time at thirty-two my whole system cracks wide open."）→ 原句 6 前置语境、证据表当下自述行。一致。

- 漏：无阻断。块外保留均已账面化：西装公文包楼下等与拥抱低头（:35 "I find him outside in a suit and tie holding a briefcase to match. I give him a hug and awkwardly look down at the sidewalk."）、指公交站（:41 "I point to the bus stop in front of me without thinking."）、无门房步梯房（:26 "No more doorman in my East Village walk-up, baby."）、绘本内引文（:71 "“You cannot roll with me,”"；:77 "“but perhaps you can roll by yourself.”"）、拥抱告别留吻（:65 "We hug goodbye, saving our kiss for a date in the future"）、翻书与 ChatGPT 链接（:68、:83）均在概览/论证结构转述；七块长引语已按句界截取，不跨段缝合。

- 编：原概览「约 3,748（约 681 词）」已改精确 3,642（681 词，len/split 真值；3,748 为字节数，作字符数系混淆，提示级口径已修，见下「提示」）。「袖珍公寓」「能读懂她／最先记住」「多年后」「全书的矛盾」均无原文支撑，已删改（各归阻断／提示，见 R4 与下修正）。余跨章承接语（Part III 续章）只置概览定位，未写成本章事件，不构成编造。

- 错：施事回原文——委婉停留两秒的施事是他（:23 "just stop by for two seconds and give it to you" 主语 I=他）、留门事由是 Sofia 无门房步梯房（:26）、穿西装公文包等她的是他（:35 "I find him outside in a suit and tie holding a briefcase"）、指公交站的是 Sofia（:41 "I point to the bus stop"）、绘本教义是 Sofia 晚餐时对他说而非他对她说（:59 "I told him"）、面具剥落主语是爱（:90 "It’s the kind of love that strips me of all my masks"）。md 原「她在楼下以西装公文包迎接」与「说她在晚餐时提过」两处施事／说话人错已改（阻断级）；余归属一致。

修正（就地已改，均有原文逐字依据）：
1. 概览字符数：原「约 3,748（text/ 提取件，约 681 词）」→现「3,642（text/ 提取件，681 词）」；块数取舍行「本章约 681 词」→「本章 681 词」（真值 len=3,642、split=681；3748 字节数误作字符数，提示级，已修）。
2. 一句话主旨：原「躲在袖珍公寓楼下不肯散…头一次承认…能读懂她、最先记住她童年书的人」→现「在刚换的公寓楼下公交站不肯散…她承认自己已习惯…记住她童年书的男士」（:14 逐字 "He lives in Europe but is from America"、:56 逐字 "I remember telling him about it on our dinner date"，无「袖珍／最先／能读懂她」字样；阻断级无据外推，已修）。
3. 核心论点施事：原「她在楼下以西装公文包迎接」→现「他穿西装公文包在楼下等她，她下楼相见」（:35 逐字 "I find him outside in a suit and tie holding a briefcase to match."，穿西装持公文包者为他；阻断级施事错，已修）。
4. 证据表礼物行：原「说她在晚餐时提过妈妈每天读这本书」→现「原文记她记得曾在晚餐时对他讲过妈妈每天读这本书」（:56 逐字 "I remember telling him about it on our dinner date"，说话人是 Sofia 而非他；阻断级说话人错，已修）。
5. 论证脉络时序：原「坚持上门→住所下沉→楼下罕见面孔→…→时间跳跃（多年后三十二岁）」→现「晚餐后数日他发短信称有 housewarming gift 并坚持停留两秒交付（原文为插叙住所下沉与无门房）→楼下见面…→时间跳跃（三十二岁，原文未给间隔年数）」（:14 逐字 "until he texts me a few days later"、:17 换房句、:87 三十二岁句均无「立刻／多年后／罕见面孔」；阻断级时序编造＋提示级夸大，已修）。核心论点同步改「立刻切到」→「插叙」。
6. 证据表住所行方位：原「搬进 St. Mark’s 附近…」→现「搬进没有门房的 East Village 步梯房」（:17 逐字 "No more hiding in the sky when you’re on St. Mark’s."、:26 逐字 "No more doorman in my East Village walk-up, baby."，未写新住址在 St. Mark's 附近；提示级方位无据，已修）。
7. 原句 1/3 中文理解代词：原「她们在 Tribeca」「她们坐在公交站」→现「他们在 Tribeca」「他们坐在公交站」（:14 逐字 "We meet at Fouquet’s"、:47 逐字 "We sit at the bus stop"，We 指二人而非两位女性；提示级重字／代词误，已修）。
8. 原句 2 中文理解与为什么：原「这是她把整个生活接地气的物理化身…当你身处 St. Mark’s 时就是这样」+「把旧地址钉成旧生活的塔顶」→现「这是她把整个生活落地的物理化身…住在 St. Mark’s 一带时，她不再需要躲在高空里」/「指旧住处 St. Mark’s 一带不再需要躲在高空」（:17 逐字 "In a physical manifestation of me grounding my entire life"、"No more hiding in the sky when you’re on St. Mark’s."；阻断级译法错误，已修）。
9. 原句 3 清单计数与译法：原「列出四项」「批准、兴趣、需求与欲望」→现「列出三项」「批准、兴趣与需要和想要」（:47 逐字 "my approval, my interest, my needs and wants" 为三项、needs and wants 为需要和想要拆开、非需求与欲望；阻断级数字错＋提示级译法，已修）。
10. 原句 5 中文理解残句：原「这是我妈妈表达方式」→现「这是我妈妈的一种说法」（:59 逐字 "was my mom’s way of saying"；提示级残句，已修）。
11. 原句 7 为什么范围：原「把全书的矛盾写成…」→现「把本章的矛盾写成…」（:90 逐字 "Mine starts with the story my mom told me."、:93 "A contradiction from the start." 仅本章收束；提示级外推，已修）。

R4：7 块逐块人判——块1 Fouquet's 晚餐人物登记、块2 落地换房、块3 权威与缪斯公交站、块4 第一版绘本、块5 独立女性宣传、块6 面具剥落、块7 engine 起源收束，均「是」在讲这句引语；逐块追问动词主语/受事（get his story 施事 I 受事 his story、traded 施事 I 受事 luxury high-rise 并 for prewar co-op、used to being 施事 I、told him 施事 I 受事 him、strips me of 施事 love 受事 me、propelled/held 施事 engine 受事 me），与原文一致；无块外上下文误入。

结论：阻断 6 项（主旨无据外推、施事反转、说话人错、时序编造、译法错误、数字四项错）已修；提示 6 项（字数约数含字节数混淆、St. Mark's 附近方位、她们代词 2 处并作 1 项、残句、全书外推、needs 译法）已修。改后 bash scripts/chapter.sh EXIT=0。
