# ch50 · T3 判定表

- 章：`ch50 who else is watching.md`；原文 `text/ch50_chapter_50_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 49 | ✅ | ✅ 想起旧楼窄厨房、父母在隔壁、靠日常与必需的生活、羡慕 | 羡慕者是她；被羡慕的是 Li Yen 的家 | 通过 |
| 原句 2 | 24 | ✅ | ✅ 礼貌近乎无害、正因如此才不安、同一个匿名账号 | 发件人是匿名者；收件人是她 | 通过 |
| 原句 3 | 30 | ✅ | ✅ 安静令人窒息、余地很小、门外有人知道太多 | 被围住的是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她羡慕 Li Yen | `text/ch50_chapter_50_nicole.txt:13` “Nicole felt something unexpected: envy.” | 成立 | 已核实为正确 |
| 邮件礼貌得近乎无害 | `text/ch50_chapter_50_nicole.txt:28` “polite, almost benign” | 成立 | 已核实为正确 |
| 她把手机关进抽屉 | `text/ch50_chapter_50_nicole.txt:61` “placed it in the drawer beside her bed.” | 成立 | 已核实为正确 |
| 她只去过 Li Yen 家 | `text/ch50_chapter_50_nicole.txt:31` “She had only been to Li Yen’s flat.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 24–49）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她想到 Mr Fixer 的账户」：`text/ch50_chapter_50_nicole.txt:52` 原文 “the account he had instructed her to open”，属实。
- 「她没回过匿名者」：`text/ch50_chapter_50_nicole.txt:58` 原文 “Any response would feel like surrender.”，属实。
