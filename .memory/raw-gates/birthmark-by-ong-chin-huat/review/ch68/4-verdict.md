# ch68 · T3 判定表

- 章：`ch68 the sums.md`；原文 `text/ch68_chapter_68_cynthia.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 35 | ✅ | ✅ 选择不去质问、不是没证据也不是怕答案、算过账、离婚毁多于修 | 决定者是她；对象是丈夫 | 通过 |
| 原句 2 | 44 | ✅ | ✅ 多年以前站在同房间、拿着面霜排练、第二天把话咽下、睁着眼睛选择 | 排练者与选择者都是她 | 通过 |
| 原句 3 | 40 | ✅ | ✅ 关灯、既不受伤也不绝望、侧身躺下、习惯性留出位置 | 留位者是她；位置是给丈夫的 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她算过账 | `text/ch68_chapter_68_cynthia.txt:31` “because she had done the sums.” | 成立 | 已核实为正确 |
| 七年之痒 | `text/ch68_chapter_68_cynthia.txt:25` “the seven-year itch” | 成立 | 已核实为正确 |
| 她留出空位 | `text/ch68_chapter_68_cynthia.txt:52` “leaving room beside her out of habit.” | 成立 | 已核实为正确 |
| 婚姻仍维持表面 | `text/ch68_chapter_68_cynthia.txt:34` “He maintained appearances.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 35–44）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她没有质问丈夫」：`text/ch68_chapter_68_cynthia.txt:28` 原文 “She did not confront him.”，属实。
- 「她睁着眼睛做了选择」：`text/ch68_chapter_68_cynthia.txt:46` 原文 “She had made her choice with her eyes open.”，属实。
