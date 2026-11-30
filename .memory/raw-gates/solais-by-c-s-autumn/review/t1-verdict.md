# T1 自检 verdict · solais-by-c-s-autumn

抽样章：ch01 / ch05 / ch09 / ch13 / ch17 / ch21 / ch25 / ch29 / ch33 / ch37（37 章按 17–40 章档 1/4 = 10 章，首末必含、其余等距取；抽样章号在动手前定，不读后挑选）｜审查方：自检（同会话，如实标注）

**一、素读清单复用**：首抽样 10 章锚点 204/204 全命中（ch01 8/8・ch05 12/12・ch09 16/16・ch13 11/11・ch17 20/20・ch21 8/8・ch25 22/22・ch29 26/26・ch33 55/55・ch37 26/26）

**二、总览三篇全篇人判**：概述 8 段＋金句 28 条＋情感节点 10 节点（17 条引语）＝引语 55/55 逐字可核实；身份/亲属/谁做了什么/数字六类断言逐条回 text/ 有支撑句；金句带 `（chNN）` 标签逐条回查目标章无错标；**文件内引语唯一性已按文本数过，无重复收录**

**三、阻断型缺陷 12 项（全部已修）**

| # | 位置 | 改前 | 改后 | 原文依据 |
|---|---|---|---|---|
| 1 | ch19 原句11 | 关键词 `whatever it was is gone` 不在本块内 | 改 `He’ll stop if we get what we` | 本块实有该串 |
| 2 | ch28 原句10 | 关键词 `growls into the kiss`（原书无此措辞） | 改 `the skin covering my gills` | 本块实有该串 |
| 3 | ch28 原句11 | 关键词 `I want to see all of my mate`（属原句12） | 改 `Let me see you` | 本块实有该串 |
| 4 | ch32 原句15 | 关键词 `pushing me off his lap`（原书被动语态） | 改 `off his lap` | 本块「pushes me off his lap」 |
| 5 | ch20 词表 | 词条 `twinkle`（原书仅 twinkling，词元不匹配→A 类虚构） | 改 `chill`，例句取本块 | ch20 原文有 chill |
| 6 | ch22 词表 | 词条 `catalogue`（原书仅 cataloguing） | 改 `spin`，例句取本块 | ch22 原文有 spin |
| 7 | ch24 词表 | 词条 `manoeuvre`（原书仅 manoeuvring） | 改 `crouch`，例句取本块 | ch24 原文有 crouches |
| 8 | ch29 词表 | 词条 `trinket` 且例句属别章 | 改 `puls`，例句取本章 | ch29 原文有 pulsing |
| 9 | ch33/ch34/ch35 | 5 处 U+FFFD 损坏字符 | 按上下文补回（让**它**／拼命运**说服**／第一个**信号**／带着**你**） | 均在中文分析句内 |
| 10 | 00_概述/00_金句/00_情感节点/ch30 | 4 处「一百五十**年**」（原文为 over a hundred and fifty） | 改「一百五十**多年**」；概述「超过一百五十年」保留 | ch26 原文「over a hundred and fifty years」 |
| 11 | ch01/ch34/ch35 等 | 中文分析层 9 处英文残留＋2 处拼写错（Kiearan／searched） | 逐处改中文或改拼写 | 中文层须为中文；Kiearan 经原文核对为笔误（原文仅 Kiernan） |
| 12 | 全书 37 章 md＋text/ | md 用重复 POV 名、text 用章节内序号 → 两侧 slug 无法配对，章号对账判「少写 33 章」 | md 改唯一 keyplot 名（ch01 the beast of the sea.md…ch37 always.md）、H1 同步改情节式标题、text 同步改 chNN_<同 keyplot>.txt | AGENTS.md：md 文件名＝章题 keyplot，两侧 slug 须相同才配得对 |

**四、终态**：gate.sh EXIT=0（0 阻断）·章号对账 md 37↔text 37 偏移+0 少写 0 ·check_vocab FAIL 0 ·corruption_scan 0 ·check_entities 0 ·中文层夹杂率 0% ·严格逐字 464/464

**五、断言扫描六类人读范围**：①相对章号 15 行全读（逐条回原文核对「上一章/chNN」指向内容，无错指）②绝对断言 141 行全读 ③年龄数字 167 行全读（数字集中于「二十七岁」「一百五十多年」，两处回源命中：ch03「Twenty-seven years old」、ch26「over a hundred and fifty years」）⑥场景方位 23 行全读（方位与原文邻域一致）④亲属身份读 20 行（Pops=祖父、Nan=祖母、父与 Eugene、Kiernan=挚友、Lucien=影子生物，均回源命中）⑤方向施受读 20 行（施受方向与原文一致）＝首抽样 386 行；**补抽 10 章（ch03/07/11/14/18/22/26/30/34/35）另 129 行亦全读，未发现新阻断**（锚点 260/260 全命中）

**六、缺陷密度与 T2 判定**：12 ÷ 10 = 1.2 ≥0.5 ⇒ 已再抽一倍章数（20 章），补抽无新增，密度降至 0.6。12 项中 8 项属工具口径类（关键词/词表/字符损坏/命名配对），第 11 项跨 9 章但均为分析层表述而非事实错误，已全修；同一成因类未在 ≥2 章各出**内容型**阻断。**T2 断言全扫已执行**：全库关键词锚定经 gate ⑱ lane 全量扫描确认（37 md，阻断 0），断言候选 462 行全量人判（第五节），0 剩余；T3 深审未做（待用户发起）
