# ch56 · T3 判定表

- 章：`ch56 not even a little.md`；原文 `text/ch56_chapter_56_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 40 | ✅ | ✅ 追问那网红、她握紧杯子、只说“不是真的”、没敢多问 | 提问者是 Deepa；被问的是 Li Yen | 通过 |
| 原句 2 | 30 | ✅ | ✅ 停顿、叉子悬着、放下、说对谁都没兴趣、沉默更久 | 说话者是她 | 通过 |
| 原句 3 | 31 | ✅ | ✅ 回办公室路上、不觉得被看穿或羞耻、只是意识到那一部分过去了 | 感受者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Deepa 不追问 | `text/ch56_chapter_56_li_yen.txt:20` “She never pushed.” | 成立 | 已核实为正确 |
| 她说“一点也不” | `text/ch56_chapter_56_li_yen.txt:136` “‘Not even a little,’ Li Yen replied.” | 成立 | 已核实为正确 |
| 人生那一部分已经过去 | `text/ch56_chapter_56_li_yen.txt:157` “how that part of life had passed her by completely.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 30–40）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她喜欢 Deepa 不追问」：`text/ch56_chapter_56_li_yen.txt:20` 原文 “That was what Li Yen liked most about her.”，属实。
- 「她说对谁都没兴趣」：`text/ch56_chapter_56_li_yen.txt:133-136` 原文问答均逐字，属实。
