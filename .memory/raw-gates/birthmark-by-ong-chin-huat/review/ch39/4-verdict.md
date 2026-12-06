# ch39 · T3 判定表

- 章：`ch39 what the truth costs.md`；原文 `text/ch39_chapter_39_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中；关系字段“弟→哥”已按 ch24 原文修正）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 29 | ✅ | ✅ 语气轻、问兄弟姐妹、筷子停在半空 | 问的是 Nicole；被问的是母亲 | 通过 |
| 原句 2 | 20 | ✅ | ✅ 父亲打断、语气过锐、问为什么现在说 | 打断的是父亲 | 通过 |
| 原句 3 | 8 | ✅ | ✅ 耸肩、看真相要多少钱 | 说话者是 Silas | 通过 |
| 原句 4 | 23 | ✅ | ✅ 不是巧合、父母隐瞒、Silas 也怀疑 | 判断者是 Nicole | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Silas 是哥哥（年长） | `text/ch24_chapter_24_nicole.txt:7` “Silas, five years older” | 成立 | 已核实为正确 |
| Ayu 是印尼帮佣 | `text/ch39_chapter_39_nicole.txt:40` “Ayu, their Indonesian helper” | 成立 | 已核实为正确 |
| 母亲的筷子停在半空 | `text/ch39_chapter_39_nicole.txt:64` “Her mother’s chopsticks paused mid-air.” | 成立 | 已核实为正确 |
| 父亲说“够了” | `text/ch39_chapter_39_nicole.txt:91` “‘Enough,’ her father said.” | 成立 | 已核实为正确 |
| Silas 说“看真相要多少钱” | `text/ch39_chapter_39_nicole.txt:142` “‘Depends on what the truth costs.’” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 8–29）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「Silas 是哥哥」：`text/ch24_chapter_24_nicole.txt:7` 原文 “Silas, five years older”，属实；本章未写年龄，但关系成立。
- 「父母联手封口」：`text/ch39_chapter_39_nicole.txt:79-91` 原文父亲打断、母亲迟疑后退让，属实。
