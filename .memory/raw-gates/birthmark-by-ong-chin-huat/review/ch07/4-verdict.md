# ch07 · T3 判定表

- 章：`ch07 the handover.md`；原文 `text/ch07_chapter_7_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 5 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 31 | ✅ | ✅ 开门、客人镇定、衣服熨过、鞋擦亮 | 开门的是 Kah Lai；被观察的是客人 | 通过 |
| 原句 2 | 37 | ✅ | ✅ 不想送走、养不起两个、市场、工时长、无人可帮 | 说话的是 Kah Lai；“丈夫”是她口中的缺席者 | 通过 |
| 原句 3 | 32 | ✅ | ✅ 转身、抱近、低语、交给对方 | 交出孩子的是 Kah Lai；接过的是 Cynthia | 通过 |
| 原句 4 | 24 | ✅ | ✅ 折支票、放抽屉、盯墙、没有好受 | 执行者是 Kah Lai；支票是她收下的 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 五点钟见面 | `text/ch07_chapter_7_li_yen.txt:7` “Five already?” | 成立 | 已核实为正确 |
| 支票三万令吉 | `text/ch07_chapter_7_li_yen.txt:97` “RM 30,000.” | 成立 | 已核实为正确 |
| 带印记的孩子交给 Cynthia | `text/ch07_chapter_7_li_yen.txt:76` “placed the child into Cynthia’s waiting arms.” | 成立 | 已核实为正确 |
| 留下的双胞胎叫 Li Yen | `text/ch07_chapter_7_li_yen.txt:91` “Li Yen stirred, but did not cry.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（5 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 24–37）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「Kah Lai 抱着两个婴儿出来」：`text/ch07_chapter_7_li_yen.txt:37` 原文 “When Kah Lai emerged, she was carrying both babies.”，属实。
- 「带印记的孩子被交给 Cynthia」：`text/ch07_chapter_7_li_yen.txt:76` 原文，属实；施事方向是 Kah Lai 交出、Cynthia 接过。
