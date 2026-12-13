# ch18 R3 对账

素读 8 条复验全命中（anchor[start:end]==anchor，见 1-suread.json）。逐条对 md：

- S1 连帽衫赚一百万、两人只分 5% 花红（text/ch18_chapter_seventeen.txt:14 "Barstool makes a million dollars off the hoodie, while we take home a bonus of 5 percent, split two ways"）→ 原句 1。一致。
- S2 年薪 75,000 涨至 100,000（:14 "Our $75,000 base salary has been increased to $100,000"）→ 原句 1、论证结构。一致。
- S3 Ohio State 五万发言被合同禁止（:26 "we’ve already been offered $50,000 from Ohio State"）→ 原句 2。一致。
- S4 Simon & Schuster 四十万买书被合同禁止（:26 "a book deal offer we get from Simon & Schuster for $400,000"）→ 论证结构证据表。一致（块外转述，未切块）。
- S5 Bruce 属 LeBron 法律团队（:38 "He’s on LeBron James’s legal team"）→ 原句 5。一致。
- S6 Peter 打印 Harvard 两位创始人资料包（:54 "a packet Peter printed out for us from two Harvard grad founders"）→ 论证结构、论证脉络。一致（块外转述）。
- S7 Alex 父衰退期丢冰球电视制片人工作（:96 "her dad losing his job as a hockey TV producer during the recession"）→ 原句 7。一致。
- S8 Crompton 安全词源于初见签租后酒吧（:164-167 "name of the bar we went to after signing the lease the day we met"；"Crompton,” she says"）→ 原句 11、论证结构。一致。

- 漏：无阻断。块外保留均已账面化：UNWELL 词源（:14 Morgan Stanley "I’m unwell" / Coachella）已进 S1 邻域转述；全网走红纹身与旗帜（:17 "#DADDYGANG ass tattoos"）、$2,500 花红与现金 IOU（:20）、$20,000 给母亲（:23）、禁开自有社交账号与 TikTok 十视频（:29）、三家经纪方 preliminary meetings（:35）、projected $11 million（:42）、9:00–7:00 日程（:57）、artist house 客册（:60-66）、Sofia 童年创伤清单（:75-78）、黑暗同室刷 Reddit（:103-112）、男性目光与 "spoiled fembots"（:118-127）、删 Reddit（:145）、姐妹画与 Framebridge 15% 码（:152-158）均在论证结构/脉络转述，未逐句切块（概览「块数取舍」已明示按句界拆分、对话单行不足 30 词不成块）。:87-90 "Werewolves… Lokepub" 为页眉杂讯，md 未入，正确剔除，不计漏。

- 编：概览章节定位原「紧接上一章在 Raya 遇见 Peter 并已决定用化名正式推出之后」——跨章核（只读取证）：Raya 遇 Peter 在 text/ch15_chapter_fourteen.txt:11 "I match with a guy named Peter on Raya over the holidays"，用化名推出在 text/ch16_chapter_fifteen.txt:75 "We wait for our Valentine’s Day episode to hard-launch his alias on the show"，ch17 实为开除 Muji 章（text/ch17_chapter_sixteen.txt:11 "We gotta fire Muji,” Alex decides"；:14 Tribeca 新公寓；结尾 :126 Muji 离场）。原定位把 ch15/ch16 事件误挂为「紧接上一章」(ch17)，属时序/承接编造，已改指 ch17 开除 Muji 并注明 Peter 线为更早章节（见修正 1）。「Part II 后段」与本章位置不冲突，未动。余：概览/总结「姐妹画」系原文 :152 "it feels like we’ll be sisters forever" 后共画（:152 "grab a blank canvas and begin to paint"）的有据比喻，不判编；「网红统治」系 "cult of personality"（:35）转述已核；$11M 系 :42 "projected $11 million" 非编。

- 错：块 9 中文理解原「失去我对她们友谊的独占奉献」——原文 text:139 "her anxiety over losing my singular devotion to our friendship"，our 指 Sofia+Alex 两人共同友谊，「她们」第三人称复数归属错，属受事/归属错，已改「我们友谊」（修正 2）。其余施事回原文核：makes/take home（块1）、contracts allow（块2）、consensus/execute（块3）、take meetings/flies/asks（块4）、asks/shows up/spamming（块5）、listens/making sure（块6）、tells losing（块7）、tells mentioning（块8）、sense/anxiety（块9，除上述归属外）、staying together（块10）、prompts ask/decide to pick（块11）——md 归属一致。Alex 焦虑归因在可质疑处 3 已标单方推断（原文无 Alex 完整表述），正确，不补写 Alex 口头解释。Dave/Barstool 一侧缺席已在可质疑处 1 标明。

修正（就地已改，均为原文有据）：
1. 章节定位（md:12）：原「紧接上一章在 Raya 遇见 Peter 并已决定用化名正式推出之后」→现「紧接上一章搬入 Tribeca 新公寓后决定开除 Muji 之后（Peter 线已在更早章节经 Raya 相识与用化名推出落地）」；依据 ch15:11、ch16:75、ch17:11/:14/:126；阻断级时序错，已修。
2. 原句 9 中文理解（md:138）：原「我对她们友谊的独占奉献」→现「我对我们友谊的独占奉献」（原文 text:139 "my singular devotion to our friendship"）；阻断级归属错，已修。
3. 概览字数（md:13）：原「约 12,827（text/ 提取件，约 2,257 词）」→现「12,827（text/ 提取件，2,257 词）」；块数取舍行（md:15）「约 2,257 词」→「2,257 词」；数值虽与真值一致但带「约」，提示级，已修（python 实测 len=12827 split=2257）。
4. 词汇表两条例句截断未改，判未核（见下）：purposefully（md:194）例句止于 "vs."（原文 text:148 "how much she’s upset vs. how much she’s sick of the noise"）、schedule（md:235）例句止于 "9:00 a.m."（原文 text:57 "schedule—9:00 a.m. start, 7:00 p.m. stop"）——是否为可接受截断未核，未改，列未决项。

R4：11 块逐块人判——块1 连帽衫一百万对 5% 花红、块2 企业扩张被合同堵、块3 共识对战争策略、块4 州外律师阵仗、块5 Bruce 不急迫胜出、块6 Alex 只听不深挖、块7 父亲失业邻居找活、块8 剪草坪发脾气不展开、块9 变好触发焦虑（除归属已修外）、块10 留在一起重于 IP、块11 安全词预案，均「是」在讲这句引语；逐块追问动词主语/受事（makes 主语 Barstool、allow 主语 contracts、execute 主语 we、asks 主语 Bruce、listens 主语 Alex、tells 主语 she、sense 主语 I、pick 主语 We），与原文一致，未见引语外上下文误植。

结论：阻断 2（章节定位时序错 1 处、块9 our 归属错 1 处）；提示 1 类 3 处文字（字数约数：字符数行 1 处 + 词数 2 处）已修。未决项 1 类：词汇表两条截断例句未核（purposefully、schedule）。改后重跑 bash scripts/chapter.sh（不接管道）确认退出码。
