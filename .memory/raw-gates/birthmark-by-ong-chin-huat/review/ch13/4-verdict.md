# ch13 · T3 判定表

- 章：`ch13 five years felt too long.md`；原文 `text/ch13_chapter_13_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 48 | ✅ | ✅ 成绩平平、无深交、公寓不提 | 考试/交友的主语是她；公寓是环境 | 通过 |
| 原句 2 | 29 | ✅ | ✅ 苍蝇湿地噪音、让她看清一件事 | 使她看清的是市场；决定者是她 | 通过 |
| 原句 3 | 18 | ✅ | ✅ 五年太长、市场还在、工作不一定 | 感受者是她；两个未来是对象 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她十七岁 | `text/ch13_chapter_13_li_yen.txt:7` “By seventeen, with her SPM over” | 成立 | 已核实为正确 |
| 住在 Cheras 旧组屋 | `text/ch13_chapter_13_li_yen.txt:19` “The flat in Cheras, low-cost and ageing” | 成立 | 已核实为正确 |
| 学费约五万 | `text/ch13_chapter_13_li_yen.txt:61` “‘About 50,000 for the degree. Maybe more.’” | 成立 | 已核实为正确 |
| 母亲说“那时二十二岁” | `text/ch13_chapter_13_li_yen.txt:67` “‘You’ll be twenty-two by then,’ Kah Lai said finally.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 18–48）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「住了半辈子的旧公寓」：`text/ch13_chapter_13_li_yen.txt:22` 原��� “She had lived there all her life.”，属实。
- 「不请人回家」：`text/ch13_chapter_13_li_yen.txt:19` 原文 “no one she invited home”，属实。
