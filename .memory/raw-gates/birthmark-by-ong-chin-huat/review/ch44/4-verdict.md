# ch44 · T3 判定表

- 章：`ch44 you should be more careful.md`；原文 `text/ch44_chapter_44_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 22 | ✅ | ✅ 男人不天真、知道与承认不同、偏爱专属的虚构 | 主语是男人；判断者是她 | 通过 |
| 原句 2 | 30 | ✅ | ✅ 不为惹麻烦、有些事藏不住、她很聪明、不想她措手不及 | 写信者是匿名者；对象是她 | 通过 |
| 原句 3 | 17 | ✅ | ✅ 躺下、睡意来迟、邮件不肯离开脑子 | 失眠者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 发件人匿名 | `text/ch44_chapter_44_nicole.txt:7` “No sender name. No company logo.” | 成立 | 已核实为正确 |
| 她回“你找错人了” | `text/ch44_chapter_44_nicole.txt:55` “I think you have the wrong person.” | 成立 | 已核实为正确 |
| 对方回“我没有” | `text/ch44_chapter_44_nicole.txt:58` “a reply was in her inbox: I don’t.” | 成立 | 已核实为正确 |
| 她第一反应是烦不是怕 | `text/ch44_chapter_44_nicole.txt:31` “her first reaction annoyance rather than fear.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 17–30）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她开始猜是谁」：`text/ch44_chapter_44_nicole.txt:64` 原文 “She wondered who it could be.”，属实。
- 「她放不下」：`text/ch44_chapter_44_nicole.txt:88` 原文 “The menacing emails refused to leave her mind.”，属实。
