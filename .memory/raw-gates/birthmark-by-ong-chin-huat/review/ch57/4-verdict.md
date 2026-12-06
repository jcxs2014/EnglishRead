# ch57 · T3 判定表

- 章：`ch57 the same address.md`；原文 `text/ch57_chapter_57_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 34 | ✅ | ✅ 沉默悬着、母亲放下叉子、明白成形、问“我是双胞胎吧” | 问者是女儿；被问者是母亲 | 通过 |
| 原句 2 | 27 | ✅ | ✅ 同一地址、去过的公寓、不知跨过什么门槛、合上文件夹 | 认出者是她；地址属于生母家 | 通过 |
| 原句 3 | 47 | ✅ | ✅ 熟知的生活不再讲得通、成人决定她的未来、另一条人生平行、不再浪费时间 | 被决定者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她有一个双胞胎 | `text/ch57_chapter_57_nicole.txt:34` “‘I have a twin,’ she said, ‘don’t I?’” | 成立 | 已核实为正确 |
| 地址正是她去过的公寓 | `text/ch57_chapter_57_nicole.txt:52` “It was the same address. The flat she had visited.” | 成立 | 已核实为正确 |
| 熟知的生活不再讲得通 | `text/ch57_chapter_57_nicole.txt:55` “The life she had always known no longer made sense.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 27–47）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她不是抽象的传说」：`text/ch57_chapter_57_nicole.txt:52` 原文 “not as an abstract twin, not as a story deferred”，属实。
- 「母亲的道歉没有具体内容」：`text/ch57_chapter_57_nicole.txt:40` 原文 “Cynthia apologized without specificity.”，属实。
