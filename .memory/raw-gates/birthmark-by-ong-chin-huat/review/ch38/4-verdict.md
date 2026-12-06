# ch38 · T3 判定表

- 章：`ch38 so this was who she was.md`；原文 `text/ch38_chapter_38_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 33 | ✅ | ✅ 只有相似可否认、只有声音可找理由、合起来无法忽略 | 判断者是她 | 通过 |
| 原句 2 | 27 | ✅ | ✅ 她被震动、对方困惑是真的、两人都是被扔进来的 | 被震动的是她；被扔进来的是两人 | 通过 |
| 原句 3 | 30 | ✅ | ✅ 像素里也无可错认、盯得太久、她不是“她”时的样子 | 看的人是她；照片里是 Li Yen | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Nicole 是被收养的 | `text/ch38_chapter_38_nicole.txt:10` “She was adopted.” | 成立 | 已核实为正确 |
| Serene 是朋友 | `text/ch38_chapter_38_nicole.txt:7` “They had met months earlier on SweetMeets” | 成立 | 已核实为正确 |
| Candy Fong 是 Aleni 创始人 | `text/ch38_chapter_38_nicole.txt:34` “the Aleni founder’s name” | 成立 | 已核实为正确 |
| Li Yen 在 Capital PR | `text/ch38_chapter_38_nicole.txt:28` “the Capital PR logo… the agency’s page” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 27–33）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她还没准备好发消息」：`text/ch38_chapter_38_nicole.txt:82` 原文 “She wasn’t ready. Not yet.”，属实。
- 「她盯着照片比预想的久」：`text/ch38_chapter_38_nicole.txt:88` 原文 “Nicole stared at the photograph a little longer than she intended.”，属实。
