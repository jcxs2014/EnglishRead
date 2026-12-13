# ch29 判定表

| 断言 | 证据（章:行+逐字） | 结论 | 档位 |
|---|---|---|---|
| Sarah 国际婚介所、勉强同意第一次约会 | text/ch29_chapter_twenty_eight.txt:11 "I meet a man through my friend Sarah, who works for an international matchmaking service. I reluctantly agree to a first date." | 一致 | 阻断0 |
| Fouquet's 晚餐、住欧洲来自美国、金融业、天才、白 T 背心不如 Peter 精致（块1） | text/ch29_chapter_twenty_eight.txt:14 "We meet at Fouquet’s in Tribeca, where I get his story. He lives in Europe but is from America; he works in finance and is a genius. He’s not as polished as Peter, wearing a simple white tee and vest." | 一致（「她们」代词已改「他们」，提示已修） | 提示已修 |
| 豪华高层换成战前合作公寓、St. Mark's 不再躲高空（块2） | text/ch29_chapter_twenty_eight.txt:17 "In a physical manifestation of me grounding my entire life, I’ve traded the luxury high-rise for a prewar co-op. No more hiding in the sky when you’re on St. Mark’s." | 原「接地气／塔顶／钉住旧住所」译法与方位无据，已改「落地／指旧住处一带」 | 阻断已修 |
| 他坚持停两秒交付或留门卫、Sofia 无门房步梯房（块外转述） | text/ch29_chapter_twenty_eight.txt:23 "I’ll literally just stop by for two seconds and give it to you. Or I can leave it with your doorman."；:26 "No more doorman in my East Village walk-up, baby." | 一致（施事：他停两秒／留门卫，Sofia 无门房） | 阻断0 |
| 他穿西装公文包楼下等、Sofia 下楼拥抱指公交站（论证结构） | text/ch29_chapter_twenty_eight.txt:35 "I find him outside in a suit and tie holding a briefcase to match. I give him a hug and awkwardly look down at the sidewalk."；:41 "I point to the bus stop in front of me without thinking." | 原「她以西装公文包迎接她」施事反转，已改「他穿西装公文包在楼下等她，她下楼相见」 | 阻断已修 |
| authority 与 muse、批准清单三项、公交站坐谈续谈（块3） | text/ch29_chapter_twenty_eight.txt:47 "I’m so used to being both the authority and the muse in romantic relationships, everything premised on my approval, my interest, my needs and wants. But this seems different. We sit at the bus stop and talk. Each time a bus pulls in and lets people off, I think we’ll say our goodbyes, but we don’t. Bus after bus, we keep talking." | 原「四项」「需求与欲望」与原文三项不符，已改三项／需要和想要；英文原句内「她们」已改「他们」 | 阻断已修 |
| 第一版童年书、妈妈几乎每天读、孤三角形自足（块4） | text/ch29_chapter_twenty_eight.txt:56 "It’s a first-edition copy of my favorite childhood book, The Missing Piece Meets the Big O by Shel Silverstein. I remember telling him about it on our dinner date, how my mom read it to me nearly every day, the story of a lonely triangle trying to find a shape to complete it only to learn it’s already whole on its own." | 一致（说话人是 Sofia 而非他，原证据表「说她在晚餐时提过」已改） | 阻断已修 |
| 教义是 Sofia 晚餐对他说、独立女性宣传（块5） | text/ch29_chapter_twenty_eight.txt:59 "“It’s like the basis for how I view relationships,” I told him. “The point is that you can always rely on yourself, which I think was my mom’s way of saying, It’s okay you don’t have a dad, Sofia! You don’t need anyone! It was like independent-woman propaganda, I swear.”" | 一致（残句「妈妈表达方式」已改「妈妈的一种说法」，提示已修） | 提示已修 |
| 面具 cope 退路剥落、更幸福却 laid bare（块6） | text/ch29_chapter_twenty_eight.txt:90 "It’s the kind of love that strips me of all my masks, all my copes, all my outs. I am happier than I’ve ever been, but I am also laid bare. I still try to outrun it, but that doesn’t serve me now." | 一致 | 阻断0 |
| engine 双刃、起源是妈妈的故事、没爸爸却被深爱（块7） | text/ch29_chapter_twenty_eight.txt:90 "It’s the engine that’s propelled me forward as much as it’s held me back, like many of our origin stories do. Mine starts with the story my mom told me."；:93 "A girl without a dad but so deeply loved." | 一致（「全书的矛盾」外推已改「本章的矛盾」，提示已修） | 提示已修 |
| 抱别后他已发 ChatGPT 链接问女孩的童年书（块外转述） | text/ch29_chapter_twenty_eight.txt:83 "he’s already texted a link to a ChatGPT analysis—What does it mean when a girl tells you her favorite childhood book?" | 一致（概览块数取舍已明示未单独切块） | 阻断0 |
| 三十二岁第一次真正 falling in love、系统 cracks（结论前置） | text/ch29_chapter_twenty_eight.txt:87 "When I fall in love for real for the first time at thirty-two my whole system cracks wide open." | 一致（原「多年后」无据已删，原文未给间隔） | 阻断已修 |
| 字符数与词数真值 | text/ch29_chapter_twenty_eight.txt len=3642 split=681（python 实测；3748 为字节数） | 原「约 3,748（约 681 词）」已改「3,642（681 词）」 | 提示已修 |

取证命令：/usr/bin/grep -n "international matchmaking|Fouquet|traded the luxury|two seconds|doorman|Bus after bus|first-edition|ChatGPT|thirty-two|You cannot roll|A contradiction|basis for how" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch29_chapter_twenty_eight.txt" → :11/:14/:17/:23/:26/:47/:56/:59/:71/:83/:87/:93 命中，退出码 0；字符真值 python len=3642 split=681。

逐字：7 块 segment_miss 0（2-machine.json verdict ok）。对应：7/7 块「是」在讲本块引语，动词主语/受事与原文一致。形态：non-fiction 画像合（H1「29. Chapter Twenty-Eight」、7 块在本书 [5,12] 内、子项同众数，本章 681 词篇幅档属短段对话例外，概览已明示取舍理由）。断言：阻断 6 项（主旨无据外推「袖珍／最先」、施事反转、说话人错、时序编造「多年后／立刻」、译法「塔顶／接地气」、数字「四项」）已修；提示 6 项（字数约数含字节数混淆、St. Mark's 附近方位、她们代词 2 处并作 1 项、残句、全书外推、needs 译法）已修；未决项 0。

## 已核实为正确
- 「穿西装公文包在楼下等她的是他」原文 :35 "I find him outside in a suit and tie holding a briefcase to match."，md 现写「他穿西装公文包在楼下等她，她下楼相见」正确；不得把西装公文包主语改回 Sofia。
- 「绘本教义是 Sofia 晚餐时对他说的」原文 :56 "I remember telling him about it on our dinner date" 与 :59 "I told him"，现证据表「原文记她记得曾在晚餐时对他讲过」正确；不得把说话人改回他。
- 「面具剥落主语是爱」原文 :90 "It’s the kind of love that strips me of all my masks"，块6 中文理解「这是一种能剥掉我所有面具的爱」正确；不得写成 Sofia 自我剥除。
- 「字数真值」len=3642、split=681（3748 为字节数）；概览现写 3,642（681 词）正确。
