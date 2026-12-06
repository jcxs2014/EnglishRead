# ch27 · T3 判定表

- 章：`ch27 what this is.md`；原文 `text/ch27_chapter_27_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 41 | ✅ | ✅ 不收敛、有时间青春不缺钱 | 主语是她；对象是自己的选择 | 通过 |
| 原句 2 | 23 | ✅ | ✅ 声音稳脉搏不稳、要谈“这是什么”、他不惊讶 | 发问者是她；被问的是 Winston | 通过 |
| 原句 3 | 33 | ✅ | ✅ 排练过、要直接、为自己做的选择、十九岁足够明白 | 决定者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 这是第二次晚餐 | `text/ch27_chapter_27_nicole.txt:7` “For her second dinner with Winston” | 成立 | 已核实为正确 |
| 餐厅是 Mesa on 51 | `text/ch27_chapter_27_nicole.txt:16` “Mesa on 51” | 成立 | 已核实为正确 |
| 她十九岁 | `text/ch27_chapter_27_nicole.txt:76` “At nineteen” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 23–41）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她十九岁」：`text/ch27_chapter_27_nicole.txt:76` 原文 “At nineteen, she was old enough to understand what she was agreeing to.”，属实。
- 「他并不惊讶」：`text/ch27_chapter_27_nicole.txt:73` 原文 “He did not look surprised.”，属实。
