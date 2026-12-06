# ch36 · T3 判定表

- 章：`ch36 the same voice.md`；原文 `text/ch36_chapter_36_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 40 | ✅ | ✅ 声音比脸更重、同样的音高节奏句尾 | 说者�� Li Yen；听着是 Nicole | 通过 |
| 原句 2 | 48 | ✅ | ✅ 我是被收养的、折进背景、如今涌出、不可能是巧合 | 念头的主人是 Nicole | 通过 |
| 原句 3 | 32 | ✅ | ✅ 远处抬头、表情一闪、Nicole 迎住目光、还没完 | 抬头的是 Li Yen；注视的是 Nicole | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Li Yen 在 Capital PR 做公关 | `text/ch36_chapter_36_nicole.txt:14` “‘Yes. I’m with the PR team,’ Li Yen said. ‘Capital PR.’” | 成立 | 已核实为正确 |
| Serene 说她俩一模一样 | `text/ch36_chapter_36_nicole.txt:43` “‘You look exactly like her,’ Serene said” | 成立 | 已核实为正确 |
| Nicole 记下名字 | `text/ch36_chapter_36_nicole.txt:76` “She noted the name again. Li Yen.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 32–48）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「声音比脸更让她震动」：`text/ch36_chapter_36_nicole.txt:9` 原文 “The sound of her voice hit Nicole harder than the sight of her face.”，属实。
- 「Li Yen 也不知道」：`text/ch36_chapter_36_nicole.txt:31` 原文 “Li Yen didn’t know. Of course she didn’t.”，属实；分析没有把知情权错给她。
