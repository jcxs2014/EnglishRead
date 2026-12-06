# ch24 · T3 判定表

- 章：`ch24 what was the harm.md`；原文 `text/ch24_chapter_24_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 41 | ✅ | ✅ 不逼她、认为她会找到路或嫁人、她讨厌这假设 | 父母是假设者；她是被假设者 | 通过 |
| 原句 2 | 26 | ✅ | ✅ 陪伴换稳定、期待清楚、不是骗自己、不许诺永远 | 主语是她；对象是这段关系 | 通过 |
| 原句 3 | 19 | ✅ | ✅ 短信内容、发送前不再多想 | 发送者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Silas 大她五岁 | `text/ch24_chapter_24_nicole.txt:7` “Silas, five years older” | 成立 | 已核实为正确 |
| 她不愿多要零用钱 | `text/ch24_chapter_24_nicole.txt:25` “She disliked asking her parents for extra allowances.” | 成立 | 已核实为正确 |
| 父母争吵成常态 | `text/ch24_chapter_24_nicole.txt:46` “Arguments became a regular fixture.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 19–41）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「Silas 大她五岁」：`text/ch24_chapter_24_nicole.txt:7` 原文，属实。
- 「她不想多要零花钱」：`text/ch24_chapter_24_nicole.txt:25` 原文，属实。
