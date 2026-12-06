# ch95 · T3 判定表

- 章：`ch95 somewhere i do not belong.md`；原文 `text/ch95_chapter_95_li_yen.txt`
- R1 素读：`1-suread.json`（主会话按 R1 规则自读 text，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 24 | ✅ | ✅ 手镯滑下、转动、不再像借来的 | 感受者是她；手镯是她戴的 | 通过 |
| 原句 2 | 32 | ✅ | ✅ 走到抽屉、小心放回、不扔不藏、归位 | 行动者是她；对象是手镯 | 通过 |
| 原句 3 | 44 | ✅ | ✅ 问去哪、想了想、不欠解释、说不属于我的地方、问留下、答会 | 问者是同事；答者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 手镯是 Cartier | `text/ch95_chapter_95_li_yen.txt:10` “The gold Cartier bracelet” | 成立 | 已核实为正确 |
| 她回到 Capital PR | `text/ch95_chapter_95_li_yen.txt:19` “Capital PR’s building appeared exactly as it always had.” | 成立 | 已核实为正确 |
| 她说会留下 | `text/ch95_chapter_95_li_yen.txt:64` “‘Yes.’” | 成立 | 已核实为正确 |
| 她说去了不属于她的地方 | `text/ch95_chapter_95_li_yen.txt:55` “‘I was somewhere I don’t belong.’” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 24–44）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她没有再看公寓一眼」：`text/ch95_chapter_95_li_yen.txt:16` 原文 “She did not look around the apartment again.”，属实。
- 「抽屉轻轻合上」：`text/ch95_chapter_95_li_yen.txt:13` 原文 “The drawer closed with a quiet click.”，属实。
