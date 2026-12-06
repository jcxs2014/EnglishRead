# ch26 · T3 判定表

- 章：`ch26 the surface.md`；原文 `text/ch26_chapter_26_cynthia.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 26 | ✅ | ✅ 女人一生不只看文凭、别的途径也能取得保障 | 信念持有者是她；对象是“女人的一生” | 通过 |
| 原句 2 | 21 | ✅ | ✅ 不质问、不查设备、不问可能不想知道的问题 | 三个动作的主语都是她；对象是丈夫 | 通过 |
| 原句 3 | 33 | ✅ | ✅ 镜中找的不是皱纹而是消退、“我还够好吗”、不允许想完 | 看的人是她；被看的是她自己 | 通过 |
| 原句 4 | 26 | ✅ | ✅ 瑕疵不会露在表面、表面才重要因为人人只看表面 | 信念持有者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Nicole 十九岁 | `text/ch26_chapter_26_cynthia.txt:7` “Nicole, now nineteen” | 成立 | 已核实为正确 |
| Anita 有三个儿子 | `text/ch26_chapter_26_cynthia.txt:13` “a mother to three sons” | 成立 | 已核实为正确 |
| Mun Lee 手机扣在桌上 | `text/ch26_chapter_26_cynthia.txt:25` “His phone remained face down on the dining table.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 21–33）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她把表面当成重要的」：`text/ch26_chapter_26_cynthia.txt:49` 原文 “The surface, Cynthia believed, was what mattered”，属实。
- 「她宁愿不问」：`text/ch26_chapter_26_cynthia.txt:28` 原文 “She did not ask questions she might not want answered.”，属实。
