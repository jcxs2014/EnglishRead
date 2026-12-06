# ch74 · T3 判定表

- 章：`ch74 bending without breaking.md`；原文 `text/ch74_chapter_74_bali.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 35 | ✅ | ✅ 怀疑疗愈话术、却被朴素留住、它承诺净化 | 感受者是她 | 通过 |
| 原句 2 | 34 | ✅ | ✅ 先走上阳台、望着稻田农人、被景色催眠 | 行动者是 Li Yen | 通过 |
| 原句 3 | 29 | ✅ | ✅ 手机震动、她没有看、稻叶弯而不折 | 持有手机的是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她在几周前订了这里 | `text/ch74_chapter_74_bali.txt:16` “weeks earlier” | 成立 | 已核实为正确 |
| Li Yen 是第一次出国（离开照护） | `text/ch77_chapter_77_bali.txt:31` “‘This is my first overseas trip’”（跨章支持） | 成立 | 已核实为正确 |
| 农人在稻田里 | `text/ch74_chapter_74_bali.txt:28` “workers in conical hats floated slowly through the fields.” | 成立 | 已核实为正确 |
| 她没有看手机 | `text/ch74_chapter_74_bali.txt:43` “She did not look at it.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 29–35）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她被景色催眠」：`text/ch74_chapter_74_bali.txt:28` 原文 “hypnotized by the movement.”，属实。
- 「她半信半疑地看疗愈话术」：`text/ch74_chapter_74_bali.txt:16` 原文 “with mild scepticism”，属实。
