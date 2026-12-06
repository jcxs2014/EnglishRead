# ch19 · T3 判定表

- 章：`ch19 the green brocade dress.md`；原文 `text/ch19_chapter_19_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 24 | ✅ | ✅ 全职读书无收入、全职工作无法读书 | 假设的主语是她；两个时间是受事 | 通过 |
| 原句 2 | 27 | ✅ | ✅ 深绿锦缎裙、更重、改过下摆、不时髦但完好 | 拿着与判断的是她 | 通过 |
| 原句 3 | 26 | ✅ | ✅ 重新挂衣、轻轻关柜、明天走进不同的房间 | 动作主语是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Aunty Rosie 住 Unit 8、退休教师、寡妇 | `text/ch19_chapter_19_li_yen.txt:28` “Aunty Rosie, a retired school teacher and widow who lived in Unit 8 downstairs” | 成立 | 已核实为正确 |
| 上次穿裙子是三年前的颁奖礼 | `text/ch19_chapter_19_li_yen.txt:43` “The last time she had dressed for something that mattered was Form Five prize-giving. Three years ago.” | 成立 | 已核实为正确 |
| 面试邀请她读了两遍 | `text/ch19_chapter_19_li_yen.txt:34` “she read the email twice before believing it.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 24–27）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「裙子改过一次，也许两次」：`text/ch19_chapter_19_li_yen.txt:70` 原文 “lengthened once, perhaps twice”，属实。
- 「她把简历写成照护者」：`text/ch19_chapter_19_li_yen.txt:31` 原文 “Primary caregiver to a parent with a chronic condition.”，属实。
