# T1 自检 · what-the-chrysalis-keeps-by-mica-merrill-rice（2026-12-04，同会话）

抽样章（先定后读）：ch01、ch06、ch11、ch16、ch21、ch26、ch31、ch36、ch41、ch46、ch49（11/49；>40 章按 1/5 且 ≥10，首末必含，其余等距取 5）——理由：覆盖两条 POV、两个时间线的关键转折（身份揭底 ch45 邻章 ch46、真 Sasha 出现 ch41 邻域）与尾声。

## 改前 → 改后（每条附原文依据）

| # | 位置 | 改前 | 改后 | 原文依据 |
|---|---|---|---|---|
| 1 | 00_概述.md 抬头 | Imogen「NOW」31 章 / Fiona「THEN」17 章 | Imogen「NOW」32 章 + 1 章「IMOGEN. THEN」/ Fiona「THEN」15 章 | text/ POV 行实测：IMOGEN.NOW 32 件、FIONA.THEN 15 件、ch46 为 IMOGEN.THEN |
| 2 | 00_概述.md 故事梗概 10 | 顶替身份十五年的 Fiona | 顶替身份十年的 Fiona | ch03「i’m 28 already」+ ch46 十八岁 + ch49「Fifteen years」⇒ 主线在第十年 |
| 3 | 00_概述.md 主题一 | Fiona 顶替 Sasha 十五年、Imogen 顶替 Red 十五年 | 十年 / Red 这个名字躲了一年 | ch03「since I arrived a year ago」 |
| 4 | 00_金句精选 ⑦ | Fiona 十五年 / Imogen 十五年 | 十年 / 一年 | 同上 |
| 5 | ch45 分析 ×2 | 跨越十五年 / 记了十五年 | 十年 | 同上 |
| 6 | 00_情感节点 节点九 | 十五年后掐死真 Sasha | 十年后 | 同上 |
| 7 | ch48 读者视角 | 她十五年后的生活方式 | 她五年后的生活方式 | ch48 为第十年，epilogue 为第十五年 |
| 8 | ch18 分析 ×2 | 只有四个字 / 不到四十个字 | 只有三个词 / 四十四个词 | 「Welcome to Swallowtail」3 词；该段实测 44 词 |
| 9 | ch22 分析 | 反驳只有九个词 | 六个词 | 「I never asked to be saved.」6 词 |
| 10 | ch28 分析 | 转折只用三个字 | 只用一个词 | 「Sevrin?!」1 词 |
| 11 | ch01 / ch10 / ch13 / ch21 / ch36 / ch48 ×3 | 两个词（cold and slender）/ 三个字（at last）/ 三个字（On cue）/ 五个词（Rage replaces pain）/ 四个词（nothing but time）/ 四个词 ×3（We made it、对话、release the truth） | 三个词 / 两个词 / 两个词 / 三个词 / 三个词 / 三个词；对话六词 | 逐条按英文词数实点 |

## 门禁与预筛

- `gate.sh`：EXIT=0·正门 0 条阻断型·49 md/49 text 偏移 +0·verbatim 358/358·overview 52/52（概述无引语形态，金句 25/25、情感 27/27）·check_vocab FAIL 0·fragments 0 MISS。
- `assertion_scan.py`：542 行候选，六类人读：①②③⑥ 读全量，④⑤ 各抽 20 行；命中以上 11 条计数/时间类，已全修。
- `audit_numbers.py`：全书数字类逐条过；「N 个词/字」全部人工点数（上表 8–11）。
- 抽样章复用 suread 清单（ch01/06/11/16/21/26/31/36/41/46/49 均 PASS，锚点全命中）；抽 3 条回源（ch11 紫色针头、ch31 钳子、ch49 三十六岁）均一致。
- 总览三篇全篇人判：概述 11 段（发现 #2/#3）、金句 25 条（发现 #4）、情感节点 10 个（发现 #6）。

## 结论

阻断 11 条（全部为「数字/时间/词数」同族，分布在概述 3、金句 1、ch45 2、ch48 2、ch18 2、ch22/ch28/ch01/ch10/ch13/ch21/ch36 各 1），已全修并复跑绿。按规则「查出 ≥3 条阻断」已执行 T2 等效全扫（assertion_scan 542 行 + audit_numbers 全书 + 计数人工点算），T2 新增 0。
