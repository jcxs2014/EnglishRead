# ch90 · T3 判定表

- 章：`ch90 this version of you.md`；原文 `text/ch90_chapter_90_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 35 | ✅ | ✅ 疼痛惊到她、倒吸气、他停住、她低声说还好 | 感受疼痛的是她；打断的是他 | 通过 |
| 原句 2 | 31 | ✅ | ✅ 不可逆、不只是身体、以前以言语衣着越界、今晚以身体 | 判断者是她 | 通过 |
| 原句 3 | 50 | ✅ | ✅ 没有像应该的那样害怕、寻找旧我、仍能看见、另一个人也在回望 | 感受者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 这是她的第一次 | `text/ch75_chapter_75_bali.txt:49` “‘I’m still a virgin’”（跨章支持；ch90 前无相反证据） | 成立（跨章） | 已核实为正确 |
| 她不是 Nicole | `text/ch90_chapter_90_li_yen.txt:82` “Was she still Li Yen?” | 成立 | 已核实为正确 |
| Winston 没发现 | `text/ch90_chapter_90_li_yen.txt:67` “He mistook her awkwardness for restraint.” | 成立 | 已核实为正确 |
| 她关掉了灯 | `text/ch90_chapter_90_li_yen.txt:88` “She turned off the lamp” | 成立（台灯，非总闸） | 提示 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 1
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 31–50）
- **断言**：阻断 0，提示 1，未核 0

## 已核实为正确

- 「她没有纠正他」：`text/ch90_chapter_90_li_yen.txt:44` 原文 “She did not correct him.”，属实。
- 「她觉得自己分裂」：`text/ch90_chapter_90_li_yen.txt:82` 原文 “But someone else looked back, too”，属实。
