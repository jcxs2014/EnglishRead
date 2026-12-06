# ch32 · T3 判定表

- 章：`ch32 nicole ting.md`；原文 `text/ch32_chapter_32_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 48 | ✅ | ✅ 撑住洗手台、深呼吸、还是哭了、很快擦干、气自己 | 哭的人是她；原因在引语外由导航交代 | 通过 |
| 原句 2 | 45 | ✅ | ✅ 父亲睡地上、姿势扭曲、起身失足、视力不稳 | 摔倒的是父亲；发现的是她 | 通过 |
| 原句 3 | 38 | ✅ | ✅ 坐下时手抖、父亲睡中握住母亲的手 | 手抖的是她；握手的是父亲对母亲 | 通过 |
| 原句 4 | 22 | ✅ | ✅ 名字请求、回答“可以，只要名字”、最后报出 Nicole Ting | 提问的是 Hanis；回答的是 Jessica；报名的是电话那头 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 活动三周前才确认 | `text/ch32_chapter_32_li_yen.txt:7` “confirmed barely three weeks earlier” | 成立 | 已核实为正确 |
| 父亲视力恶化 | `text/ch32_chapter_32_li_yen.txt:85` “His worsening eyesight had been making him increasingly unsteady.” | 成立 | 已核实为正确 |
| 电话最后报出 Nicole Ting | `text/ch32_chapter_32_li_yen.txt:115` “‘Nicole Ting,’ the voice said.” | 成立 | 已核实为正确 |
| 没人不可替代 | `text/ch32_chapter_32_li_yen.txt:64` “No one is indispensable in this industry” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 22–48）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她连难过都要排队」：`text/ch32_chapter_32_li_yen.txt:52` 原文 “There was no time for this. There was never time.”，属实。
- 「父亲睡梦中握着母亲的手」：`text/ch32_chapter_32_li_yen.txt:97` 原文 “her father had reached across and taken her mother’s hand in his sleep. He always did that.”，属实。
