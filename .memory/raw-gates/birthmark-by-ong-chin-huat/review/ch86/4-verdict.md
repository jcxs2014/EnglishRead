# ch86 · T3 判定表

- 章：`ch86 the cracks.md`；原文 `text/ch86_chapter_86_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 21 | ✅ | ✅ 她问是否受苦、她直视、答没有、最干净的谎 | 问者是养母；答者是她 | 通过 |
| 原句 2 | 30 | ✅ | ✅ 有别人、多年了、她曾以为是阶段 | 说话者是 Cynthia；被说的是丈夫 | 通过 |
| 原句 3 | 31 | ✅ | ✅ 疼吗、不是你想的那种、不尖锐、是钝的 | 回答者是 Cynthia | 通过 |
| 原句 4 | 32 | ✅ | ✅ 车开走、门廊灯木门、正常家庭的样子、看得见裂缝 | 观察者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Cynthia 是养母 | `text/ch86_chapter_86_li_yen.txt:10` “from the photographs Nicole had kept.” | 成立 | 已核实为正确 |
| 丈夫多年有外遇 | `text/ch86_chapter_86_li_yen.txt:94` “There has been for years.” | 成立 | 已核实为正确 |
| 她不再是二十五岁 | `text/ch86_chapter_86_li_yen.txt:97` “I’m not twenty-five any more.” | 成立 | 已核实为正确 |
| 房子有裂缝 | `text/ch86_chapter_86_li_yen.txt:145` “the cracks running through it.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 21–32）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她用的是别人的名字」：`text/ch86_chapter_86_li_yen.txt:136` 原文 “Take care of yourself, Nicole.” 是母亲对她说的话，她顶着 Nicole 的名字，属实。
- 「Cynthia 的坦白没有情绪」：`text/ch86_chapter_86_li_yen.txt:94` 原文 “The words were not delivered with any emotion.”，属实。
