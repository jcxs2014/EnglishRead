# ch61 · T3 判定表

- 章：`ch61 i have to go.md`；原文 `text/ch61_chapter_61_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 44 | ✅ | ✅ 聊小事、菜上来、谈话自然得像认识更久 | 对谈者是两人；判断者是她 | 通过 |
| 原句 2 | 19 | ✅ | ✅ 看一眼屏幕、脸色变了、不夸张但 Li Yen 看得见 | 看手机的是 Nicole；观察者是 Li Yen | 通过 |
| 原句 3 | 30 | ✅ | ✅ 走得快、已在想下一个地方、本想今晚说、只能等 | 行动者是 Nicole | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Nicole 结账 | `text/ch61_chapter_61_nicole.txt:67` “Nicole settled the bill quickly” | 成立 | 已核实为正确 |
| 她本想说短信的事 | `text/ch61_chapter_61_nicole.txt:76` “She had wanted to tell Li Yen about the messages tonight.” | 成立 | 已核实为正确 |
| Li Yen 注意到她脸色变了 | `text/ch61_chapter_61_nicole.txt:43` “enough for Li Yen to notice.” | 成立 | 已核实为正确 |
| Nicole 收到短信 | `text/ch61_chapter_61_nicole.txt:40` “her phone vibrated against the linen.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 19–44）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她没有解释就离开」：`text/ch61_chapter_61_nicole.txt:55` 原文 “‘I have to go.’” 只有这一句，属实。
- 「Li Yen 吃了法餐」：`text/ch61_chapter_61_nicole.txt:25` 原文 “savouring the French fare in silence.”，属实。
