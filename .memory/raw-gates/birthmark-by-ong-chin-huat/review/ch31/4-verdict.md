# ch31 · T3 判定表

- 章：`ch31 the transaction.md`；原文 `text/ch31_chapter_31_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 34 | ✅ | ✅ 每次见面更确定、男人倾听、门为她打开、不是权力但接近 | 感受者是她；开门的是别人 | 通过 |
| 原句 2 | 62 | ✅ | ✅ 辅导课上同龄人争论她已看过的理论、读不到一学期 | 旁听者是她；争论者是同学 | 通过 |
| 原句 3 | 27 | ✅ | ✅ 交易不再难堪、反而安心、交换里有清晰 | 感受者是她；交易是对象 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 六年后 | `text/ch31_chapter_31_nicole.txt:7` “Six years later” | 成立 | 已核实为正确 |
| 公寓由不愿被提起的人付钱 | `text/ch31_chapter_31_nicole.txt:10` “largely paid for by someone who preferred not to be mentioned” | 成立 | 已核实为正确 |
| 她退学 | `text/ch31_chapter_31_nicole.txt:34` “She lasted just under a semester.” | 成立 | 已核实为正确 |
| 客户名单增长 | `text/ch31_chapter_31_nicole.txt:16` “Her client list had grown steadily” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（块序已修；导航 5 项 · 4 子项 · 编号连续 · 块词数 27–62）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她不再为交易难堪」：`text/ch31_chapter_31_nicole.txt:49` 原文 “The transaction no longer embarrassed her.”，属实。
- 「公寓安全且不过问」：`text/ch31_chapter_31_nicole.txt:10` 原文 “It was secure and unquestioning.”，属实。
