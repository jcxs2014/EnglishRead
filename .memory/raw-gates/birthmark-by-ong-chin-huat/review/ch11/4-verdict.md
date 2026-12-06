# ch11 · T3 判定表

- 章：`ch11 the art of being watched.md`；原文 `text/ch11_chapter_11_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 49 | ✅ | ✅ 十五岁、被看是学来的、她装作没注意 | 被看的是她；目光来自别人 | 提示（“我从不看”→已改为“装作不看”） |
| 原句 2 | 34 | ✅ | ✅ 身体早变、曲线早来、老师男生女生反应各异 | 变化的主体是她；反应者是别人 | 通过 |
| 原句 3 | 20 | ✅ | ✅ 外表先于开口替人开门 | 泛指的人，无施事错位 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她十五岁 | `text/ch11_chapter_11_nicole.txt:7` “At fifteen” | 成立 | 已核实为正确 |
| Silas 二十岁、Monash 读 IT | `text/ch11_chapter_11_nicole.txt:16` “Silas, twenty years old then, was studying IT at Monash.” | 成立 | 已核实为正确 |
| 十岁时哥哥成绩占据餐桌 | `text/ch11_chapter_11_nicole.txt:22` “when she was ten, Silas’ marks in school had commanded an enormous slice of dinner table conversation.” | 成立 | 已核实为正确 |
| 她不羡慕，只研究 | `text/ch11_chapter_11_nicole.txt:25` “But she did not envy them. She merely studied them.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 1（已修）
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 20–49）
- **断言**：阻断 0，提示 1，未核 0

## 已核实为正确

- 「她并不嫉妒，只是研究」：`text/ch11_chapter_11_nicole.txt:25` 原文 “But she did not envy them. She merely studied them.”，属实。
- 「男生避开直视、不敢与她对眼」：`text/ch11_chapter_11_nicole.txt:7` 段中 “how boys avoided looking directly at her, meeting her eye”，属实。
