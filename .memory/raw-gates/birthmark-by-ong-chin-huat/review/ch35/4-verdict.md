# ch35 · T3 判定表

- 章：`ch35 she pulled back first.md`；原文 `text/ch35_chapter_35_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 41 | ✅ | ✅ 镜中自己、无妆、为舒适选裙、刻意隐形 | 看与被看的都是她 | 通过 |
| 原句 2 | 39 | ✅ | ✅ 对方大胆、妆容完美、自信得理所当然 | 被描述的是另一个女人；比较者是 Li Yen | 通过 |
| 原句 3 | 16 | ✅ | ✅ 目光相遇、一切静止、她先退开、她一向如此 | 退回的是 Li Yen | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 母亲患帕金森 | `text/ch35_chapter_35_li_yen.txt:60` “whose Parkinson’s had worsened over the years” | 成立 | 已核实为正确 |
| 她先移开视线 | `text/ch35_chapter_35_li_yen.txt:88` “She pulled back first. She always did.” | 成立 | 已核实为正确 |
| Facet 编辑曾在电话里尖刻 | `text/ch35_chapter_35_li_yen.txt:19` “snapped at her on the phone days earlier” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 16–41）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「无妆、为舒适而穿」：`text/ch35_chapter_35_li_yen.txt:46` 原文 “Hair simply styled and no make-up. A sensible dress chosen for comfort rather than effect.”，属实。
- 「她刻意让自己不显眼」：`text/ch35_chapter_35_li_yen.txt:46` 原文 “Deliberately invisible, the way Li Yen liked it.”，属实。
