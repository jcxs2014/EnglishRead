# ch21 The Coral’s Tale · R3 漏/编/错对账

- 语料：`text/ch21_20_the_coral_s_tale.txt`（8,027 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：9 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 沉降说的“海平面变化”版本同样成立 | `text/ch21_20_the_coral_s_tale.txt` `:1860` 后 | 提示（取舍）：`论证结构` 表已概括“海平面变化版本同样成立”，正文块 5 只取达尔文原版 | 不修 |
| L2 | 同一虫黄藻在其他宿主中能耐受升温，崩溃点是珊瑚—藻伙伴关系的属性 | 同文件 `not entirely amicable` 段 | 提示（取舍）：`可质疑处 3` 已引用，正文未展开研究细节 | 不修 |
| L3 | 珊瑚礁是生态系统，像森林；清洁工与客户有“守址性” | 同文件 `site-tenacity` 段 | 提示（取舍）：`词汇分级` 收了 site-tenacity 例句，正文未展开 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。quarter/tenth of 1 per cent、208 种鱼/51 种虾、1–2°C、50%/80%、`safe-conduct`、`subsidence` 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “仅有的两种重画地图的动物”与 `the only animals that have redrawn the map of the world` 一致。
  - 50% 为“消失”、80% 为“暴露于白化级压力”，两个口径在 `可质疑处 2` 与块 8 分析中均明确区分，未混同。
  - “1–2°C 升温→虫黄藻离开→白化→可能死亡”的因果链与原文一致。

## 四、跨章/跨块核对

- 章号：书内 Chapter 20 ↔ md `ch21`，H1 `# 20. The Coral’s Tale`，偏移 +0。
- 跨章引用：块 2 `The Siphonophore’s Tale` → ch18，篇名正确；本章与 ch20 的虫黄藻线索相接，未错标章号。
- 数字：8,027 字符、208、51、1–2°C、50%、80% 均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch21 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
