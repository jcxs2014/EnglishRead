# ch40 · T3 判定表

- 章：`ch40 there were two.md`；原文 `text/ch40_chapter_40_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 28 | ✅ | ✅ 不肤浅、不是随口说的像、精确、无其他解释 | 判断者是她 | 通过 |
| 原句 2 | 32 | ✅ | ✅ 母亲抓紧手腕、眼睛忽然清明、低声说“有两个” | 抓手腕的是母亲；被说的是 Li Yen | 通过 |
| 原句 3 | 43 | ✅ | ✅ 生活没有余裕追谜、念头还是穿过防线、她是否也在想 | 承受者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 母亲说“有两个” | `text/ch40_chapter_40_li_yen.txt:55` “‘There were two—’” | 成立 | 已核实为正确 |
| 旧铁盒里的婴儿照 | `text/ch40_chapter_40_li_yen.txt:67` “the faded baby pictures tucked away in an old tin box” | 成立 | 已核实为正确 |
| 父亲看清不了报纸 | `text/ch40_chapter_40_li_yen.txt:16` “Sin Chew Daily he could no longer properly read” | 成立 | 已核实为正确 |
| Deepa 是同事 | `text/ch40_chapter_40_li_yen.txt:34` “Deepa caught her staring at herself” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 28–43）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她没有余裕去追问」：`text/ch40_chapter_40_li_yen.txt:70` 原文 “People with lighter lives could afford to wonder who they were. She could not.”，属实。
- 「父亲视力不行」：`text/ch40_chapter_40_li_yen.txt:16` 原文 “he could no longer properly read”，属实。
