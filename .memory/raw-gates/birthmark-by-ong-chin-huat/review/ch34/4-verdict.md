# ch34 · T3 判定表

- 章：`ch34 their eyes met.md`；原文 `text/ch34_chapter_34_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 32 | ✅ | ✅ 兴奋与抽离混合、喜欢看人也喜欢被看 | 感受者是她 | 通过 |
| 原句 2 | 38 | ✅ | ✅ 全场气氛一转、Candy 不需宣告自己 | 入场者是 Candy；观察者是她 | 通过 |
| 原句 3 | 15 | ✅ | ✅ 同一张脸、骨相、眼睛，其他都不同 | 被比较的是两个女人 | 通过 |
| 原句 4 | 32 | ✅ | ✅ 发晕、不是相似而是精确、抬头、目光相遇 | 抬头的是那个女人（女），原文 “The woman” | 已修（原「他抬头」） |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Candy Fong 是 Datin Sri | `text/ch34_chapter_34_nicole.txt:49` “Candy Fong. Datin Sri.” | 成立 | 已核实为正确 |
| Candy 穿 Saint Laurent 与 Miu Miu | `text/ch34_chapter_34_nicole.txt:49` “orange Saint Laurent silk top paired with Miu Miu trousers” | 成立 | 已核实为正确 |
| 两人目光相遇 | `text/ch34_chapter_34_nicole.txt:91` “Their eyes met.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 1（指代错，已修），提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 15–38）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「全场忽然安静」：`text/ch34_chapter_34_nicole.txt:49` 原文 “heads turned imperceptibly while conversations paused.”，属实。
- 「Candy 的笑自然不造作」：`text/ch34_chapter_34_nicole.txt:73` 原文 “Candy laugh, spontaneous and unpretentious.”，属实。
