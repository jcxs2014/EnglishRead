# ch12 · T3 判定表

- 章：`ch12 a rope across the river.md`；原文 `text/ch12_chapter_12_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 22 | ✅ | ✅ 低头、制服干净不笔挺、放学不逗留 | 动作主语是 Li Yen | 通过 |
| 原句 2 | 43 | ✅ | ✅ 窗边读书、不是野心而是必需、绳子与河 | 读书的是她；被拉过河的是全家 | 通过 |
| 原句 3 | 38 | ✅ | ✅ 揉母亲的手、想起漏口的话、姐妹被送走、再没问过 | 说漏嘴的是母亲；听见的是 Li Yen | 通过 |
| 原句 4 | 20 | ✅ | ✅ 没时间想、这个年纪明白永远不会有、日子不会更容易 | 经历者是 Li Yen | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 十五岁 | `text/ch12_chapter_12_li_yen.txt:19` “At fifteen, she felt she should have looked younger.” | 成立 | 已核实为正确 |
| 教育像抛过河的绳子 | `text/ch12_chapter_12_li_yen.txt:22` “Education felt like a rope that had been thrown across the river.” | 成立 | 已核实为正确 |
| 母亲漏口提到被送走的妹妹 | `text/ch12_chapter_12_li_yen.txt:28` “Something about another baby. A sister. Given away before Li Yen was old enough to understand what that meant.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 20–43）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她十五岁」：`text/ch12_chapter_12_li_yen.txt:19` 原文，属实。
- 「她不怨恨，只练耐力」：`text/ch12_chapter_12_li_yen.txt:25` 原文 “She did not resent her life… Instead, she cultivated endurance.”，属实。
