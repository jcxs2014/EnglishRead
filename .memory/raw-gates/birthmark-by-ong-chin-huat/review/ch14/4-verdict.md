# ch14 · T3 判定表

- 章：`ch14 easier to be admired.md`；原文 `text/ch14_chapter_14_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 43 | ✅ | ✅ 端详人脸、旧照片无相似、安慰话失效 | 寻找者是 Nicole；被找的是相似处 | 通过 |
| 原句 2 | 26 | ✅ | ✅ 父亲晚归、古龙水不是常用的、她默默记下 | 晚归的是父亲；观察的是 Nicole | 通过 |
| 原句 3 | 25 | ✅ | ✅ 先选、掌控条件、感情与好处不分 | 选择与掌控的主语都是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她十六岁开始怀疑 | `text/ch14_chapter_14_nicole.txt:7` “Nicole was sixteen” | 成立 | 已核实为正确 |
| 十七岁父亲的学业提醒 | `text/ch14_chapter_14_nicole.txt:28` “At seventeen, when her father reminded her” | 成立 | 已核实为正确 |
| 父亲古龙水味 | `text/ch14_chapter_14_nicole.txt:31` “the faint smell of cologne clinging to his shirt that day was not the one he usually wore.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 25–43）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她还没有去问父母」：`text/ch14_chapter_14_nicole.txt:7-10` 原文先写 her own怀疑与陌生人的迟疑，未写对质；与 md 的“既想知道，又怕知道”一致。
- 「她并不急于求证」：`text/ch14_chapter_14_nicole.txt:25` 原文 “did not want answered. Uncertainty was sometimes much easier.”，属实。
