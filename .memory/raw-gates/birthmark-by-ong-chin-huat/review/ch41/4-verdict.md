# ch41 · T3 判定表

- 章：`ch41 discretion is protection.md`；原文 `text/ch41_chapter_41_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 31 | ✅ | ✅ 目光审视、没有欲望、像被审阅的文件 | 看的是 Mr Fixer；被看的是她 | 通过 |
| 原句 2 | 22 | ✅ | ✅ 存款、同一账户、之后转走 | 下指令的是他；执行的是她 | 通过 |
| 原句 3 | 14 | ✅ | ✅ 多嘴才惹麻烦、谨慎即保护 | 说话者是他；受训诫的是她 | 通过 |
| 原句 4 | 37 | ✅ | ✅ 环顾、脑中冒出一个念头、她不愿深想 | 想法的主人是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她提前半小时到 | `text/ch41_chapter_41_nicole.txt:7` “nearly half an hour before he arrived.” | 成立 | 已核实为正确 |
| 他戴 Audemars Piguet | `text/ch41_chapter_41_nicole.txt:22` “He glanced at his Audemars Piguet watch.” | 成立 | 已核实为正确 |
| 存入同一账户 | `text/ch41_chapter_41_nicole.txt:34` “Into the same account you set up.” | 成立 | 已核实为正确 |
| 谨慎即保护 | `text/ch41_chapter_41_nicole.txt:49` “Discretion is protection.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 14–37）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她问他是否安全」：`text/ch41_chapter_41_nicole.txt:43` 原文 “‘Is this … safe?’”，属实。
- 「她的分成可观」：`text/ch41_chapter_41_nicole.txt:58` 原文 “Her cut was generous”，属实。
