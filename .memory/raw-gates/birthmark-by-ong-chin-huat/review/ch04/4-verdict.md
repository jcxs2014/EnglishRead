# ch04 · T3 判定表

- 章：`ch04 the phone call.md`；原文 `text/ch04_chapter_4_cynthia.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；2 块 / 2 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 2/2 块逐块 R4**

## R4 逐块对应（全量 2/2）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 33 | ✅ | ✅ 决定了、不再找“一个”而是“这一个” | 寻找者是 Cynthia；被找的是孩子 | 通过 |
| 原句 2 | 49 | ✅ | ✅ 选择不过度解读、产后抑郁的推测 | 选择的是 Cynthia；唐突的是 Kah Lai | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Cynthia 一直想要女儿 | `text/ch04_chapter_4_cynthia.txt:37` “He knew that she had long wanted a daughter.” | 成立 | 已核实为正确 |
| Kah Lai 刚生下双胞胎 | `text/ch04_chapter_4_cynthia.txt:34` “The woman had just given birth to twins.” | 成立 | 已核实为正确 |
| 婚姻七年 | `text/ch04_chapter_4_cynthia.txt:40` “But seven years on” | 成立 | 已核实为正确 |
| Silas 是儿子 | `text/ch04_chapter_4_cynthia.txt:46` “A firstborn son signified fortune.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：2/2 块整串命中，查无 0（2 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 33–49）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「Cynthia 已婚、丈夫 Mun Lee」：`text/ch04_chapter_4_cynthia.txt:40` 原文 “In the early years of their marriage”，属实。
- 「Silas 是她的儿子」：`text/ch04_chapter_4_cynthia.txt:46` 原文 “Silas’ birth had been greeted with celebration. A firstborn son signified fortune.”，属实。
