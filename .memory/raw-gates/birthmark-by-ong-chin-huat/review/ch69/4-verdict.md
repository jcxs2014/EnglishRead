# ch69 · T3 判定表

- 章：`ch69 those hands.md`；原文 `text/ch69_chapter_69_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 20 | ✅ | ✅ 药效上来、缓解或开始不自主运动 | 吃药的是母亲；观察的是女儿 | 通过 |
| 原句 2 | 54 | ✅ | ✅ 那双粗糙冰凉的手、从前更快 | 记忆者是女儿；被记的是母亲 | 通过 |
| 原句 3 | 33 | ✅ | ✅ 说抱歉、说不该受这些、希望能分担 | 说话者是女儿；对象是母亲 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她跪在椅边 | `text/ch69_chapter_69_li_yen.txt:36` “kneeling beside the chair” | 成立 | 已核实为正确 |
| Aunty Rosie 11.30 来 | `text/ch69_chapter_69_li_yen.txt:43` “around 11.30 a.m.” | 成立 | 已核实为正确 |
| 她六点前回来 | `text/ch69_chapter_69_li_yen.txt:49` “‘I’ll be back before six,’ she said.” | 成立 | 已核实为正确 |
| 母亲的手曾比她快 | `text/ch69_chapter_69_li_yen.txt:28` “Those hands had once worked faster than hers ever could.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 20–54）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她希望替母亲承受」：`text/ch69_chapter_69_li_yen.txt:37` 原文 “wishing she could take some of her mother’s suffering for herself.”，属实。
- 「药效是双刃的」：`text/ch69_chapter_69_li_yen.txt:7` 原文 “On some days, it brought relief. On others, the involuntary movements began.”，属实。
