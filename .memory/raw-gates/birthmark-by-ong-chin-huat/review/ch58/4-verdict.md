# ch58 · T3 判定表

- 章：`ch58 not yet.md`；原文 `text/ch58_chapter_58_jessica.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；2 块 / 2 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 2/2 块逐块 R4**

## R4 逐块对应（全量 2/2）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 21 | ✅ | ✅ 让她意外、Li Yen 一向可靠、任务常规、本期待更好 | 判断者是 Jessica；被判断的是 Li Yen | 通过 |
| 原句 2 | 15 | ✅ | ✅ 沉浸工作、没有打电话、还没有 | 打电话的施事是她；对象是 Li Yen | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Li Yen 一向可靠 | `text/ch58_chapter_58_jessica.txt:19` “Li Yen was dependable, and the assignment had been routine.” | 成立 | 已核实为正确 |
| 她还没有打电话 | `text/ch58_chapter_58_jessica.txt:31` “She did not call Li Yen. Not yet.” | 成立 | 已核实为正确 |
| 五周年活动 | `text/ch58_chapter_58_jessica.txt:13` “The fifth anniversary celebration” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：2/2 块整串命中，查无 0（2 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 15–21）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「Li Yen 一向可靠」：`text/ch58_chapter_58_jessica.txt:19` 原文，属实。
- 「她有理由失望」：`text/ch58_chapter_58_jessica.txt:15` 原文 “several key media had not turned up”，属实。
