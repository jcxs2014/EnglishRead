# ch15 · T3 判定表

- 章：`ch15 only three thousand.md`；原文 `text/ch15_chapter_15_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；7 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主��/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 46 | ✅ | ✅ 玻璃店面、模特、同龄女孩 | 走过的人是 Li Yen；被观察的是商场与女孩 | 通过 |
| 原句 2 | 22 | ✅ | ✅ “只要三千”、换算成卖菜钱 | 说话的是女孩；换算的是 Li Yen | 通过 |
| 原句 3 | 24 | ✅ | ✅ 没有变小、更安静、更确定要走 | 感受者是 Li Yen | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 三千等于几个月卖菜钱 | `text/ch15_chapter_15_li_yen.txt:22` “Three thousand meant months of vegetable sales.” | 成立 | 已核实为正确 |
| 买 Daiso 笔记本 | `text/ch15_chapter_15_li_yen.txt:31` “she headed to Daiso. There, she bought a plain notebook with thick paper and a sturdy spine.” | 成立 | 已核实为正确 |
| 财富值得研究 | `text/ch15_chapter_15_li_yen.txt:34` “Wealth, she had decided, was something to study.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 22–46）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她并不觉得自己渺小」：`text/ch15_chapter_15_li_yen.txt:37` 原文 “She did not feel smaller for what she had seen. Only quieter.”，属实。
- 「比起奢侈品，她买的是有用的东西」：`text/ch15_chapter_15_li_yen.txt:31` 原文 “Useful things steadied her.”，属实。
