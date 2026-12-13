# ch16 判定表

| 断言 | 证据（章:行+逐字） | 结论 | 档位 |
|---|---|---|---|
| 回公寓汇报全程、以疏离证明无变化，恋爱可丢弃且次于天性（块1） | text/ch16_chapter_fifteen.txt:11 "giving Alex the rundown—where we went, what we did, what was said… I’m still twenty-eight, and all of this—Peter, dating, falling in love—is still disposable and secondary to my first nature, so Alex and I revert to our sleuthing" | 一致 | 阻断0 |
| 农贸市场 Peter 坦承来信求透明、Sofia 索看原文（块2） | text/ch16_chapter_fifteen.txt:23 "we were at this farmers market and he just said, ‘A girl texted me but nothing to worry about, just want to be transparent with you,’ and I obviously was like, ‘Thanks for telling me, now show me.’" | 一致 | 阻断0 |
| Sami 短信宣读、逐字读信只换名、Peter 先称正在交往者（块3） | text/ch16_chapter_fifteen.txt:35 "She texted him, Good luck with your new girl, assuming that’s why you ghosted me, you’ll be back soon enough."；:71 "read the texts she sent to Peter verbatim. We can just change her name to Becky or something… and change Diplo’s name to… Drake, and I’ll just say ‘a guy I’m seeing’… He doesn’t need a name yet." | 一致 | 阻断0 |
| 为告知 Alex 而焦虑、怕背弃默契（块4） | text/ch16_chapter_fifteen.txt:88 "But I also feel anxious about telling Alex—like even though it’s only for a few days, I’ll be abandoning her, bailing on a larger unspoken pact not to do things like this." | 一致（脉络「交代」近义提示，未改） | 提示未核 |
| 合伙世界男生不配真爱、最坏敌基督者，Peter 不合程序（块5） | text/ch16_chapter_fifteen.txt:91 "getting into business together means we can never have boyfriends. In our world, boys aren’t for real love or partnership, they’re suspicious, two-dimensional figures. At best they’re manipulative, covert brainwashers; at worst they’re the antichrist."；:94 "But Peter doesn’t fit this program." | 一致 | 阻断0 |
| Sami 为瑜伽教练、因老板性骚扰起诉公司；只勾搭数月非正式约会 | text/ch16_chapter_fifteen.txt:17 "Sami, and she was a yoga instructor at a studio but is suing the company for sexual harassment because of the founder—or maybe it was her boss? IDK"；:47 "they ‘never dated, just hooked up for a couple months,’ and that she was ‘crazy’" | 一致（三层转述链 Peter→Sofia→Alex，md 可质疑处已标单方） | 阻断0 |
| 等情人节推出化名 Suitman、Alex 开场介绍她在 app 认识他、盐湖城回溯开场 | text/ch16_chapter_fifteen.txt:75 "We wait for our Valentine’s Day episode to hard-launch his alias on the show."；:78 "So Sofia met SUITMAN on a dating app"—Alex tees me up；:81 "I’m in Salt Lake City, Utah. I’m sitting on the couch next to my mom. I’m severely depressed…" | 一致（证据表「遇见往事」措辞含糊，标提示未改） | 提示未核 |
| Peter 邀周末去 upstate、第一次同行、收行李先焦虑 | text/ch16_chapter_fifteen.txt:88 "When Peter invites me to spend the weekend with him upstate… I grab my leather duffel bag… It’ll be our first-ever trip together, which is big." | 一致 | 阻断0 |
| Peter 先抗拒出示短信后无奈出示；嫉妒短信与 Diplo 派对文本 | text/ch16_chapter_fifteen.txt:29 "He tried not to at first but knew that wasn’t an option."；:53 "Should I go to this party tonight? Diplo invited me but IDK if I want to go, which is kinda embarrassing." | 一致（块外转述，证据表已账） | 阻断0 |
| 章节定位承接语「紧接上一章 Raya 遇见 Peter」 | text/ch15_chapter_fourteen.txt:11 "I match with a guy named Peter on Raya over the holidays." | 一致（跨章承接，不得删） | 阻断0 |
| 章节定位「Part II 续篇」 | 全目录 /usr/bin/grep -rn "Part II" text/ 退出码 1 零命中（本章亦无） | 编辑定位语无原文依据，无反证 | 未核不改 |
| 概览字符数与词数 | text/ch16_chapter_fifteen.txt python 实测 len=4,215、split=766（纯标点 token 仅 :23 行尾 "”" 一个）；机检 counts.words=765 | 原「约 4,215（约 765 词）」两处已改「4,215（766 词）」 | 提示已修 |

取证命令：/usr/bin/grep -n "twenty-eight\|farmers market\|never dated\|Good luck\|Valentine\|SUITMAN\|Salt Lake City\|duffel bag\|upstate\|antichrist\|fit this program\|yoga instructor\|sexual harassment\|burner account\|dresses so nicely" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch16_chapter_fifteen.txt" → :11/:17/:23/:35/:47/:53/:75/:78/:81/:88/:91/:94 命中，退出码 0；字符真值 python len=4,215 split=766。

逐字：5 块 8 段 segment_miss 0（2-machine.json verdict ok，块词数 [42,40,48,32,47]）。对应：5/5 块「是」在讲本块引语，动词主语/受事与原文一致。形态：non-fiction 画像合（H1「16. Chapter Fifteen」、5 块在本书 [2,15] 硬门内、子项同众数，篇幅档建议 2–3 块属例外-md 已明示五拍取舍）。断言：阻断 0 条；提示 6 项（字数 2 处、注水三条删除＋underwear 释义、mentioned 降档＋guy jealous 置顶）已修 3 类；未核 2 项（Part II 短语、证据表「遇见往事」与脉络「交代」措辞，拿不准不改）；未决实质项 0。

## 已核实为正确
- 「紧接上一章在 Raya 遇见 Peter 之后」系跨章承接语，ch15 text:11 "I match with a guy named Peter on Raya over the holidays." 坐实；不得删承接或写成 ch16 本章事件。
- 「盐湖城沙发…被念成开场白」实质正确：:78 Alex 提词、:81 Sofia 自述盐湖城处境、:84 "And I’m off to the races"，md 证据表「私人回溯为节目供稿」归属正确；仅「遇见往事」四字含糊，标提示未改，不得据此整行删改。
- 「收拾去州北部的行李时先焦虑如何告诉 Alex」中 upstate 译「州北部」与 :88 "I don’t actually know what going upstate entails" 语境成立；不得改英文残留或删行李意象。
- 字数真值：len=4,215、split=766（python 实测，纯标点 token 仅 :23 行尾 "”"）；机检 counts.words=765 系剔除纯标点口径，差 1 须在证据文件双口径并记；概览现写 4,215（text/ 提取件，766 词）正确，不得回改 765。
