# ch37 · T3 判定表

- 章：`ch37 the plastic sheet.md`；原文 `text/ch37_chapter_37_li_yen.txt`
- R1 素读：`1-suread.json`（独立子��理，只读 text；8 条事实，锚点经字符区间核验；事实 5 的 anchor 已恢复为 span 全文）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 39 | ✅ | ✅ 反复回放、想找破绽、找不到 | 回放者是她；对象是那女人 | 通过 |
| 原句 2 | 32 | ✅ | ✅ 真实就是她的生活、问题不受欢迎地冒起、怎么会有人过着完全不同的人生 | 提问者是她 | 通过 |
| 原句 3 | 43 | ✅ | ✅ 喊、母亲不转身、只看另一个女孩并抚发、醒来听见咳嗽 | 叫的是她；被母亲抚发的是另一个女孩 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Aunty Rosie 留条 | `text/ch37_chapter_37_li_yen.txt:43` “Had to go early today, sister unwell. Sorry.” | 成立 | 已核实为正确 |
| 她无妆去上班 | `text/ch37_chapter_37_li_yen.txt:46` “Hair simply styled and no make-up.” | 成立 | 已核实为正确 |
| 醒来听见父亲咳嗽 | `text/ch37_chapter_37_li_yen.txt:106` “Li Yen woke to the sound of her father coughing in the next room.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 32–43）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她强迫自己不去想」：`text/ch37_chapter_37_li_yen.txt:76` 原文 “She forced herself not to dwell on it.”，属实。
- 「梦里她变回孩子」：`text/ch37_chapter_37_li_yen.txt:82` 原文 “She was a child again”，属实。
