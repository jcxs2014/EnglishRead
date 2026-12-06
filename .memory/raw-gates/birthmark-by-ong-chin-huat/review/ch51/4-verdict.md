# ch51 · T3 判定表

- 章：`ch51 sole caregiver.md`；原文 `text/ch51_chapter_51_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 25 | ✅ | ✅ 先闻到气味、母亲僵硬脸朝墙、床单脏了 | 承受者是母亲；发现者是女儿 | 通过 |
| 原句 2 | 40 | ✅ | ✅ 手抖不是累、是唯一照护者的重担、愧疚、角色颠倒、悲哀 | 施动者是她；被照护的是母亲 | 通过 |
| 原句 3 | 36 | ✅ | ✅ 不只是活多、生活变窄、母亲失尊严、接受无人来帮 | 承受者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她是唯一照护者 | `text/ch51_chapter_51_li_yen.txt:43` “a sole caregiver” | 成立 | 已核实为正确 |
| 她干活时手抖 | `text/ch51_chapter_51_li_yen.txt:28` “Her hands shook as she worked.” | 成立 | 已核实为正确 |
| 母亲终于打盹 | `text/ch51_chapter_51_li_yen.txt:52` “When her mother finally dozed off” | 成立 | 已核实为正确 |
| 是累积而不是活多 | `text/ch51_chapter_51_li_yen.txt:49` “It was the accumulation of everything” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 25–40）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她先做事，后发抖」：`text/ch51_chapter_51_li_yen.txt:28` 原文先写清理换衣，再写 “Her hands shook as she worked.”，属实。
- 「她不再等人来帮」：`text/ch51_chapter_51_li_yen.txt:49` 原文 “the acceptance that there was no one coming to help.”，属实。
