# ch07 The Foram’s Tale · R3 漏/编/错对账

- 语料：`text/ch07_6_the_foram_s_tale.txt`（7,417 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：6 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | Praeger《The Way that I Went》1937 年初版；Dog’s Bay 沙“几乎全由有孔虫壳构成”的完整引文 | `text/ch07_6_the_foram_s_tale.txt:580` 起 | 提示（取舍）：`论证结构` 与块 2 已用 1937/124 种概括，完整引文未全录 | 不修 |
| L2 | 2024 年 7 月采沙的天气“wild, windy Connemara day” | 同文件 `:1774` 附近 | 提示（取舍）：块 3 引语已含该短语，分析未逐词展开 | 不修 |
| L3 | 白垩纪十二个阶的完整名单（Berriasian…Maastrichtian） | 同文件 `:5050` 后 | 提示（取舍）：作者自己说“不必记”；`论证结构` 只保留“十二个阶”与 Maastrichtian 撞击 | 不修 |
| L4 | Globotruncana reicheli 标记“约三十万年短暂间断期” | 同文件 `brief interregnum` 段 | 提示（取舍）：分带细节，块 6 只取 Ticinella 两个种 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。6,000/40,000、1.45–0.66 亿年、111–106 Mya、100 Mya、93.9 Mya、十二阶、Carpenter 的 masonry 类比、`Indexing evolution` 独立行均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - `Rotalipora` 属在 Albian 后半接替 Ticinella，md 写“Rotalipora 属接替”，方向正确。
  - `Cenomanian, about 100 million years ago` 与 md 一致；Turonian `93.9 million` 一致。
  - `The Spider’s Tale` 是本书 ch30（书内 Chapter 29），md 只称篇名、未错标章号；属前向引用，已在 `4-verdict` 记明映射。

## 四、跨章/跨块核对

- 章号：书内 Chapter 6 ↔ md `ch07`，H1 `# 06. The Foram’s Tale`，偏移 +0。
- 跨章引用：`The Spider’s Tale` → ch30（书内 Chapter 29），篇名正确、无章号误标；本章引用它时 ch30 尚未读到，属作者的前向指涉，不是 md 的错挂。
- 数字：124、6,000、40,000、145–66 Mya、111–106 Mya、100 Mya、93.9 Mya 均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch07 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
