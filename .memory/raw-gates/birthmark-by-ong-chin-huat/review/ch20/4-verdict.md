# ch20 · T3 判定表

- 章：`ch20 the missing chapter.md`；原文 `text/ch20_chapter_20_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 36 | ✅ | ✅ 告诉自己可控、有选择、随时能走、手却不稳 | 说服者是她；被说服的也是她 | 通过 |
| 原句 2 | 38 | ✅ | ✅ adopted 一词不自在、房间一切没变、却像另一个房间 | 感受者是她；房间是对象 | 通过 |
| 原句 3 | 33 | ✅ | ✅ 最痛不是收养本身，而是缺了一章、改变之前一切意义 | 感受者是她；故事是隐喻 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 收养告白在两年前 | `text/ch20_chapter_20_nicole.txt:22` “an evening two years earlier” | 成立 | 已核实为正确 |
| 父母等了十七年 | `text/ch20_chapter_20_nicole.txt:22` “waiting for the right time for seventeen years” | 成立 | 已核实为正确 |
| Silas 不是收养的 | `text/ch20_chapter_20_nicole.txt:43` “‘Is Silas adopted too?’ she asked quietly.” + 回答 No | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 36–38）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她没有立刻哭」：`text/ch20_chapter_20_nicole.txt:52` 原文 “She had not cried immediately. The tears came later”，属实。
- 「缺了一章会改变前面一切的意义」：`text/ch20_chapter_20_nicole.txt:52` 原文 “One that changed the meaning of everything before it.”，属实。
