# ch20 The Dinoflagellate’s Tale · R3 漏/编/错对账

- 语料：`text/ch20_19_the_dinoflagellate_s_tale.txt`（2,613 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：4 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | peridinin 等红色色素、红潮由红色甲藻大量聚集 | `text/ch20_19_the_dinoflagellate_s_tale.txt` `:1982` 后 | 提示（取舍）：`论证结构` 表已列“peridinin 是红的/红潮”，块 4 的 `…` 跳过该段，主线保留 | 不修 |
| L2 | 发光不依赖共生细菌，区别于深海鱼/鱿鱼 | 同文件 `:1700` 段 | 已入 `论证结构` 表，块 3 引语未含此对比 | 不修 |
| L3 | 甲藻“像荷马英雄冠饰”的审美类比 | 同文件块 1 | 已入块，`可质疑处 2` 已标明非形态学论证 | — |

## 二、编（原文没有、精读加了）

- 未发现。regular asymmetry、9+2、perpendicular、corkscrews、half photosynthesizers、zooxanthellae 与共生伙伴名单均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “两根鞭毛互相垂直、像直升机双旋翼”与原文一致。
  - “约一半种类光合”与 `About half` 一致，未写成“多数”。
  - “虫黄藻与珊瑚等共生”与 `most famously, corals` 一致。

## 四、跨章/跨块核对

- 章号：书内 Chapter 19 ↔ md `ch20`，H1 `# 19. The Dinoflagellate’s Tale`，偏移 +0。
- 跨章引用：块 2 `The Choanoflagellate’s Tale` → ch19，篇名正确；章末 `most famously, corals` 指向 ch21，未错标章号。
- 数字：约一半、两根鞭毛、9+2 均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch20 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
