# ch02 · T3 判定表

- 章：`ch02 a daughter to adopt.md`；原文 `text/ch02_chapter_2_cynthia_au_yong.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 36 | ✅ | ✅ 母职=义务、事业未扎根 | 认同的主语是 Cynthia；“他的世界观”指丈夫 Mun Lee | 通过 |
| 原句 2 | 47 | ✅ | ✅ 阴阳平衡、她准备干预 | 想平衡的是她；被“干预”的对象是她的身体/生育 | 通过 |
| 原句 3 | 49 | ✅ | ✅ 美容院、双胞胎、送走一个 | 生下双胞胎的是 Cheras 的年轻夫妻；听到消息的是 Cynthia | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| Cynthia 第一次生产几乎要了她的命 | `text/ch02_chapter_2_cynthia_au_yong.txt:7` “Cynthia Au-Yong’s first pregnancy had nearly killed her.” | 成立 | 已核实为正确 |
| Mun Lee 满足于儿子 | `text/ch02_chapter_2_cynthia_au_yong.txt:16` “For Mun Lee, a son was sufficient.” | 成立 | 已核实为正确 |
| 她从小和一个弟弟一起长大 | `text/ch02_chapter_2_cynthia_au_yong.txt:16` “Since she grew up with a younger brother” | 成立 | 已核实为正确 |
| 美容师的消息带来同卵双胞胎 | `text/ch02_chapter_2_cynthia_au_yong.txt:31` “a young couple in Cheras who had just delivered identical twin daughters. They intended to give one away.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 36–49）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「丈夫 Ting Mun Lee 满足于儿子 Silas」看似推断：`text/ch02_chapter_2_cynthia_au_yong.txt:16` 原文 “For Mun Lee, a son was sufficient.”，属实。
- 「她从小和一个弟弟一起长大」：`text/ch02_chapter_2_cynthia_au_yong.txt:16` 原文 “Since she grew up with a younger brother”，属实。
- 「收养在这里不是善举，而是交易的开端」看似过度解读：`text/ch02_chapter_2_cynthia_au_yong.txt:37` 原文 “This time, it felt different.” 与 `:40` “She had waited for this opportunity for years.”，她的动机确有交易性，判为解读而非事实断言。
