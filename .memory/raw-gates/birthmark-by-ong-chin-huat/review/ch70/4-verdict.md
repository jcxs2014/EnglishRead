# ch70 · T3 判定表

- 章：`ch70 we lost twenty five years.md`；原文 `text/ch70_chapter_70_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 17 | ✅ | ✅ 一个人去很奇怪、失去二十五年、不想再失去 | 说话者是 Nicole；听者是 Li Yen | 通过 |
| 原句 2 | 27 | ✅ | ✅ 想到工作、请假、审批、药表、购物单、不允许即兴 | 想到这些的是她 | 通过 |
| 原句 3 | 31 | ✅ | ✅ 同一张脸同样的血同样的起点、一个淹没一个漂浮 | 观察者是她 | 通过 |
| 原句 4 | 34 | ✅ | ✅ 名字拼对、付款确认、消息“我猜你会答应”、已替她决定 | 付钱者是 Nicole；被决定的是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 二十五年 | `text/ch70_chapter_70_li_yen.txt:55` “We lost twenty-five years.” | 成立 | 已核实为正确 |
| 周四出发 | `text/ch70_chapter_70_li_yen.txt:61` “Departure Thursday.” | 成立 | 已核实为正确 |
| 她凡事要提前计划 | `text/ch70_chapter_70_li_yen.txt:82` “everything needed advance planning.” | 成立 | 已核实为正确 |
| Nicole 替她做了决定 | `text/ch70_chapter_70_li_yen.txt:90` “Nicole had already decided for her.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 17–34）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她不想再失去」：`text/ch70_chapter_70_li_yen.txt:55` 原文，属实。
- 「她习惯算清楚」：`text/ch70_chapter_70_li_yen.txt:82` 原文 “everything needed advance planning”，属实。
