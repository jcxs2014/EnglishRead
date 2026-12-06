# ch78 · T3 判定表

- 章：`ch78 the ladder gave way.md`；原文 `text/ch78_chapter_78_nusa_penida.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 45 | ✅ | ✅ 阳光照脸、一瞬失明、脚寻找下一级、木头塌下 | 被晃眼的是 Nicole；塌的是木头 | 通过 |
| 原句 2 | 18 | ✅ | ✅ 呼吸变成声音、一半倒气一半尖叫、身体向外扑 | 发出声音的是 Nicole | 通过 |
| 原句 3 | 36 | ✅ | ✅ 卡在岩与灌木间、角度不自然、头发里是枝叶、手臂折在身下非有意 | 被描述的是 Nicole | 通过 |
| 原句 4 | 22 | ✅ | ✅ 悬崖俯瞰死亡、什么也不表示、海水继续涨退 | 无施事；海与崖是自然主体 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她摔下悬崖 | `text/ch78_chapter_78_nusa_penida.txt:82` “the wood gave way beneath her” | 成立 | 已核实为正确 |
| 两人是姐妹 | `text/ch78_chapter_78_nusa_penida.txt:88` “her sister” | 成立 | 已核实为正确 |
| Nicole 喝了至少三杯 | `text/ch78_chapter_78_nusa_penida.txt:22` “three glasses of wine at least” | 成立 | 已核实为正确 |
| 她被找到时卡在岩缝 | `text/ch78_chapter_78_nusa_penida.txt:121` “lodged between rock and brush” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 18–45）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「Li Yen 伸手抓空」：`text/ch78_chapter_78_nusa_penida.txt:88` 原文 “her fingers brushed fabric and closed around air.”，属实。
- 「Nicole 前一晚喝了酒」：`text/ch78_chapter_78_nusa_penida.txt:22` 原文 “three glasses of wine at least”，属实。
