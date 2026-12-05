# ch24 The Slime Mould’s Tale · R3 漏/编/错对账

- 语料：`text/ch24_23_the_slime_mould_s_tale.txt`（12,999 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：10 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 无细胞黏菌完整生活史：孢子→配子→合子→原质团→孢子囊（减数分裂） | `text/ch24_23_the_slime_mould_s_tale.txt` 生活史段 | 提示（取舍）：`论证结构` 表已列，正文块 3–5 只取形态与运动 | 不修 |
| L2 | 原质团有数百万二倍体核；可与相容原质团融合成嵌合体 | 同文件 `:5304` 附近 | 提示（取舍）：`论证结构` 表已列，块未展开遗传细节 | 不修 |
| L3 | 迷宫/燕麦实验：食物点、死胡同、原质团找到两处食物 | 同文件 `:7923` 附近 | 提示（取舍）：`论证脉络` 已概括，块 6–7 只取规则与 U 形陷阱 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。cAMP、100,000、1–5 cm/h、chimera、thirty-six towns、12 城/2000 万、`hardly qualifies as intelligence` 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “细胞黏菌 cAMP 聚成蛞蝓体”与 `secretes... cAMP` / `stream together to form a slug` 一致。
  - “原质团靠两条规则：向食物流动、避开自己的黏液”与块 6 引语一致。
  - “36 个城镇”为原文 `thirty-six towns` 的正确中文写法，非另造数字。

## 四、跨章/跨块核对

- 章号：书内 Chapter 23 ↔ md `ch24`，H1 `# 23. The Slime Mould’s Tale`，偏移 +0。
- 前后指认：本章“外星”反问与全书主题呼应，未指具体章号；章末未把下一章内容写进本章。
- 数字：100,000、1–5 cm/h、36、12、20 million 均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch24 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
