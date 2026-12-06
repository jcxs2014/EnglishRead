# ch92 · T3 判定表

- 章：`ch92 not nicole.md`；原文 `text/ch92_chapter_92_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；9 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 15 | ✅ | ✅ 若回去有指纹、文件、审查；拒绝则问题跟随 | 承受者是她 | 通过 |
| 原句 2 | 38 | ✅ | ✅ 镜中被打磨的自己、手镯、曾经的证据、如今很沉 | 看者与感受者都是她 | 通过 |
| 原句 3 | 25 | ✅ | ✅ 对空房间说不是 Nicole、手机又震、她没有接 | 说话者是她；来电者未名 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她说自己不是 Nicole | `text/ch92_chapter_92_li_yen.txt:76` “‘I’m not Nicole,’ she said softly” | 成立 | 已核实为正确 |
| 她摘下手镯 | `text/ch92_chapter_92_li_yen.txt:73` “She slid it off” | 成立 | 已核实为正确 |
| 她没有接电话 | `text/ch92_chapter_92_li_yen.txt:79` “She did not answer it.” | 成立 | 已核实为正确 |
| Mr Fixer 说四十八小时 | `text/ch92_chapter_92_li_yen.txt:37` “within forty-eight hours.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 15–38）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「Winston 想要正式」：`text/ch92_chapter_92_li_yen.txt:61` “Formal meant fixed. Fixed meant visible.”，属实。
- 「她说会考虑」：`text/ch92_chapter_92_li_yen.txt:82` “I’ll think about it” 邻域，属实。
