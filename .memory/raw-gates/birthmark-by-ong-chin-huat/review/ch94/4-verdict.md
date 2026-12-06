# ch94 · T3 判定表

- 章：`ch94 hungry ghost money.md`；原文 `text/ch94_chapter_94_li_yen.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 16 | ✅ | ✅ 骂他混蛋、竟敲诈亲妹妹 | 说话者是她；被骂者是 Silas | 通过 |
| 原句 2 | 48 | ✅ | ✅ 镜中看见他打开袋子、明白是废纸、踢向空中 | 观察者是她；施动者是 Silas | 通过 |
| 原句 3 | 45 | ✅ | ✅ 打开外壳、取出存储卡、想到 Nicole、收进口袋 | 行动者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Silas 是她的哥哥 | `text/ch94_chapter_94_li_yen.txt:34` “blackmail your own sister”（并见 ch93:55 “Nicole’s own brother”） | 成立 | 已核实为正确 |
| 她把第二袋扔出窗外 | `text/ch94_chapter_94_li_yen.txt:49` “She threw it out the window.” | 成立 | 已核实为正确 |
| 她取走了记录仪存储卡 | `text/ch94_chapter_94_li_yen.txt:88` “The microSD card slid out easily” | 成立 | 已核实为正确 |
| 她没有停车 | `text/ch94_chapter_94_li_yen.txt:79` “Li Yen did not stop.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 16–48）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她的手抖到回家才停」：`text/ch94_chapter_94_li_yen.txt:91` 原文 “She did not stop shaking until she was inside Nicole’s apartment with the door locked.”，属实。
- 「他没有打开第一个袋子」：`text/ch94_chapter_94_li_yen.txt:19` 原文 “He had not opened it yet.”，属实。
