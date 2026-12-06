# ch82 · T3 判定表

- 章：`ch82 just one night.md`；原文 `text/ch82_chapter_82_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；2 块 / 2 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 2/2 块逐块 R4**

## R4 逐块对应（全量 2/2）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 36 | ✅ | ✅ 只住一晚、太累太悲伤、无处可去、睡醒再处理 | 承诺者是她说自己 | 通过 |
| 原句 2 | 38 | ✅ | ✅ 没有闹钟、没有药表、只需照顾自己、几乎可能 | 想象者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她戴上手镯 | `text/ch82_chapter_82_li_hua.txt`（应为 li_yen）`text/ch82_chapter_82_li_yen.txt:34` “Then she fastened it.” | 成立 | 已核实为正确 |
| 她说只住一晚 | `text/ch82_chapter_82_li_yen.txt:22` “Just one night, she promised herself.” | 成立 | 已核实为正确 |
| 一周变成更久 | `text/ch82_chapter_82_li_yen.txt:31` “A week became more.” | 成立 | 已核实为正确 |
| 她想象只需照顾自己 | `text/ch82_chapter_82_li_yen.txt:37` “No one to take care of except herself.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：2/2 块整串命中，查无 0（2 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 36–38）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她不觉得在做坏事」：`text/ch82_chapter_82_li_yen.txt:22` 原文 “One night wouldn’t hurt anyone.”，属实。
- 「她觉得几乎可能」：`text/ch82_chapter_82_li_yen.txt:37` 原文 “It appeared almost possible.”，属实。
