# ch59 · T3 判定表

- 章：`ch59 i know who they are.md`；原文 `text/ch59_chapter_59_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 29 | ✅ | ✅ 我见过你的父母、我知道你来过公寓、我指的是我知道他们是谁 | 说者是 Nicole；听者是 Li Yen | 通过 |
| 原句 2 | 27 | ✅ | ✅ 点头、天性急躁、学会等待男人、对 Li Yen 不介意 | 等待者是她 | 通过 |
| 原句 3 | 33 | ✅ | ✅ 走进商场、回放见面、并不完全如想象、但真实 | 感受者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她天性急躁 | `text/ch59_chapter_59_nicole.txt:88` “Although impatient by nature” | 成立 | 已核实为正确 |
| 约定 Dôme KLCC | `text/ch59_chapter_59_nicole.txt:25` “Dôme Café KLCC. One o’clock.” | 成立 | 已核实为正确 |
| Li Yen 说 Nicole 来过公寓 | `text/ch59_chapter_59_nicole.txt:70` “‘I know. You came to the flat.’” | 成立 | 已核实为正确 |
| 她觉得这次见面真实 | `text/ch59_chapter_59_nicole.txt:94` “not quite as she had imagined, but real.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 27–33）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她天性急躁」：`text/ch59_chapter_59_nicole.txt:88` 原文，属实。
- 「她删掉了自己的反建议」：`text/ch59_chapter_59_nicole.txt:22` 原文 “She began to type a counterproposal, then deleted it.”，属实。
