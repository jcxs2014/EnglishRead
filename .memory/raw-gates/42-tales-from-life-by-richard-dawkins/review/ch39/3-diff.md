# ch39 The Copepod’s Tale · R3 漏/编/错对账

- 语料：`text/ch39_38_the_copepod_s_tale.txt`（2,289 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 7 条事实，7/7 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：4 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | plankton 源自希腊语“漫游”；桡足类不全是浮游，淡水海水都有 | `text/ch39_38_the_copepod_s_tale.txt` `:93` 后 | 提示（取舍）：`论证结构` 表已列词源/分布，正文块 1–2 未展开 | 不修 |
| L2 | 陆地绿叶总面积数亿平方公里；海洋浮游植物承担另一半光合作用 | 同文件 `:1270`/`:1466` | 提示（取舍）：`论证脉络` 已概括，块 3 只取光子/光合作用 | 不修 |
| L3 | 食物链终到大型鱼类与鲸 | 同文件 `:1734` 附近 | 提示（取舍）：`论证结构` 表已列，块 3–4 未展开 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。10^21、thousand billion billion、Robert May、Art Forms in Nature、Pop ecologists 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “约一半桡足类寄生”与 `About half of all copepods are parasites` 一致，未写成“多数”。
  - “桡足类不是昆虫、是甲壳动物”与 `Copepods are crustaceans, not insects` 一致。
  - “自然选择偏爱不被吃掉的个体”与 `favours those copepods who don’t get eaten` 一致，未倒成“偏爱被吃掉的”。

## 四、跨章/跨块核对

- 章号：书内 Chapter 38 ↔ md `ch39`，H1 `# 38. The Copepod’s Tale`，偏移 +0。
- 前后指认：本章接近全书末尾，未预告具体下一章；`Art Forms in Nature` 为图集名，未误当本书章节。
- 数字：10^21、约一半、2,289 字符均与原文/`wc -m` 一致。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch39 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
