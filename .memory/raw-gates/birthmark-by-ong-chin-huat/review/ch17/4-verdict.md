# ch17 · T3 判定表

- 章：`ch17 parkinsons disease.md`；原文 `text/ch17_chapter_17_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 27 | ✅ | ✅ 诊断缓慢、病名、临床而确定终局、共处两者皆非 | 被诊断者是 Kah Lai | 通过 |
| 原句 2 | 43 | ✅ | ✅ 回头看、每个症状都在、刻意忽略 | 忽略的是“他们”（家人） | 通过 |
| 原句 3 | 19 | ✅ | ✅ 有名字反而松一口气、不确定更难受 | 感受者是她 | 通过 |
| 原句 4 | 45 | ✅ | ✅ 母亲靠着、颤抖传来、她只能望窗外 | 靠着的是母亲；承受的是 Li Yen | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 十七岁 | `text/ch17_chapter_17_li_yen.txt:10` “seventeen-year-old Li Yen” | 成立 | 已核实为正确 |
| 帕金森病 | `text/ch17_chapter_17_li_yen.txt:16` “Parkinson’s disease.” | 成立 | 已核实为正确 |
| 左旋多巴 | `text/ch17_chapter_17_li_yen.txt:37` “Levodopa, the neurologist explained” | 成立 | 已核实为正确 |
| 两年间恶化 | `text/ch17_chapter_17_li_yen.txt:40` “Over the next two years, Kah Lai’s condition worsened.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 19–45）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「从 Cheras 到医院的路线」：`text/ch17_chapter_17_li_yen.txt:13` 原文列出两趟巴士、火车换乘、接驳巴士，属实。
- 「父亲的接受与女儿的查证互为反面」：`text/ch17_chapter_17_li_yen.txt:31` 原文 “He accepted the diagnosis the way he accepted most hardships—as fate.” 与 “she researched more than she should have—into the future.”，属实。
