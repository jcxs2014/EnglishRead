# ch18 · T3 判定表

- 章：`ch18 the lie came easily.md`；原文 `text/ch18_chapter_18_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 17 | ✅ | ✅ 对母亲说生日晚餐、谎话太顺 | 说谎的是她；被骗的是母亲 | 提示（措辞已修） |
| 原句 2 | 24 | ✅ | ✅ 想要刺激、同龄人给不了的对话、被刻意选中 | 渴望者是她 | 通过 |
| 原句 3 | 28 | ✅ | ✅ 手机震动、OTW、慢慢吸气、心跳很快 | 发消息的是 Winston；吸气的是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她十九岁 | `text/ch18_chapter_18_nicole.txt:13` “At nineteen” | 成立 | 已核实为正确 |
| Sabayon at EQ 在高处 | `text/ch18_chapter_18_nicole.txt:31` “Sabayon at EQ, sat high above the city.” | 成立 | 已核实为正确 |
| 门童看了她一眼 | `text/ch18_chapter_18_nicole.txt:46` “She caught the doorman’s brief glance” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 1（已修）
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 17–28）
- **断言**：阻断 0，提示 1，未核 0

## 已核实为正确

- 「Winston 四十八岁」：`text/ch16_chapter_16_nicole.txt:37`（上一章）原文 “forty-eight, entrepreneur”，本章未重复年龄，但同一人物成立。
- 「她撒了生日晚餐的谎」：`text/ch18_chapter_18_nicole.txt:25` 原文 “She told her mother that she was attending a friend’s birthday dinner.”，属实。
