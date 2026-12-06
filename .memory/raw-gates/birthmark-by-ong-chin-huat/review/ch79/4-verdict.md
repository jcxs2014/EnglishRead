# ch79 · T3 判定表

- 章：`ch79 two people.md`；原文 `text/ch79_chapter_79_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 16 | ✅ | ✅ 死亡宣告、措辞像程序不像终局 | 说话者是警员；被告知的是 Li Yen | 通过 |
| 原句 2 | 35 | ✅ | ✅ 照片里的脸、毫无表情地看、相似但非她、自己的护照在崖底 | 看者是 Li Yen；照片里是 Nicole | 通过 |
| 原句 3 | 43 | ✅ | ✅ 没有哭、不知何时会、一直像两个人活、想过 Nicole 是否一样 | 感受者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她没有哭 | `text/ch79_chapter_79_li_yen.txt:60` “She did not cry.” | 成立 | 已核实为正确 |
| 她像两个人活着 | `text/ch79_chapter_79_li_yen.txt:64` “She had always lived as two people” | 成立 | 已核实为正确 |
| 护照不是她的 | `text/ch79_chapter_79_li_yen.txt:52` “it was not her.” | 成立 | 已核实为正确 |
| 她被要求回港口 | `text/ch79_chapter_79_li_yen.txt:76` “She was instructed to return to the harbour” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 16–43）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她没有为自己留出表演的余地」：`text/ch79_chapter_79_li_yen.txt:60` 原文，属实。
- 「她被要求回港口」：`text/ch79_chapter_79_li_yen.txt:76` 原文，属实；施事方向是警方要求她。
