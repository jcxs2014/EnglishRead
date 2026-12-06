# ch80 · T3 判定表

- 章：`ch80 the name she answered.md`；原文 `text/ch80_chapter_80_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 24 | ✅ | ✅ 写名字、下一个问题、Li Yen 不存在了 | 记录者是警员；被记录的是她 | 通过 |
| 原句 2 | 42 | ✅ | ✅ 没有阴谋、没有烛光算计、没护照没钱、死去姐姐名下的机票 | 处境承受者是她 | 通过 |
| 原句 3 | 38 | ✅ | ✅ 340 令吉、查三次、药四天、护照、脸、航班 | 事实清单，无施事错置 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她误答“是” | `text/ch80_chapter_80_li_yen.txt:20` “The word ‘yes’ came out before she could stop it.” | 成立 | 已核实为正确 |
| 她的护照在崖底 | `text/ch80_chapter_80_li_yen.txt:23` “at the bottom of a Nusa Penida cliff” | 成立 | 已核实为正确 |
| 她只剩 340 令吉 | `text/ch80_chapter_80_li_yen.txt:103` “She had RM 340 left in her account.” | 成立 | 已核实为正确 |
| 药四天后用完 | `text/ch80_chapter_80_li_yen.txt:106` “Her mother’s medication ran out in four days.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 24–42）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她没有计划」：`text/ch80_chapter_80_li_yen.txt:100` 原文 “She didn’t plan any of it.”，属实。
- 「她按下了确认」：`text/ch80_chapter_80_li_yen.txt:118` 原文 “Then she pressed the button.”，属实。
