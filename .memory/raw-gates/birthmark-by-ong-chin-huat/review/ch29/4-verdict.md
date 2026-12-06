# ch29 · T3 判定表

- 章：`ch29 good instincts.md`；原文 `text/ch29_chapter_29_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 22 | ✅ | ✅ 慢慢吸气、家的紧急与公司加粗邮件的对比 | 感受者是她；两个场景都是她的经验 | 通过 |
| 原句 2 | 17 | ✅ | ✅ 一切多是人造的：滤镜脸、磨皮、拔高的声音 | 观察者是她；被加工的是网红内容 | 通过 |
| 原句 3 | 22 | ✅ | ✅ Jessica 把顾虑和延迟说得对客户有利 | 周旋者是 Jessica；旁听者是她 | 通过 |
| 原句 4 | 27 | ✅ | ✅ “我能安排”、不多解释、私生活留在办公室外 | 回答者是她；被回应的上司是 Jessica | 提示（分析引用块外同章前文） |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 9.12 a.m. | `text/ch29_chapter_29_li_yen.txt:31` “9.12 a.m.” | 成立 | 已核实为正确 |
| 11 点前交 | `text/ch29_chapter_29_li_yen.txt:28` “Need this by 11 a.m.” | 成立 | 已核实为正确 |
| Jessica 说“直觉不错” | `text/ch29_chapter_29_li_yen.txt:91` “‘Good instincts,’ she said simply.” | 成立 | 已核实为正确 |
| 她答“我能安排” | `text/ch29_chapter_29_li_yen.txt:112` “‘I’ll manage,’ Li Yen replied.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 1
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 17–27）
- **断言**：阻断 0，提示 1，未核 0

## 已核实为正确

- 「在家，紧急意味着真的出事」：`text/ch29_chapter_29_li_yen.txt:31` 原文 “At home, urgency meant something was genuinely wrong.”，属实。
- 「她把私生活留在办公室外」：`text/ch29_chapter_29_li_yen.txt:112` 原文 “She had already learned to keep her personal life out of the office.”，属实。
