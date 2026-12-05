# ch08 The Radiolarian’s Tale · R3 漏/编/错对账

- 语料：`text/ch08_7_the_radiolarian_s_tale.txt`（12,840 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：8 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 放射虫是单细胞变形虫状生物，直径不超过 2 毫米，骨骼通常为二氧化硅 | `text/ch08_7_the_radiolarian_s_tale.txt:443` 附近 | 提示（背景）：`一句话主旨` 只提“硅质骨架”，未交代单细胞/尺寸；不影响“形态之争”的论证链 | 不修 |
| L2 | 伪足细长，每根由一根硅质刺撑住 | 同文件 `:938` 附近 | 提示（取舍）：属基本生物学，未入块 | 不修 |
| L3 | 蜂巢与某些胡蜂巢室的六边形、胡蜂用嚼碎植物纤维造纸 | 同文件 `wasp`/`honeycomb` 段 | 提示（取舍）：`论证结构` 表已概括“蜂巢与胡蜂巢室”，未展开造纸细节 | 不修 |
| L4 | 海克尔自己承认“numerous transitional forms”的物种变异性 | 同文件 `transitional` 段 | 提示（取舍）：与“种是否可靠”直接相关，但块 8 已用“一天十二种”承担同一疑点 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。2 mm、120°、Carbon60、Aulonia hexagona、Callimitra agnesae、1860 年 Anna Sethe 信、3,508/4,318、`Game and set` 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “三个等大的泡两两成 120°”与原文 `set at an angle of 120° to each other` 一致。
  - “足球表皮与 Carbon60 都掺五边形”与原文一致；`Aulonia hexagona` 的骨架例子也在。
  - 块 4 引语保留原文拼写 `sufaces`（原文如此），分析写“四个面”不构成改字。

## 四、跨章/跨块核对

- 章号：书内 Chapter 7 ↔ md `ch08`，H1 `# 07. The Radiolarian’s Tale`，偏移 +0。
- 前后指认：`already mentioned` 回指前文功能主义/结构主义之争（ch05–ch06），未标错章号；章末“转入下一则 Tale”与 ch09 硅藻相接。
- 数字：2 mm、120°、3,508、4,318、1860、十二种均在本章原文，未跨章借用。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch08 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
