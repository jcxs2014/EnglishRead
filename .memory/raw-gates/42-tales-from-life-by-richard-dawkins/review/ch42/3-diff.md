# ch42 The Bat’s Tale · R3 漏/编/错对账

- 语料：`text/ch42_41_the_bat_s_tale.txt`（23,935 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 7 条事实，7/7 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：15 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 鼓甲四只复眼看水面上下；用表面波导航 | `text/ch42_41_the_bat_s_tale.txt` 鼓甲段 | 提示（取舍）：块 5 只取表面波，未提四眼 | 不修 |
| L2 | Doppler 效应测猎物相对速度；FM 提高采样效率；机枪式脉冲 | 同文件 Doppler/FM 段 | 提示（取舍）：`论证结构` 表已列，正文块 12 只取 Tadarida 开关 | 不修 |
| L3 | Cherry/Broadbent/Treisman 的鸡尾酒会/双耳研究细节 | 同文件人类实验段 | 提示（取舍）：`论证结构` 表已列，块 15 只取鸡尾酒会现象 | 不修 |
| L4 | Gray-Wedderburn 双耳实验：左耳三词、右耳另一序列，按意义切换 | 同文件 `:14254` 附近 | 提示（取舍）：`论证结构` 表已列，正文未设块 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。1940 Griffin/Galambos、0.12/0.07 mm、140/230 dB、50 次/秒、Roeder noctuid、Nagel 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “波长越短分辨率越高、振幅越大射程越远”与块 4 一致。
  - “回声强度按距离四次方衰减”与 `inverse fourth power of distance` 一致，未写成平方。
  - “Tadarida 每秒 50 次自聋—复聪”与 `up to fifty times per second according to one report` 一致，且 `可质疑处 3` 标明来源单一。
  - “夜蛾一听到任何声音就假定是蝙蝠”与 `assumed to be a bat` 一致。

## 四、跨章/跨块核对

- 章号：书内 Chapter 41 ↔ md `ch42`，H1 `# 41. The Bat’s Tale`，偏移 +0。
- 跨章引用：本章未点具体 Tale 名；`Megachiroptera`/`Microchiroptera` 为分类名，未误当章节。
- 数字：23,935、0.12/0.07、140/230、50 均与原文/`wc -m` 一致。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch42 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
