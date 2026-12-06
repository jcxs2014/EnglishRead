# ch76 · T3 判定表

- 章：`ch76 the sob in the shala.md`；原文 `text/ch76_chapter_76_bali.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 34 | ✅ | ✅ 熟悉的感觉、不是嫉妒、是距离的承认 | 感受者是她 | 通过 |
| 原句 2 | 35 | ✅ | ✅ 想象放下、疲惫或警觉、却收住、放下从不是选项 | 承受者是她 | 通过 |
| 原句 3 | 32 | ✅ | ✅ 不是精致的声音、而是从埋藏处拉出的原始声音 | 哭者是 Nicole；听者是 Li Yen | 通过 |
| 原句 4 | 31 | ✅ | ✅ 声音不属于“拥有一切”的人、属于背得更多的人 | 判断者是她；被判断的是 Nicole | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她第一次做瑜伽 | `text/ch76_chapter_76_bali.txt:13` “It was her first time doing yoga.” | 成立 | 已核实为正确 |
| Nicole 哭了 | `text/ch76_chapter_76_bali.txt:52` “Nicole.” + “A strangled sob” | 成立 | 已核实为正确 |
| 她戴回墨镜 | `text/ch76_chapter_76_bali.txt:91` “slipped her oversized sunglasses back on” | 成立 | 已核实为正确 |
| 她从未见过 Nicole 这样 | `text/ch76_chapter_76_bali.txt:61` “She had never seen Nicole so shaken.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 31–35）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她连想象都不敢放下」：`text/ch76_chapter_76_bali.txt:43` 原文 “But even in imagination, she held back.”，属实。
- 「她判断 Nicole 背得更多」：`text/ch76_chapter_76_bali.txt:100` 原文 “It belonged to someone carrying more than she let on.”，属实。
