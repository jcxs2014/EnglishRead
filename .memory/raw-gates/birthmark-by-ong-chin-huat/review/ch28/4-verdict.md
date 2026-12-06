# ch28 · T3 判定表

- 章：`ch28 the envelope.md`；原文 `text/ch28_chapter_28_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 22 | ✅ | ✅ 他从容、无笨拙、她自觉生涩 | 动作主语是 Winston；承受者是她 | 通过 |
| 原句 2 | 26 | ✅ | ✅ 一夜碎成片段、吻与呼吸与古龙水、周到不温柔 | 施动者是 Winston；感受者是她 | 通过 |
| 原句 3 | 29 | ✅ | ✅ 十九岁自己做的决定、信封发暖、她明白含义 | 决定者是她；信封来自对方 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她十九岁 | `text/ch28_chapter_28_nicole.txt:85` “She had made this decision herself, at nineteen.” | 成立 | 已核实为正确 |
| 他周到却不温柔 | `text/ch28_chapter_28_nicole.txt:22` “He was attentive without being tender” | 成立 | 已核实为正确 |
| 信封比看起来沉 | `text/ch28_chapter_28_nicole.txt:46` “The envelope felt heavier than it looked.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 22–29）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她并不爱烈酒」：`text/ch28_chapter_28_nicole.txt:10` 原文 “though she was never fond of hard liquor.”，属实。
- 「她没有打开信封」：`text/ch28_chapter_28_nicole.txt:46` 原文 “She did not open it. There was no need.”，属实。
