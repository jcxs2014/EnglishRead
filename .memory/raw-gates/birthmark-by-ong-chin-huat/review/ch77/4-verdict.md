# ch77 · T3 判定表

- 章：`ch77 are you happy.md`；原文 `text/ch77_chapter_77_bali.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 26 | ✅ | ✅ 语气太亮、像在遮掩什么 | 观察者是她；被观察的是 Nicole | 通过 |
| 原句 2 | 30 | ✅ | ✅ 家里有事不能说不走就不走、“不是每个人都能决定” | 说话者是 Li Yen；听者是 Nicole | 通过 |
| 原句 3 | 47 | ✅ | ✅ 突然问“你快乐吗”、想到疗愈与眼泪、答“我想是” | 被问者是她；提问者是 Nicole | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Li Yen 第一次出国 | `text/ch77_chapter_77_bali.txt:31` “‘This is my first overseas trip’”（跨章支持） | 成立 | 已核实为正确 |
| Nicole 买了两张票 | `text/ch77_chapter_77_bali.txt:86` “‘Two tickets,’ she said” | 成立 | 已核实为正确 |
| Nicole 问她快乐吗 | `text/ch77_chapter_77_bali.txt:139` “‘Are you happy?’ Nicole asked suddenly.” | 成立 | 已核实为正确 |
| 她想到 sound healing | `text/ch77_chapter_77_bali.txt:142` “she thought of the sound healing session” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 26–47）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她回答自己快乐」：`text/ch77_chapter_77_bali.txt:145` 原文 “‘Yes,’ she said after a moment. ‘I think I am.’”，属实。
- 「自由不是平均分配的」：`text/ch77_chapter_77_bali.txt:73` 原文 “Some of us don’t really get to decide that.”，属实。
