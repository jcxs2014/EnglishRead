# ch54 · T3 判定表

- 章：`ch54 you had a sister once.md`；原文 `text/ch54_chapter_54_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；7 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 34 | ✅ | ✅ 不合顺序、像放错餐具、她等解释、母亲已飘走 | 说话者是母亲；听着是女儿 | 通过 |
| 原句 2 | 25 | ✅ | ✅ 名字留住、Cynthia、对方不确定 | 回忆者是远亲；听见者是她 | 通过 |
| 原句 3 | 35 | ✅ | ✅ 停顿、母亲转身、“Subang Jaya，一个好人家” | 回答者是母亲；被安置的是送走的婴儿 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 美容院这条细节 | `text/ch54_chapter_54_li_yen.txt:40` “A beauty salon.” | 成立 | 已核实为正确 |
| 母亲说 Subang Jaya | `text/ch54_chapter_54_li_yen.txt:70` “‘Subang Jaya,’ she said.” | 成立 | 已核实为正确 |
| 她打给远亲 | `text/ch54_chapter_54_li_yen.txt:46` “stopping at a name she had not contacted in years.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 25–35）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她当时没有追问」：`text/ch54_chapter_54_li_yen.txt:28` 原文 “Li Yen had not pursued it then.”，属实。
- 「她出门后扶着墙」：`text/ch54_chapter_54_li_yen.txt:76` 原文 “she stood with one hand resting against the wall.”，属实。
