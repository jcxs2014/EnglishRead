# ch22 The Mushroom’s Tale · R3 漏/编/错对账

- 语料：`text/ch22_21_the_mushroom_s_tale.txt`（10,315 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：7 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 蘑菇一夜冒出，生长压力可顶起沉重铺路石板 | `text/ch22_21_the_mushroom_s_tale.txt:2477` 附近 | 提示（取舍）：夸张的生长力例证，未入块；`论证脉络` 已以“吸水顶起铺路石”概括 | 不修 |
| L2 | 若干白蚁属在巢内种“菌圃”，把嚼碎木头喂真菌 | 同文件 `:4983` 附近 | 提示（取舍）：`论证结构` 表已列“白蚁与切叶蚁种菌”，块 4 只取切叶蚁 | 不修 |
| L3 | 真菌也寄生、致病、发酵（面包霉 Penicillium 等） | 同文件 `incalculable` 段 | 提示（取舍）：`词汇分级` 收例句，正文未展开 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。真菌自成一界、蜜环菌 >1 km、inverse intestine、切叶蚁数百万/伦敦、兰花无根毛、Sheldrake、taxing rich trees 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “真菌与动物亲缘更近，但与两边都不算近”与 `more closely related to animals, though not very close to either` 一致，未夸成“动物近亲”。
  - “切叶蚁只吃这一种菌”与 `these ants eat nothing else` 一致。
  - “向富树征税养穷树”与 `taxing rich trees to support poor trees` 一致，且 `可质疑处 2` 已标明是经济学隐喻。

## 四、跨章/跨块核对

- 章号：书内 Chapter 21 ↔ md `ch22`，H1 `# 21. The Mushroom’s Tale`，偏移 +0。
- 前后指认：章末把共生推到地衣（ch23），md 未把 ch23 内容写成本章结论；`The Selfish Gene` 为作者前作书名，未误当本书章节。
- 数字：>1 km、10 million years、several million 均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch22 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
