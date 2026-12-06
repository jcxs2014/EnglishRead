# ch84 · T3 判定表

- 章：`ch84 a daughter who never left.md`；原文 `text/ch84_chapter_84_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 27 | ✅ | ✅ 我回来了、没事、掉下去的是 Li Yen | 说话者是她；被说的是她自己 | 通过 |
| 原句 2 | 43 | ✅ | ✅ 本该留下你、留在一起、目光稳稳、为小印记送走、愚蠢 | 说话者是母亲；听者是假扮的 Nicole | 通过 |
| 原句 3 | 22 | ✅ | ✅ 高跟鞋敲地、身后他们在哀悼一个从未离开的女儿 | 走的是她；哀悼的是父母 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她扮成 Nicole | `text/ch84_chapter_84_li_yen.txt:7` “with the photo of Nicole” / “lines of typed formality” | 成立 | 已核实为正确 |
| 母亲不知道是她 | `text/ch84_chapter_84_li_yen.txt:50` “When she saw Nicole, she did not smile. She studied her instead.” | 成立 | 已核实为正确 |
| 她填好两天的药 | `text/ch84_chapter_84_li_yen.txt:97` “the way she had done a hundred times before.” | 成立 | 已核实为正确 |
| 她在镜前一瞬以为是 Nicole | `text/ch84_chapter_84_li_yen.txt:25` “she thought she was looking at Nicole.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 22–43）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「妆容、发型、姿态都撑住了」：`text/ch84_chapter_84_li_yen.txt:43` 原文 “The make-up, the haircut, the posture—they held.”，属实。
- 「父母哀悼的是一个从未离开的女儿」：`text/ch84_chapter_84_li_yen.txt:112` 原文，属实。
