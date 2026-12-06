# ch42 · T3 判定表

- 章：`ch42 the folder on the third screen.md`；原文 `text/ch42_chapter_42_silas.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 32 | ✅ | ✅ 父亲不是坏人、只是不说出口、孩子从没说出口的话里知道位置 | 被描述的是父亲；感受的是儿子 | 通过 |
| 原句 2 | 59 | ✅ | ✅ 无名文件夹、整理得整齐、归入不需解释、漏掉的说明书 | 整理者是他；被整理的是自己的性向 | 通过 |
| 原句 3 | 33 | ✅ | ✅ 据他所知妹妹从不挣扎、走路笃定 | 判断者是他；被判断的是 Nicole | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 他三十岁 | `text/ch42_chapter_42_silas.txt:23` “He was thirty now.” | 成立 | 已核实为正确 |
| Grindr 藏在无名文件夹 | `text/ch42_chapter_42_silas.txt:34` “There was an unnamed folder on the third screen of his phone, Grindr tucked inside.” | 成立 | 已核实为正确 |
| 父母以为她是网红 | `text/ch42_chapter_42_silas.txt:40` “They believed she was a content creator, an influencer.” | 成立 | 已核实为正确 |
| Silas 是他们的儿子 | `text/ch42_chapter_42_silas.txt:28` “Her mother was warmer… his mother” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 32–59）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「他不是不快乐」：`text/ch42_chapter_42_silas.txt:37` 原文 “He wasn’t unhappy.”，属实。
- 「父亲从不说出口」：`text/ch42_chapter_42_silas.txt:25` 原文 “No well done, no I’m proud of you—nothing like that.”，属实。
