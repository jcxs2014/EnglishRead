# ch04 The Tale of Darwin’s Pigeons · R3 漏/编/错对账

- 语料：`text/ch04_3_the_tale_of_darwin_s_pigeons.txt`（5,976 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：5 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 达尔文书中那只“所有人工选择产物祖先”的野岩鸽插图，是用钉子倒挂着展示的 | `text/ch04_3_the_tale_of_darwin_s_pigeons.txt` R1 锚点 2628 附近 | 提示（取舍）：`论证脉络` 已交代“本章破例改用 Darwin 著作的插图”，倒挂细节属图像说明，未入块 | 不修 |
| L2 | 玉米实验每一代测籽粒蛋白质含量，稍后也测油含量，分高油/低油/高蛋白/低蛋白四个品系 | 同文件 R1 锚点 4398 附近 | 提示（取舍）：`论证结构` 表已概括“分高油、低油、高蛋白、低蛋白品系”，块 4 只取“启动年份/机构/物种” | 不修 |
| L3 | 达尔文指出扇尾鸽的扇形部分确由尾羽构成，孔雀的“尾”其实是背部增大的羽毛，应称 train | 同文件 R1 锚点 3166 附近 | 提示（取舍）：属达尔文自然史细察的旁例，不承载“人工选择之力”的主论点 | 不修 |
| L4 | Virchow 虽不信教，却认为达尔文进化论未获证明 | 同文件 R1 锚点 713 附近 | 提示（取舍）：`可质疑处 3` 已讨论其动机归因；“not religious”是背景细节 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。1879（Haeckel 引文年份）、130 years、1896、CG Hopkins、Illinois Agricultural Center、Zea mays（white burr）、seventy-five generations、Columba livia 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - Haeckel 引文（1879）确以 `as Darwin has convincingly proved` 把论证归给达尔文，md 未误挂成 Dawkins 自己的话。
  - `played right into Haeckel’s hands` 的施受方向正确：Virchow 抬高实验 → 反而给了 Haeckel 论据。
  - 玉米实验“前 75 代油含量双向选择”与 `seventy-five generations of selection for and against oil` 一致。

## 四、跨章/跨块核对

- 章号：书内 Chapter 3 ↔ md `ch04`，H1 `# 03. The Tale of Darwin’s Pigeons`，偏移 +0。
- 前后指认：本章开头承接 ch03 末尾的岩鸽 `Columba livia`，md 未把 ch03 内容写进本章；章末“性选择分两类、后者引向 Antelope 的 Tale”是转场，与 ch05 主题相符。
- 数字：130 年、1896、75 代、1879 均在本章原文，未跨章借用。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch04 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
