# ch89 · T3 判定表

- 章：`ch89 one wrong move.md`；原文 `text/ch89_chapter_89_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 13 | ✅ | ✅ 脊背先僵、转身、忘了戴的名字 | 承受者是“Nicole”（实为她） | 通过 |
| 原句 2 | 18 | ✅ | ✅ 笑说不记得、只短暂见过 | 回答者是她；追问者是 Serene | 通过 |
| 原句 3 | 36 | ✅ | ✅ 全部努力、姿态与细节、一步错就露、步子不停 | 维持者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她认出 Serene 是 Aleni 网红 | `text/ch89_chapter_89_li_yen.txt:25` “It was one of the influencers from the Aleni event.” | 成立 | 已核实为正确 |
| 她忘了自己戴的名字 | `text/ch89_chapter_89_li_yen.txt:13` “She forgot which name she was wearing.” | 成立 | 已核实为正确 |
| 她不知道色号 | `text/ch89_chapter_89_li_yen.txt:94` “She had no idea which shade Nicole had worn.” | 成立 | 已核实为正确 |
| 她继续走 | `text/ch89_chapter_89_li_yen.txt:100` “pace unbroken.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 13–36）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她的肩膀平稳、步子不停」：`text/ch89_chapter_89_li_yen.txt:100` 原文 “shoulders steady, pace unbroken.”，属实。
- 「她对色号一无所知」：`text/ch89_chapter_89_li_yen.txt:94` 原文，属实。
