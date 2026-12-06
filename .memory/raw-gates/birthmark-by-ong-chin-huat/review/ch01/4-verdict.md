# ch01 · T3 判定表

- 章：`ch01 two heartbeats.md`；原文 `text/ch01_chapter_1_siew_kah_lai.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 7 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 41 | ✅ | ✅ 逐句翻译开篇宫缩，未越出引语 | 发紧/宫缩的主语是她（Kah Lai） | 通过 |
| 原句 2 | 55 | ✅ | ✅ 车里生产与念经、羊水、观音 | 祈祷的是 Kah Lai；观音是她祈求的对象 | 通过 |
| 原句 3 | 26 | ✅ | ✅ 医生检查与两个心跳 | 检查/倾听的是 Dr Lim；被检查的是 Kah Lai | 提示：末句提到引语外的“私人诊所”背景（text/ch01:55 成立） |
| 原句 4 | 32 | ✅ | ✅ 麻醉、声音变弱、求平安与男孩 | 被麻醉的是她；说话的是她 | ��过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 怀孕八月半 | `text/ch01_chapter_1_siew_kah_lai.txt:10` “Kah Lai was eight and a half months along.” | 成立 | 已核实为正确 |
| 两个心跳 | `text/ch01_chapter_1_siew_kah_lai.txt:61` “The heartbeat was there. With another beneath it.” | 成立 | 已核实为正确 |
| 她求一个男孩 | `text/ch01_chapter_1_siew_kah_lai.txt:79` “and please, please give me a boy.” | 成立 | 已核实为正确 |
| Ah Keong 怕血怕慌 | `text/ch01_chapter_1_siew_kah_lai.txt:49` “He did not trust himself with blood or panic.” | 成立 | 已核实为正确 |
| Dr Lim 考虑去对岸开私人诊所 | `text/ch01_chapter_1_siew_kah_lai.txt:55` “He had already been considering private practice across the border.” | 成立（引语外背景） | 提示 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（7 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 1
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 26–55）
- **断言**：阻断 0，提示 1，未核 0

## 已核实为正确

- 「Dr Lim 冷静专业，心里却盘算去对岸开私人诊所」看似编造：`text/ch01_chapter_1_siew_kah_lai.txt:55` 原文 “He had already been considering private practice across the border.”，属实；只是不在原句 3 的引语区间内。
- 「她求的不是健康，而是男孩」：`text/ch01_chapter_1_siew_kah_lai.txt:79` 原文 “Let us both be safe … and please, please give me a boy.”，两个愿望都在，后一个才是重点。
