# ch03 R3 对账

素读 8 条复验全命中（anchor[start:end]==anchor）。逐条对 md：

- S1 三人同住（text/ch03_chapter_two.txt:6 "me, my mom, and Tom move in together"）→ 块1。一致。
- S2 Tom 来自 New Zealand、把 Sofia 当女儿（:10 "from New Zealand with an accent and surfer look... treats me like his daughter"）→ 论证结构与词汇表。一致（块外，证据表已写）。
- S3 扔整盘进垃圾桶/水槽摔碎（:20 "throws my entire plate in the garbage; ... breaks it in the sink"）→ 块3。一致。
- S4 开到影院又调头回家（:29 "gets all the way to the theater only to suddenly whip the car around"）→ 块4。一致。
- S5 催吐数月母亲浴室撞见（:99 "continue the habit for a couple months until my mom walks in on me in the bathroom"）→ 块外，词汇表例与论证结构已引、现改为「块外保留」标注。一致。
- S6 星期二电影夜母亲四月孕（:111 "movie night on a Tuesday. My mom is four months pregnant"）→ 论证结构证据表。一致（块外）。
- S7 十三岁治疗师 Charlotte 环节提见亲生父亲（:123 "potential to meet my real dad during a therapy session with... Charlotte. I'm thirteen"）→ 论证结构。一致（块外）。
- S8 Happy Sumo 对坐、妈妈翻译、Joaquin 来自西班牙不会英语（:130 "We meet at Happy Sumo... as Joaquin is from Spain and speaks no English"）→ 概览/一句话总结。一致。

- 漏：无阻断。中段「拨号搜 anorexia / Barnes & Noble 买 Perfect / 母亲烂牙劝阻停手」（:84/:87/:108）md 块外保留且在词汇表/论证结构有痕，现已在可质疑处标明取舍与年份未核。
- 编：原 md 一句话主旨「直到十三岁那晚在车里哭着喊出『我会没事的』」——原文是回程车上母亲说 Grandma 那句、Sofia「I will be okay」是内心接纳（TAIL 段 "I feel like I've been shown the truth: I will be okay"），非喊出、非当晚在车里对父亲。已改为「与亲生父亲见面后、在回程车上哭着接受外婆那句…」。同处「结尾见亲生父亲时…眼泪」同步修正为回程时。另 :106「wishful 的好奇」无引语支撑，已改「少女的好奇」。
- 错：无主语/数字/时序矛盾。块2 餐桌规矩、块5 幸福归因（原文 "My mom's never said it, but her happiness depends on me" 已标可质疑）、块7 催吐 sensation、块8 hypervigilant——动词主语回原文均一致。块3 原文先 "well-intentioned at first" 再升级，md 已补此序。

R4：8 块逐块人判——块1 蜜月/cling、块2 餐桌 nitpicks/scowls、块3 蔬菜升级摔盘、块4 后座插嘴、块5 幸福系于我、块6 Letting Ana Go 反作用、块7 催吐身体感、块8 开披萨盒警觉，均「是」在讲这句引语；归属（Tom 摔、Sofia 插嘴、妈妈归因）与原文一致。

结论：阻断 1（主旨把回程内心接纳写成当晚喊出）已修，另修 wishful 无据 1 处提示；改后 bash scripts/chapter.sh EXIT=0。
