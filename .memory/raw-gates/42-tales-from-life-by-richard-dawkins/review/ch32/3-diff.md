# ch32 The Sea Squirt’s Tale · R3 漏/编/错对账

- 语料：`text/ch32_31_the_sea_squirt_s_tale.txt`（3,318 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：6 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | Larvaceae 只有蝌蚪阶段；加斯唐视为“脊椎动物起源过程的重演”，海克尔视为原始成体 | `text/ch32_31_the_sea_squirt_s_tale.txt:29` | 提示（取舍）：`论证结构` 表已列，块 5 只取 axolotl 例 | 不修 |
| L2 | 脊索为脊索动物门命名（footnote 12） | 同文件 `:26` | 提示（取舍）：块 1 已用 notochord 定义，未引脚注 | 不修 |
| L3 | 分子研究未明确站队（Haeckel vs Garstang） | 同文件 `:29` | 已入 `可质疑处 2` 与块 5 分析 | — |

## 二、编（原文没有、精读加了）

- 未发现。phylum/sub-phylum、notochord、oral/atrial siphon、branchial basket、Ambystoma/axolotl、Larvaceae、Branchiostoma 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “成体不像脊椎动物、幼虫像蝌蚪有脊索”与原文一致。
  - “以头固着时失去脑”与 `fastened by its head to a rock` / `loses` 一致，未写成“吃掉脑”。
  - “海鞘姐妹群、文昌鱼外群”与 `the lancelet is the outgroup and sea squirts are the sister group` 一致，方向未倒。
  - 可质疑处 3 的“分子不会撒谎”对应原文 `Mol­ecules don’t lie`（`Molecules` 内含软连字符），语义准确。

## 四、跨章/跨块核对

- 章号：书内 Chapter 31 ↔ md `ch32`，H1 `# 31. The Sea Squirt’s Tale`，偏移 +0。
- 跨章引用：块 6 `The Ctenophore’s Tale` → ch28、`The Embryo’s Tale` → ch31，篇名/顺序正确；`The Ctenophore’s Tale` 中已定义 outgroup/sister group，未重复错标。
- 数字：3,318 字符、无年份/数量级新断言。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch32 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
