# ch71 · T3 判定表

- 章：`ch71 either way she lost.md`；原文 `text/ch71_chapter_71_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 31 | ✅ | ✅ 抬下巴、直视、属于他的东西、不反抗、反抗不在安排内 | 看的是 Mr Fixer；被看/被拥有的是她 | 通过 |
| 原句 2 | 32 | ✅ | ✅ 数字先出现、账户远不止、会更引人注意、都输 | 权衡者是她 | 通过 |
| 原句 3 | 19 | ✅ | ✅ 从前会安心、今晚只提醒她怎么赚来的 | 判断者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她不反抗 | `text/ch71_chapter_71_nicole.txt:40` “She did not resist.” | 成立 | 已核实为正确 |
| 他注意到提款 | `text/ch71_chapter_71_nicole.txt:19` “‘I noticed some withdrawals,’ he said.” | 成立 | 已核实为正确 |
| 付不付都输 | `text/ch71_chapter_71_nicole.txt:91` “Either way, she lost.” | 成立 | 已核实为正确 |
| 她不再用“我选择”解释钱 | `text/ch71_chapter_71_nicole.txt:103` “it only reminded her of how she had earned it.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 19–32）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她像被拥有的东西」：`text/ch71_chapter_71_nicole.txt:37` 原文 “the way a man looks at something that belongs to him.”，属实。
- 「余额只提醒她钱从哪来」：`text/ch71_chapter_71_nicole.txt:103` 原文，属实。
