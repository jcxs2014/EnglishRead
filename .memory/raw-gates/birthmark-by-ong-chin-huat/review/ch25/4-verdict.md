# ch25 · T3 判定表

- 章：`ch25 first day.md`；原文 `text/ch25_chapter_25_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 37 | ✅ | ✅ 十分钟准备、取母亲的裙子和印花衬衫 | 穿衣者是她；衣服属于母亲 | 通过 |
| 原句 2 | 30 | ✅ | ✅ 玻璃隔断里的自己、不搭的衣服、像雕刻出的自信 | 观察者是她；被看的是她与 Jessica | 通过 |
| 原句 3 | 34 | ✅ | ✅ 一句 LinkedIn 打破僵局、两人都还生涩 | 说话者是 Deepa；听见的是她与 Nadia | 通过 |
| 原句 4 | 19 | ✅ | ✅ 任务简单近乎机械、不知是否属于这里、但打算学 | 执行者是 Li Yen | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Aunty Rosie 来帮忙午饭 | `text/ch25_chapter_25_li_yen.txt:10` “Aunty Rosie would be coming by later to help with lunch.” | 成立 | 已核实为正确 |
| 她穿母亲的旧衣 | `text/ch25_chapter_25_li_yen.txt:7` “into her mother’s wardrobe” | 成立 | 已核实为正确 |
| 实习生上个月入职 | `text/ch25_chapter_25_li_yen.txt:31` “They joined last month.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 19–37）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她穿母亲的旧衣」：`text/ch25_chapter_25_li_yen.txt:7` 原文 “reached again into her mother’s wardrobe”，属实。
- 「公司专做生活方式与奢侈品牌」：`text/ch25_chapter_25_li_yen.txt:85` 原文 “we specialize in lifestyle and luxury brands”，属实。
