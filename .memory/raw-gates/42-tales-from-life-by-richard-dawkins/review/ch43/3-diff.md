# ch43 The Frog’s Tale · R3 漏/编/错对账

- 语料：`text/ch43_42_the_frog_s_tale.txt`（28,089 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：16 块（原句 0 + 1–15）逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 石炭纪/二叠纪巨型蝾螈、现代大鲵 1.5 米 | `text/ch43_42_the_frog_s_tale.txt` 块 0 | 已入块 0 | — |
| L2 | 飞蛙与蝙蝠翼面积比“9 倍”、单位 bod | 同文件飞蛙段 | 提示：`可质疑处 2` 已标明作者自测、单位任意、无科学意义 | 不修 |
| L3 | 蹼的发育：鸭/水獭保留、Pipidae 全水生 | 同文件蹼段 | 提示（取舍）：`论证结构` 表已列，块 9 只取凋亡/鸭/水獭 | 不修 |
| L4 | 蝶类 pupation、holometabolous vs hemimetabolous | 同文件变态段 | 提示（取舍）：`论证结构` 表已列，块 15 只取 Dagen H | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。3 米/10 倍、50 倍、15 米、26 节、7–8 倍、Dagen H、Sperry 移植、bug detectors 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “青蛙=改装蝾螈”与 `take a crawling salamander and rejig it for jumping` 一致。
  - “蝌蚪淡水、从不下海”与 `fresh water, never the sea` 一致。
  - “跳跃功率 7–8 倍”与原文 `seven or eight times`（拼写而非数字）一致，`可质疑处 3` 标明是计算值。
  - “Dagen H 4:30–5:00 禁行、左行改右行”与原文一致，未倒置。

## 四、跨章/跨块核对

- 章号：书内 Chapter 42 ↔ md `ch43`，H1 `# 42. The Frog’s Tale`，偏移 +0。
- 前后指认：本章为最后一则编号 Tale，Epilogue 之前；章末未越界写入 ch44。
- 数字：26、50、15、7–8、1967 均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch43 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
