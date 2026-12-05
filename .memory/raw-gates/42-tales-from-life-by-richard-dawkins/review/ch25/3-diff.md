# ch25 The Brachiopod’s Tale · R3 漏/编/错对账

- 语料：`text/ch25_24_the_brachiopod_s_tale.txt`（27,477 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：15 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 38 个动物门、38 次“重大遗传事件”（Parker） | `text/ch25_24_the_brachiopod_s_tale.txt` `Thirty-eight` 段 | 提示（取舍）：`论证结构` 表与块 14 的 `monumental genetic events` 已覆盖论点，38 这个数字未入块 | 不修 |
| L2 | Leakey 的“leaps”说法 | 同文件 `Leakey` 段 | 提示（取舍）：`可质疑处 3` 已点名 Kauffman 与 Leakey，正文未展开 | 不修 |
| L3 | “草不会跑原则”（grass doesn't run）与生命晚餐原则的对照 | 同文件军备竞赛段 | 提示（取舍）：`论证结构` 表已列，正文块 8 只取猞猁/野兔 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。541 Mya、20 million years、Burgess Shale、Chengjiang、Thirty-eight、two squids→lobster、What indeed 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - 腕足动物两壳在背腹、软体动物两壳在左右，md 未写反。
  - “Lingula 真正像 Lingulella，曾被建议并入同属”与 `merging Lingulella in Lingula` 一致。
  - “寒武纪起点 5.41 亿年”与 `541 million years ago` 一致，未写成 5.4 亿或 5.5 亿。

## 四、跨章/跨块核对

- 章号：书内 Chapter 24 ↔ md `ch25`，H1 `# 24. The Brachiopod’s Tale`，偏移 +0。
- 跨章引用：块 15 的 Dennett 轶事与 `Wonderful Life` 为书名，未误当本书章节；`The Diatom’s Tale` 在词汇例句中指 ch09，篇名正确。
- 数字：541、20 million、38 均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch25 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
