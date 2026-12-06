# ch62 · T3 判定表

- 章：`ch62 losing her grip.md`；原文 `text/ch62_chapter_62_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 27 | ✅ | ✅ 闭眼、一下击中、失去掌控、处处皆然 | 承受者是她 | 通过 |
| 原句 2 | 55 | ✅ | ✅ 从核心哭出、为申请、为药钱菜钱的夜、为错过的计划 | 哭泣者是她；牺牲是她的 | 通过 |
| 原句 3 | 31 | ✅ | ✅ 哭到空、起身拧布拖地、父母全程睡着 | 干活的是她；睡着的是父母 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 部分客户被重新分派 | `text/ch62_chapter_62_li_yen.txt:70` “‘I’m reassigning part of the account,’ she said.” | 成立 | 已核实为正确 |
| 她哭完继续拖地 | `text/ch62_chapter_62_li_yen.txt:103-106` 哭后 “Then she got up, wrung out the cloth, and finished mopping the floor.” | 成立 | 已核实为正确 |
| 父母始终睡着 | `text/ch62_chapter_62_li_yen.txt:108-109` “Her parents slept through all of it.” | 成立 | 已核实为正确 |
| 她为撕掉的大学申请哭 | `text/ch62_chapter_62_li_yen.txt:103` “the university application she had torn up.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 27–55）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她被累积压垮，不是被一件事」：`text/ch62_chapter_62_li_yen.txt:85` 原文 “She was losing her grip on things”，且后文列举多项，属实。
- 「她先做事后哭」：`text/ch62_chapter_62_li_yen.txt:103` 哭前已清理母亲和地板，属实。
