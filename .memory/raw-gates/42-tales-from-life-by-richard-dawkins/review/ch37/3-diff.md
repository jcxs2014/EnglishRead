# ch37 The Ammonite’s Tale · R3 漏/编/错对账

- 语料：`text/ch37_36_the_ammonite_s_tale.txt`（11,409 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：10 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 最大菊石 1.8 米、最小 1 厘米 | `text/ch37_36_the_ammonite_s_tale.txt:694` 附近 | 提示（取舍）：`论证结构` 未列尺寸；属引入的尺度细节 | 不修 |
| L2 | Raup（1933–2015）1960 年代提出三参数、1966 年发表著名论文 | 同文件 `:3194`/`:8524` | 提示（取舍）：`论证结构` 已列 Raup 三参数，年份未入块 | 不修 |
| L3 | 拖鞋帽贝“长阴茎可达下层雌性”作者明说 unable to verify | 同文件 `:6899` 段 | 提示：`可质疑处 2` 已标明未证实 | 不修 |
| L4 | 异形菊石 Turrilitidae、gappy shells、Grulke 的“墓地” | 同文件块 10 前 | 提示（取舍）：块 10 只取“叛逆/at a loss”，具体类群未列 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。10,000–100,000 kph、billion Hiroshimas、对数螺旋、flare/verm/spire、Turritella、2/3 斜率、Grulke 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “壳在边缘生长、中心是婴儿壳”与 `grows at the margin` / `baby shell` 一致。
  - “每个新直径=前一个×常数”与 `multiplied by a constant` 一致。
  - “菊石 spire=0、Turritella 高 spire”与原文一致，未把两者参数对调。
  - “异形菊石先正统后叛逆”与 `began life as... then... rebelled` 一致，且 `可质疑处 4` 标明是拟人比喻。

## 四、跨章/跨块核对

- 章号：书内 Chapter 36 ↔ md `ch37`，H1 `# 36. The Ammonite’s Tale`，偏移 +0。
- 前后指认：本章承接 ch36 的“龟/兔”专精主题不直接相关；章末未预告下一章，无跨章章号误标。
- 数字：10,000–100,000、1.8 m/1 cm、2/3、1966 均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch37 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
