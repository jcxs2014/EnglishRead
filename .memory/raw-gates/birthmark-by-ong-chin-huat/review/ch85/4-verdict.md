# ch85 · T3 判定表

- 章：`ch85 a malfunction.md`；原文 `text/ch85_chapter_85_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 40 | ✅ | ✅ 有用但不重要、账户不是自由支配、有目的 | 说话者是他；被说的是她与账户 | 通过 |
| 原句 2 | 16 | ✅ | ✅ 被选中因为不复杂、别变复杂 | 说话者是他；听者是她 | 通过 |
| 原句 3 | 25 | ✅ | ✅ 不是生活在奢华里，而是被安置，现在她也是 | 判断者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 账户不是她的 | `text/ch85_chapter_85_li_yen.txt:55` “That account is not discretionary” | 成立 | 已核实为正确 |
| 她说不知道 | `text/ch85_chapter_85_li_yen.txt:40` “‘I don’t know what you’re talking about.’” | 成立 | 已核实为正确 |
| 他没提高声音 | `text/ch85_chapter_85_li_yen.txt:91` “No raised voice.” | 成立 | 已核实为正确 |
| 她是被安置的 | `text/ch85_chapter_85_li_yen.txt:97` “She had been installed into it.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 16–40）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她说自己没有出故障」：`text/ch85_chapter_85_li_yen.txt:76` 原文 “‘I’m not malfunctioning,’ she said.”，属实。
- 「她知道那些数字不是她的」：`text/ch85_chapter_85_li_yen.txt:55` 原文 “It is not a personal savings vehicle.”，属实。
