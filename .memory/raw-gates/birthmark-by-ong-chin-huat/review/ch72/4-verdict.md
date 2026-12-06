# ch72 · T3 判定表

- 章：`ch72 four days of meals.md`；原文 `text/ch72_chapter_72_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 21 | ✅ | ✅ 四份早午晚、封好标注排序 | 备餐者是她；受益者是父母 | 通过 |
| 原句 2 | 23 | ✅ | ✅ 目光一锐、四天足够散掉、她稳住说不会 | 上司施压；她应对 | 通过 |
| 原句 3 | 24 | ✅ | ✅ 最不安的不是离开、而是可能出事时她不在 | 承受者是她；被担心的是父母 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 上司说四天足够让事情散掉 | `text/ch72_chapter_72_li_yen.txt:68` “‘Four days is enough for things to unravel.’” | 成立 | 已核实为正确 |
| 她整理药表 | `text/ch72_chapter_72_li_yen.txt:91` “the handwritten chart taped to the refrigerator.” | 成立 | 已核实为正确 |
| 护照在床边 | `text/ch72_chapter_72_li_yen.txt:106` “On the small table beside her bed lay her passport” | 成立 | 已核实为正确 |
| 她周日晚回来 | `text/ch72_chapter_72_li_yen.txt:25` “‘I’ll be back Sunday night.’” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 21–24）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她不想让事情散掉」：`text/ch72_chapter_72_li_yen.txt:68` 原文 “Four days is enough for things to unravel.” 是上司的警告，她答 “I’ll make sure they don’t.”，属实。
- 「她最怕的是不在场」：`text/ch72_chapter_72_li_yen.txt:109` 原文，属实。
