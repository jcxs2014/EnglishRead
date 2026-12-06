# ch09 · T3 判定表

- 章：`ch09 an only child after all.md`；原文 `text/ch09_chapter_9_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 27 | ✅ | ✅ 两个月有姐妹、之后成独生女、不是被宠的那种 | 主语是 Li Yen；境遇是施动者 | 通过 |
| 原句 2 | 38 | ✅ | ✅ 跪得更久、不求财不求运、只为两个女儿求保护 | 祈祷者是 Kah Lai；被保护的是两个女儿 | 通过 |
| 原句 3 | 33 | ✅ | ✅ 端详女儿的脸、想到外面的孩子、强压念头 | 看的是母亲；被看的是 Li Yen | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 哺乳四个月 | `text/ch09_chapter_9_li_yen.txt:22` “She breastfed for four months” | 成立 | 已核实为正确 |
| 送养钱付三个月房租、洗衣机、奶粉 | `text/ch09_chapter_9_li_yen.txt:22` “it had paid for three months of rent, a second-hand washing machine, and formula for the months ahead.” | 成立 | 已核实为正确 |
| 为两个女儿祈福 | `text/ch09_chapter_9_li_yen.txt:28` “for the daughter who slept beside her, and for the daughter who did not.” | 成立 | 已核实为正确 |
| 母亲端详女儿的脸 | `text/ch09_chapter_9_li_yen.txt:37` “Kah Lai studied her daughter’s face” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 27–38）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她用送养的钱补房租和奶粉」：`text/ch09_chapter_9_li_yen.txt:22` 原文，属实。
- 「一个在家里、一个在看不见的地方」：`text/ch09_chapter_9_li_yen.txt:28` 原文 “the daughter who slept beside her, and for the daughter who did not.”，属实。
