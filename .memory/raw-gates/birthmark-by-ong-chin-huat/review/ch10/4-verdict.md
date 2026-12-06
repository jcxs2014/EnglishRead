# ch10 · T3 判定表

- 章：`ch10 the twin nobody mentions.md`；原文 `text/ch10_chapter_10_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 48 | ✅ | ✅ 被仔细看、被轻声说、常被抱起、唯一例外是腰侧色斑 | 被看/被抱的是婴儿；看抱的是养父母 | 通过 |
| 原句 2 | 14 | ✅ | ✅ 站床边、掀起衣服、露胎记、右侧说“左边” | 掀衣的是 Cynthia；被展示的是婴儿 | 通过 |
| 原句 3 | 30 | ✅ | ✅ 决定不告诉、那晚之后无人再提 | 决定者是夫妻两人；被隐瞒的是 Nicole | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 胎记在左腰 | `text/ch10_chapter_10_nicole.txt:10` “the faint port-wine stain along the left side of her waist” | 成立 | 已核实为正确 |
| Mun Lee 抱过她几次 | `text/ch10_chapter_10_nicole.txt:52` “He had held Nicole perhaps a handful of times since she arrived.” | 成立 | 已核实为正确 |
| 夫妻决定不告诉 | `text/ch10_chapter_10_nicole.txt:64` “Cynthia and Mun Lee had decided against telling Nicole about the existence of a twin.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 14–48）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「葡萄酒色斑」：`text/ch10_chapter_10_nicole.txt:10` 原文 “port-wine stain”，属实。
- 「他抱过孩子的次数屈指可数」：`text/ch10_chapter_10_nicole.txt:52` 原文 “perhaps a handful of times”，属实。
