# ch83 · T3 判定表

- 章：`ch83 the balance.md`；原文 `text/ch83_chapter_83_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 21 | ✅ | ✅ 语气摆荡、时间、酒店、金额 | 发消息者是客户们；读消息者是她 | 通过 |
| 原句 2 | 38 | ✅ | ✅ 余额之大、整数存款、定期转账、六位数转出 | 账户持有人是 Nicole；阅读者是她 | 通过 |
| 原句 3 | 23 | ✅ | ✅ 她说不要急、他说明天、别再消失、挂断 | 回话者是她；要求者是 Winston | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她说最近很累 | `text/ch83_chapter_83_li_yen.txt:34` “‘I’ve been tired,’ she replied, and she wasn’t lying.” | 成立 | 已核实为正确 |
| 她答不要急 | `text/ch83_chapter_83_li_yen.txt:58` “She says: Let’s not rush.” | 成立 | 已核实为正确 |
| 余额很大 | `text/ch83_chapter_83_li_yen.txt:25` “The balance was far larger than she had ever seen.” | 成立 | 已核实为正确 |
| 她没接陌生电话 | `text/ch83_chapter_83_li_yen.txt:31` “She let the call ring out” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 21–38）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她说自己很累，没有撒谎」：`text/ch83_chapter_83_li_yen.txt:34` 原文，属实。
- 「她只要不回应就能拖住对方」：`text/ch83_chapter_83_li_yen.txt:61` 原文 “It was better to stay silent”，属实。
