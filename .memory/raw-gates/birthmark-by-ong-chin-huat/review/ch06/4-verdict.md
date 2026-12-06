# ch06 · T3 判定表

- 章：`ch06 tomorrow at five.md`；原文 `text/ch06_chapter_6_cynthia.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；7 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；2 块 / 2 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 2/2 块逐块 R4**

## R4 逐块对应（全量 2/2）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 56 | ✅ | ✅ 按捺不住、整个下午的期待、童年等小狗 | 期待的人是 Cynthia；被等的是父亲 | 通过 |
| 原句 2 | 24 | ✅ | ✅ 睡意不来、丈夫呼吸平稳、明天五点 | 失眠的是她；睡着的是丈夫 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Cynthia 童年等父亲带小狗 | `text/ch06_chapter_6_cynthia.txt:7` “she had waited by the gate for her father to return home with a promised puppy.” | 成立 | 已核实为正确 |
| Mun Lee 的冷淡 | `text/ch06_chapter_6_cynthia.txt:19` “‘I think you should arrange the meeting first,’ he replied evenly.” | 成立 | 已核实为正确 |
| 约在明天五点 | `text/ch06_chapter_6_cynthia.txt:70` “‘Five is fine.’” | 成立 | 已核实为正确 |
| Ayu 是家中女佣 | `text/ch06_chapter_6_cynthia.txt:31` “their maid Ayu” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：2/2 块整串命中，查无 0（2 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 24–56）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「Cynthia 的期待像童年等一只许诺过的小狗」：`text/ch06_chapter_6_cynthia.txt:7` 原文 “when she had waited by the gate for her father to return home with a promised puppy.”，属实。
- 「Mun Lee 的冷淡」：`text/ch06_chapter_6_cynthia.txt:19` 原文 “replied evenly”，语气平，非愤怒，分析属实。
