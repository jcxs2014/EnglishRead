# ch60 · T3 判定表

- 章：`ch60 the same habits.md`；原文 `text/ch60_chapter_60_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；2 块 / 2 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 2/2 块逐块 R4**

## R4 逐块对应（全量 2/2）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 44 | ✅ | ✅ 一辈子做这些动作、母亲指出过、在别人身上毫无准备地看见 | 观察者是她；被观察的是 Nicole | 通过 |
| 原句 2 | 20 | ✅ | ✅ 假设钱来自父母、Tings 这样的人家有钱、事情就是这样 | 假设者是她；被假设的是 Nicole 家 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 衣服昂贵不张扬 | `text/ch60_chapter_60_li_yen.txt:10` “expensive in a way that didn’t call attention to them” | 成立 | 已核实为正确 |
| 相同的小动作 | `text/ch60_chapter_60_li_yen.txt:13` “Li Yen had done all of these things her entire life.” | 成立 | 已核实为正确 |
| 母亲指出过 | `text/ch60_chapter_60_li_yen.txt:13` “her mother had pointed them out over the years.” | 成立 | 已核实为正确 |
| 她假设钱来自父母 | `text/ch60_chapter_60_li_yen.txt:31` “She assumed Nicole’s money came from her parents.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：2/2 块整串命中，查无 0（2 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 20–44）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她不是嫉妒」：`text/ch60_chapter_60_li_yen.txt:22` 原文 “It wasn’t envy that she felt.”，属实。
- 「母亲指出过她的习惯」：`text/ch60_chapter_60_li_yen.txt:13` 原文，属实。
