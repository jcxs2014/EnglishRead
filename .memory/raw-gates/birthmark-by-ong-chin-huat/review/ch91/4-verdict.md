# ch91 · T3 判定表

- 章：`ch91 langkawi.md`；原文 `text/ch91_chapter_91_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 30 | ✅ | ✅ 调整姿态、完全进入 Nicole、笑到刚好的尺度 | 进入角色的是她 | 通过 |
| 原句 2 | 39 | ✅ | ✅ 措手不及、兰卡威、她在讯息里从未见过 | 被问的是她；问的是女子 | 通过 |
| 原句 3 | 29 | ✅ | ✅ 强笑、轻答“热但美”、多停半秒、“一向如此” | 回答者是她；试探者是女子 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她借了名字与衣橱 | `text/ch91_chapter_91_li_yen.txt:88` “She had borrowed Nicole’s name. She had borrowed her wardrobe, her invitations, her access.” | 成立 | 已核实为正确 |
| 对方知道兰卡威 | `text/ch91_chapter_91_li_yen.txt:72` “‘It always is.’” | 成立 | 已核实为正确 |
| 她不知道兰卡威 | `text/ch91_chapter_91_li_yen.txt:67` “There had been no Langkawi in any of the messages Li Yen had read.” | 成立 | 已核实为正确 |
| 她保持微笑 | `text/ch91_chapter_91_li_yen.txt:70` “She forced a small smile.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 29–39）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她不知道对方是谁」：`text/ch91_chapter_91_li_yen.txt:52` 原文 “She did not know which man this was all in relation to.”，属实。
- 「她被试探」：`text/ch91_chapter_91_li_yen.txt:64` 原文 “The question caught her completely off-guard.”，属实。
