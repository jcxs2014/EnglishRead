# ch21 · T3 判定表

- 章：`ch21 the interview.md`；原文 `text/ch21_chapter_21_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中；其中 2 条的锚点按原始长文恢复）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 43 | ✅ | ✅ 领口低、袖口宽、绿色厚料垂到膝下 | 穿着者是 Li Yen；裙子属于母亲 | 通过 |
| 原句 2 | 37 | ✅ | ✅ 专做生活方式与奢侈品牌、客户期待标准、目光扫过 | 说话者是 Jessica；被审视的是 Li Yen | 通过 |
| 原句 3 | 27 | ✅ | ✅ 声音平稳、肯学肯干适应快、Jessica 沉默 | 回答者是 Li Yen；沉默的是 Jessica | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她十九岁 | `text/ch21_chapter_21_li_yen.txt:7` “At nineteen” | 成立 | 已核实为正确 |
| 她考了两次驾照 | `text/ch21_chapter_21_li_yen.txt:22` “passed her driving test after two attempts” | 成立 | 已核实为正确 |
| 向观音祈祷的习惯来自母亲 | `text/ch21_chapter_21_li_yen.txt:49` “a habit she’d picked up in her childhood, from her mother.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 27–43）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她几乎认不出自己」：`text/ch21_chapter_21_li_yen.txt` 无此句；本章 md 未写此断言，故不列。
- 「她穿着母亲的旧裙子」：`text/ch21_chapter_21_li_yen.txt:10` 原文 “her mother’s vintage brocade dress”，属实。
- 「她向观音祈祷」：`text/ch21_chapter_21_li_yen.txt:49` 原文，属实。
