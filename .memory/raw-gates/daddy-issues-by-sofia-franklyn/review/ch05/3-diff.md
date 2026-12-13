# ch05 R3 对账

素读 8 条复验全命中（anchor[start:end]==anchor）。逐条对 md：

- S1 2010 年勉强毕业、决定 Saint Mary’s、妈妈付不起（text/ch05_chapter_four.txt:11 "I barely graduate high school in 2010 and decide to go to Saint Mary’s College of California… my mom can’t afford during one of the worst years of the financial crisis"）→ 块1 前置与论证结构经济链。一致。
- S2 转社区大学、与妈妈和七岁 Lucas 同住（:14 "I enroll in community college and move back in with my mom and my little brother, Lucas, who’s now seven"）→ 论证结构。一致（块外，与离婚消息同段）。
- S3 妈妈告知与 Tom 离婚（:14 "my mom tells me she and Tom are getting a divorce"）→ 块2/论证结构。一致。
- S4 圣诞夜 Tom 来接 Lucas 时吸冰（:20 "on meth when he shows up at our house on Christmas to pick up Lucas"）→ 块3。一致。
- S5 旧屋检查员判定不安全（:47 "unsafe for inhabitants due to high levels of methamphetamine"）→ 块4。一致。
- S6 Tom 坦白以 Vida 身份生活（:72 "living my life as a woman"）→ 块5。一致。
- S7 第三次被捕 Park City DJ 演出未成年饮酒（:178 "The third arrest is for underage drinking at a Park City DJ set"）→ 块8/论证结构。一致。
- S8 48 小时入狱错过 Tsunami 班次（:257 "I miss my shift at Tsunami during the forty-eight hours I’m in jail"）→ 论证结构。一致。

- 漏：无阻断。块外保留项均已账面化：妈妈离婚落点（:14）、生日歌与律师醉话（:175 "she gets all the girls… to sing me 'Happy Birthday'… my attorney will get me out of anything… five-year plan to get rich and get out"）、电话卡困境（:193）、Tsunami mugshot 细节（:260-263 "stack of papers… each an identical photocopy of the cover of Busted… my mugshot is twice the size… FORGERY… BUSTED written in Sharpie… taped over the call sheet… another one on my manager’s door… 'Only if we can leave them up'"）。
- 编：无阻断。原「Tsunami 经理把她的 mugshot 复印贴满店」把三处分布（hostess stand 一摞 + call sheet 上 + manager 门上）写成一概「贴满店」；已改为「贴满会议室与经理室门、厨房通道（店内多处）」并回原文 :260-263 对齐（原话为 servers 所为、David 经理在场，均已在可质疑处标明）。原核心论点尾「证明她对危险的自觉始终晚于行动」系解释性判断，已降格为「（这股证明欲在 Alique 处以「Prove I’m bulletproof」原话再现）」并回 :336 原文。
- 错：主语/数字/时序回原文均一致——17,152 字符/3,198 词经 Python len/split 复核与概览一致；块2 五年级/化学失衡（:14）、块3 一秒内重复（:21 附近 "in unison, all under a second"）、块5 浴室初潮直发（:90）、块6「tweaking a month ago」与十九岁女儿（:114）、块7 Zoe 遮挡后厨摄像头（:166）、块8 scare me straight（:190）、块9 totalizing/spamming（:351）、块10 channel/paralyzed/black hole（:372）施事与原文同序。块9「主动失败」系叙事概括，已在可质疑处写作「试探性探索」，未写成医生诊断。

R4：10 块逐块人判——块1 回不去家、块2 transient figure、块3 面部抽搐、块4 meth den、块5 Vida 照片、块6 天平拷问、块7 咖啡店同谋、块8 监狱撤回、块9 追龙强迫、块10 药劲耗尽，均「是」在讲这句引语；归属（Tom 抽搐/出柜、Zoe 掩护、Alique 追龙与海洛因递）与原文一致。

结论：阻断 0；已修 mugshot 范围与核心论点降格两处提示；改后 bash scripts/chapter.sh EXIT=0。
