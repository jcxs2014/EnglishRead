# ch30 · T3 判定表

- 章：`ch30 six years later.md`；原文 `text/ch30_chapter_30_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 35 | ✅ | ✅ 闹钟前醒来、身体训练出来、像士兵或新手母亲 | 动作主语是她 | 通过 |
| 原句 2 | 40 | ✅ | ✅ 信封里的 SPM 复印件与半填申请表、名字整齐、多年没填 | 发现者与未完成者都是她 | 通过 |
| 原句 3 | 22 | ✅ | ✅ 盯着表格、撕碎、丢进垃圾桶、“有些事最好别碰” | 撕的人是她；对象是自己的旧物 | 通过 |
| 原句 4 | 31 | ✅ | ✅ 身心俱疲、来自持续被需要、一松手就全盘散掉 | 承受者是她；需要她的是父母与工作 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 时间跳到六年后 | `text/ch30_chapter_30_li_yen.txt:7` “Six years later” | 成立 | 已核实为正确 |
| 父亲放弃开卡车 | `text/ch30_chapter_30_li_yen.txt:16` “His failing eyesight had forced him to give up lorry driving.” | 成立 | 已核实为正确 |
| 母亲需人帮忙洗澡穿衣 | `text/ch30_chapter_30_li_yen.txt:19` “She now needed help even with bathing and dressing.” | 成立 | 已核实为正确 |
| 撕掉申请表 | `text/ch30_chapter_30_li_yen.txt:37` “She stared at the half-filled form before tearing it up and dropping it into the bin.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 22–40）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她撕掉了申请表」：`text/ch30_chapter_30_li_yen.txt:37` 原文，属实。
- 「第二天她依旧在闹钟前起身」：`text/ch30_chapter_30_li_yen.txt:55` 原文 “Still, she got up the next morning before the alarm rang.”，属实。
