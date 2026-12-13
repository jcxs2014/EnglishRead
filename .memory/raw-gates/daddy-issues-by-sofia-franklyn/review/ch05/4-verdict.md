# ch05 判定表

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 2010 毕业、Saint Mary’s 付不起 | text/ch05_chapter_four.txt:11 "I barely graduate high school in 2010 and decide to go to Saint Mary’s College of California… can’t afford during… financial crisis" | 一致 | 阻断0 |
| 感恩节回不去、无未来 | text/ch05_chapter_four.txt:11 "When Thanksgiving break hits and I can’t afford to go home, I realize there’s no future here…" | 一致 | 阻断0 |
| 五年级「生病/化学失衡」、离婚不退缩 | text/ch05_chapter_four.txt:14 "enroll in community college… Lucas, who’s now seven… getting a divorce… I don’t flinch… transient figure cycling in and out of rehab… 'sick'… chemical imbalance… called 'addiction'" | 一致 | 阻断0 |
| 圣诞夜接 Lucas 吸冰、面部抽搐 | text/ch05_chapter_four.txt:20 "on meth when he shows up at our house on Christmas to pick up Lucas"；:21 "his face morphs… tongue protrudes… in unison, all under a second… miss in a blink" | 一致 | 阻断0 |
| 旧屋 meth den、检查员判定 | text/ch05_chapter_four.txt:47 "full-blown meth den… 'unsafe for inhabitants due to high levels of methamphetamine'" | 一致（mugshot 范围已改精确，见下） | 提示（已修） |
| Vida 照片、浴室初潮直发 | text/ch05_chapter_four.txt:90 "I recognize the bathroom where I had my first period and spent hours straightening my hair… him, or her… Vida… flexing her calves… red blunt-cut wig" | 一致 | 阻断0 |
| 天平拷问（一个月前 tweaking） | text/ch05_chapter_four.txt:72 "living my life as a woman"；:114 "I weigh all of his answers against the fact I saw him tweaking a month ago… nineteen-year-old daughter… true self" | 一致 | 阻断0 |
| Zoe 遮挡摄像头、窗口卖毒 | text/ch05_chapter_four.txt:166 "She covers for me when I get caught shoplifting tampons and eyelash curlers… lets me sell coke… out the drive-through window… obscuring the backroom camera" | 一致 | 阻断0 |
| 监狱「不再有趣」、第三次被捕 Park City | text/ch05_chapter_four.txt:175 "sing me 'Happy Birthday'… my attorney will get me out of anything"；:178 "third arrest… underage drinking at a Park City DJ set… forty-eight hours"；:190 "scare me straight… not funny or cute anymore… impossible life I’ve created" | 一致 | 阻断0 |
| Alique 追龙、海洛因 comedown、冲回车 | text/ch05_chapter_four.txt:312 "palm-sized square of aluminum foil"；:336 "Prove I’m bulletproof"；:351 "chasing the dragon… totalizing and insatiable, spamming my brain… more and more and more"；:366 "It's heroin"；:372 "channel what’s left of my high… paralyzed… black hole of fear. I start to have scary thoughts" | 一致 | 阻断0 |

取证命令：/usr/bin/grep -n "barely graduate\|community college\|getting a divorce\|on meth when he shows up\|unsafe for inhabitants\|living my life as a woman\|third arrest\|forty-eight hours\|Tsunami\|rehab\|tweaking a month ago" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch05_chapter_four.txt" → :11/:14/:20/:47/:72/:114/:178/:257 全部命中，退出码 0。另 grep mugshot/Heroin/comedown → :260/:336/:351/:366/:372 命中。

逐字：10 块 segment_miss 0。对应：10/10。形态：non-fiction 画像合（H1「05. Chapter Four」、块数 10 在 [5,12] 内、子项同众数）。断言：阻断 0；提示 2（mugshot 范围、核心论点降格）已修，余阻断 0。

## 已核实为正确
- 「Prove I’m bulletproof」原文 :336 在 Alique 处「I want to try it all, and survive it. Prove I’m bulletproof.」语境，md 核心论点现写「这股证明欲在 Alique 处以原话再现」正确，不得改回「自觉晚于行动」类结论。
- 生日歌（:175 "she gets all the girls in our block of cells to sing me 'Happy Birthday'"）与律师醉话（:175 "my attorney will get me out of anything"）均在第二次被捕段落，md 块8「前面 Zoe 唱生日歌、醉话律师万能」时序正确，不得挪到第三次。
- Tsunami mugshot 原文 :260-263 是「hostess stand 上一摞 photocopy + call sheet 上一张 + manager 门一张」，且为 server 所为（David 经理在场笑称「Only if we can leave them up」）；md 现写「分布三处、店内多处」正确，不得写回「经理贴满店」。
- Alique 处原文 :288-306 是 Sofia 停在 Alique 公寓附近、与男友（drug dealer）同住，md 可质疑处「从 Alique 的公寓跑掉」与论证结构「Alique 处」均对，不得改成「Alique 家」类亲属误指。
