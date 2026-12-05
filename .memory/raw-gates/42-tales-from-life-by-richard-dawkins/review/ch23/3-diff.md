# ch23 The Lichen’s Tale · R3 漏/编/错对账

- 语料：`text/ch23_22_the_lichen_s_tale.txt`（7,680 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：6 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 地衣是北极驯鹿（美洲 caribou）饮食的重要部分 | `text/ch23_22_the_lichen_s_tale.txt:3545` 附近 | 提示（取舍）：`词汇分级` 收 reindeer 例句，正文未展开 | 不修 |
| L2 | 若火星地球化改造成真，地衣有望当先锋 | 同文件 `terraform` 段 | 提示（取舍）：未来设想，未承载“繁殖单元”主论点 | 不修 |
| L3 | 地衣内部还有别的真菌、细菌、线虫、缓步动物 | 同文件块 3 | 已入块（community/ecosystem/home to） | — |

## 二、编（原文没有、精读加了）

- 未发现。transfigured、isidia/soredia、mycobiont/photobiont、-196°C、12,000 倍、8,000 年、tardigrades 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “缓步动物太空十天”与 `taken into space for ten days` 一致。
  - “Parmelina 液氮一周复活”与 `plunged for a week in liquid nitrogen at minus 196°C` 一致。
  - “基因组分开、表型共同”与 `genomes remain separate` / `shared phenotype` 一致，未把地衣写成“单一基因组”。

## 四、跨章/跨块核对

- 章号：书内 Chapter 22 ↔ md `ch23`，H1 `# 22. The Lichen’s Tale`，偏移 +0。
- 跨章引用：块 2 以珊瑚（ch21）作对照，篇名/对象正确；章末未把下一章内容写进本章。
- 数字：10 天、-196°C、12,000 倍、8,000 年、7,680 字符均与原文/`wc -m` 一致。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch23 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
