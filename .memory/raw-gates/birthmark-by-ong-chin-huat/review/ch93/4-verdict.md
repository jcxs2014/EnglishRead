# ch93 · T3 判定表

- 章：`ch93 it was silas.md`；原文 `text/ch93_chapter_93_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 36 | ✅ | ✅ 不按传统烧钱、给敲诈者、希望对方用得上 | 施动者是她；对象是敲诈者 | 通过 |
| 原句 2 | 34 | ✅ | ✅ 同席吃饭、点头看盘、是 Silas、Nicole 的哥哥 | 被认出者是 Silas；认者是她 | 通过 |
| 原句 3 | 38 | ✅ | ✅ 怕被拿走、真钱在此、约见、别玩游戏、十分钟 | 发信者是她；收信者是 Silas | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Silas 是 Nicole 的哥哥 | `text/ch93_chapter_93_li_yen.txt:55` “Nicole’s own brother.”（并见 ch24:7 “Silas, five years older”） | 成立 | 已核实为正确 |
| 她买了八叠冥钱 | `text/ch93_chapter_93_li_yen.txt:16` “She bought eight stacks.” | 成立 | 已核实为正确 |
| 她开 Nicole 的车 | `text/ch93_chapter_93_li_yen.txt:34` “Nicole’s silver Toyota Vios Hybrid” | 成立 | 已核实为正确 |
| 她约在停车场 | `text/ch93_chapter_93_li_yen.txt:73` “Zone C, P2, near pillar C40” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 34–38）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她还不知道发件人是谁」：`text/ch93_chapter_93_li_yen.txt:31` “She still did not know who had sent it.”，属实。
- 「她认出 Silas」：`text/ch93_chapter_93_li_yen.txt:52` “She knew that face.”，属实。
