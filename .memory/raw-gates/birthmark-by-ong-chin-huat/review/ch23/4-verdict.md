# ch23 · T3 判定表

- 章：`ch23 the offer.md`；原文 `text/ch23_chapter_23_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 65 | ✅（修复后） | ✅ 跪下扶起、平静说话、擦血敷冰、事后才发抖 | 施救者是她；被救的是母亲 | 已修（原引语截短） |
| 原句 2 | 35 | ✅ | ✅ 买粥时想到自己病倒没人照顾、没有自怜 | 想到此事的是她 | 通过 |
| 原句 3 | 35 | ✅ | ✅ 再读邮件、母亲睡着、明天照旧开摊、打算抓住机会 | 收信与决定者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 母亲嘴唇磕裂 | `text/ch23_chapter_23_li_yen.txt:16` “Her mum’s lip had split against a tooth” | 成立 | 已核实为正确 |
| 事后才发觉发抖 | `text/ch23_chapter_23_li_yen.txt:19` “Only later did she realize, she was trembling.” | 成立 | 已核实为正确 |
| Capital PR 录用实习 | `text/ch23_chapter_23_li_yen.txt:40` “We are pleased to offer you the position of Intern at Capital PR.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 1（已修：引语截短），提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 35��65）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她心跳飞快却声音镇定」：`text/ch23_chapter_23_li_yen.txt:16` 原文 “spoke calmly though her own pulse raced”，属实。
- 「她买了粥和豆花」：`text/ch23_chapter_23_li_yen.txt:22` 原文 “buy congee and tau foo fah for her mother”，属实。
