# ch22 · T3 判定表

- 章：`ch22 the first dinner.md`；原文 `text/ch22_chapter_22_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 40 | ✅ | ✅ 更高、银发、方下颌、笃定的笑 | 被看的是 Winston；看的是 Nicole | 通过 |
| 原句 2 | 20 | ✅ | ✅ 手包住、握力坚定、多停一瞬 | 握的是 Winston；被握的是 Nicole | 通过 |
| 原句 3 | 22 | ✅ | ✅ 干邑、手机、几条消息、停在某名字上打字 | 打字的是 Winston；对象未点名 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Winston 自我介绍 | `text/ch22_chapter_22_nicole.txt:13` “‘Hi, Nicole. I’m Winston.’” | 成立 | 已核实为正确 |
| 父母期待她回家 | `text/ch22_chapter_22_nicole.txt:70` “‘My parents expect me home.’” | 成立 | 已核实为正确 |
| 他回吧台给别的名字打字 | `text/ch22_chapter_22_nicole.txt:82` “He scrolled, paused at a name, and began typing.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 20–40）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「他最后在吧台给别的名字打字」：`text/ch22_chapter_22_nicole.txt:82` 原文，属实；名字未写出，分析只说“可能不是她”，是谨慎的解读。
- 「她嘴上说没有，心里一直在数分钟」：`text/ch22_chapter_22_nicole.txt:28` 原文 “‘No,’ she replied, though she had been counting the minutes.”，属实。
