# ch34 The Pitcher Plant’s Tale · R3 漏/编/错对账

- 语料：`text/ch34_33_the_pitcher_plant_s_tale.txt`（8,225 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：10 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 茅膏菜/捕虫堇的胶陷阱、捕蝇草半秒闭合、两根毛触发等前置例子 | `text/ch34_33_the_pitcher_plant_s_tale.txt:1417` 附近 | 提示（取舍）：`论证结构` 表已概括，正文块 1–2 只取 10% 规则与“翻盘” | 不修 |
| L2 | 瓶盖作用未完全明了；颜色诱引、湿度调节均为推测 | 同文件瓶盖段 | 提示：`可质疑处 2` 已标明 | 不修 |
| L3 | 瓶内壁叶绿素多于外壁、瓶水富氧，作者推测植物向瓶液泵氧 | 同文件 `:5447` 附近 | 已入 `论证结构` 表与块 7 | — |

## 二、编（原文没有、精读加了）

- 未发现。10% rule、peristome、nepenthephiles、infauna、Bauer/N. rafflesiana、Machiavellian 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “瓶状叶、花蜜在 peristome、滑唇→落水→酶消化”与原文顺序一致。
  - “至少三个植物科独立演化”与 `at least three separate plant families` 一致，未写成“三个科”。
  - “时干时湿比持续湿滑抓到更多蚂蚁”与 Bauer 实验结果一致，未把“一直干”算进比较组。

## 四、跨章/跨块核对

- 章号：书内 Chapter 33 ↔ md `ch34`，H1 `# 33. The Pitcher Plant’s Tale`，偏移 +0。
- 跨章引用：块 10 “下一则 Tale”指 ch35 兰花，顺序正确；`The Nudibranch’s Tale` 在章节定位中仅为顺序参照，未错标。
- 数字：10%、半秒、三个科均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch34 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
