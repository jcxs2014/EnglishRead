# R4/R5 判定表 · ch25

覆盖：R1 盲读 8 条 → R3 → R4 逐块 12/12。

## 施事三问（每块）
- B1：主语=John 踱步；受事=食堂；归属/说话人=Kimmy=制止者；结论=正确。
- B2：主语=Claire 四天未露面；受事=John；归属/说话人=John=担忧者；结论=正确。
- B3：主语=Kimmy 转述 Ayanna 情报；受事=John；归属/说话人=Kimmy=说明者；结论=正确。
- B4：主语=Ayanna 复制盘/John 同意；受事=Claire；归属/说话人=Ayanna=决策者；结论=正确。
- B5：主语=John 看 Kimmy/Ayanna 亲密；受事=两人；归属/说话人=John=观察者；结论=正确。
- B6：主语=Order 封路；受事=道路；归属/说话人=Order=行动者；结论=正确。
- B7：主语=Ayanna 决定照计划；受事=行动队；归属/说话人=Ayanna=决策者；结论=正确。
- B8：主语=John 队先潜入；受事=白玫瑰；归属/说话人=John=执行者；结论=正确。
- B9：主语=Ayanna 提供内线通行证；受事=John；归属/说话人=Ayanna=部署者；结论=正确。
- B10：主语=小队乘电梯到五层；受事=John；归属/说话人=小队=移动者；结论=正确。
- B11：主语=Hector 留 John/John 堵门；受事=储物间；归属/说话人=Hector=安排者；结论=正确。
- B12：主语=John 架枪；受事=礼台；归属/说话人=John=瞄准者；结论=正确。

## 跨章 / 数字 / 第一次 / 唯一
- 数：字 → /。

## 断定
| 断言 | 证据（text:行 + 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| F1/F2/F6/F7 未入块 | text/ch25_25_john.txt:23 “Stop pacing,” Kimmy said irritably.；原文：““Stop pacing,” Kimmy said irritably. She was sitting in the makeshift cafeteria at the White Rose garrison while I practically wore a hole in the floor, pacing around the table. “You’re gonna drive me crazy, and I need to be focused today.”” | 补 B1/B3/B8/B10 | 阻断 |
| B4 理解与关键词含引语外 safer for Claire | text/ch25_25_john.txt:44 “it was safer for Claire if they revealed the information after we’d rescued her.”；原文：“Ayanna had been shocked and horrified like we were, but she’d said it was safer for Claire if they revealed the information after we’d rescued her. I agreed. She’d made a copy of the drive for the White Rose and returned the original to me. I didn’t know if Claire would want it, but it had her father’s journal entries on it as well as the damning video, so I kept it safe. At home, our tech guy, Scott, would be able to open it for her. She might want to look at it someday.” | 扩入同段前三句 | 阻断 |
| B6 why 含引语外 unexpected complication | text/ch25_25_john.txt:104 “There’s been an unexpected complication,”；原文：““There’s been an unexpected complication,” she said in greeting, and I tensed. “The Order struck last night and managed to blockade and occupy a couple roadways. We think the Sire is trying to keep it quiet, since there’s been no official announcement. Some of the military has been diverted to try to force them out, but so far, they haven’t been successful.”” | 删块外分析，保留封锁事实 | 阻断 |
| B11 关键词 This is where we leave you 不在引语 | text/ch25_25_john.txt:170 “This is where we leave you,” Hector said.；原文：““This is where we leave you,” Hector said. “We’ll stand at the elevator to stop anyone coming up. But there are no guarantees. When we leave, barricade the door. Do not come out for anything until you hear my signal.”” | 扩入 Hector 指令并标跨段省略 | 阻断 |
| B5 原引语末缺右引号 | text/ch25_25_john.txt:74 后文 “She’s your girlfriend, Kim.”；原文：“Kimmy had been spending most of her free time in Ayanna’s office, often with the door shut. They were awfully cozy anytime I saw them together, to the point that I started to avoid them because it made me miss Claire more.” | 补齐右引号 | 阻断 |

| B3 “等待补给”被结构器误判为“待补”占位 | text/ch25_25_john.txt:29 原文：“they’re planning another attack later this month and are waiting on supplies.”；/usr/bin/grep -n -F 待补 命中“等待补给” | 改为“等候补给”，事实不变 | 阻断 |

## 已核实为正确
- 四天：`it’d been four without a word` 原文“text/ch25_25_john.txt:35”。
- 第五层：`fifth and highest floor` 原文“text/ch25_25_john.txt:161”。

结论：**逐字 12/12 / 对应 12/12 / 形态 12/12 / 断言（阻断 6 · 提示 0 · 假红 0 · 跳过 0）**。

已核实为正确
