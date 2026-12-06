# ch49 · T3 判定表

- 章：`ch49 you look like my daughter.md`；原文 `text/ch49_chapter_49_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 36 | ✅ | ✅ 眯眼看、放眼镜、前倾、对 Nicole 说像女儿 | 说话者是父亲；对象是 Nicole | 通过 |
| 原句 2 | 45 | ✅ | ✅ 忽然不自在、Li Yen 垫枕递水、动作微小却显出她没学过的东西 | 照护者是 Li Yen；观察者是 Nicole | 通过 |
| 原句 3 | 31 | ✅ | ✅ 母亲说“那女孩很像你”、她答“只是朋友”、母亲又睡着 | 说者是母亲；被说者是 Nicole | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她从未请人回家 | `text/ch49_chapter_49_li_yen.txt:16` “She’d never invited anyone home before” | 成立 | 已核实为正确 |
| 四个蛋挞 | `text/ch49_chapter_49_li_yen.txt:37` “the plate of four egg tarts.” | 成立 | 已核实为正确 |
| 母亲说“她长得很像你” | `text/ch49_chapter_49_li_yen.txt:104` “‘She looks so much like you.’” | 成立 | 已核实为正确 |
| 像老朋友叙旧 | `text/ch49_chapter_49_li_yen.txt:94` “it was like catching up with an old friend.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 31–45）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「父亲说‘你长得像我女儿’」：`text/ch49_chapter_49_li_yen.txt:46` 原文 “‘You look like my daughter,’ he said finally, to Nicole.”，属实；施事方向是父亲对 Nicole 说。
- 「Nicole 觉得房子‘真实’」：`text/ch49_chapter_49_li_yen.txt:37` 原文 “It’s … real.”，属实。
