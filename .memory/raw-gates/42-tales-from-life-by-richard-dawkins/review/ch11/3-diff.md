# ch11 The Trilobite’s Tale · R3 漏/编/错对账

- 语料：`text/ch11_10_the_trilobite_s_tale.txt`（2,339 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：4 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | Aspidonia 是海克尔自造的词，今已不用，也不再是独立的动物学类群 | `text/ch11_10_the_trilobite_s_tale.txt:61` 起 | 提示（背景）：`概览` 只称“海克尔的 Aspidonia 图版”，未交代词源与废弃状态 | 不修 |
| L2 | 三叶虫“曾在海中数量极多” | 同文件 `:218` 附近 | 已入块 1（`once hugely numerous`） | — |
| L3 | 板足鲎与蝎子只是远缘，不是真蝎 | 同文件块 2 | 已入块（`They weren’t, although distantly related`） | — |

## 二、编（原文没有、精读加了）

- 未发现。2.5 米、二叠纪末、2 亿年后小行星、体节梯度、`single extra line of code`、`simple chemical gradient` 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - Limulus“不是蟹、与蜘蛛远缘”与原文 `it’s not a crab` / `distantly related to spiders` 一致。
  - 二叠纪末“大死亡”与恐龙末期陨石撞击的先后（2 亿年后）未倒置。
  - 环节动物体节“通常大小相同”与三叶虫“头后体节向后渐小”的对照准确。

## 四、跨章/跨块核对

- 章号：书内 Chapter 10 ↔ md `ch11`，H1 `# 10. The Trilobite’s Tale`，偏移 +0。
- 跨章引用：块 4 `The Worm’s Tale` → ch10，篇名正确；本章位于 ch10 之后、ch12 之前，顺序一致。
- 数字：2.5 米、2 亿年、二叠纪均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch11 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
