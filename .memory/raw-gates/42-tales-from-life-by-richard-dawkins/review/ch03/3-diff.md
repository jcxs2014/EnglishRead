# ch03 The Hummingbird’s Tale · R3 漏/编/错对账

- 语料：`text/ch03_2_the_hummingbird_s_tale.txt`（22,008 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：12 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 波音梦想客机可不加油从伦敦直飞珀斯，起飞载油约 90 吨，航程约为机身长度 25 万倍 | `text/ch03_2_the_hummingbird_s_tale.txt` 客机段（R1 锚点 1432 附近） | 提示（取舍）：块 3 已用“燃料占起飞重量三分之一/几乎耗尽”承担同一类比，具体机型数据未入块 | 不修 |
| L2 | Hamilton 的“glowing health”版本：艳色是健康的诚实信号，不健康雄鸟仍会尝试，构成待解的悖论 | 同文件 74 行 | 提示（取舍）：位于 Fisher 与 Zahavi 之间的一个理论变体；`可质疑处 3` 已引用其“不健康雄鸟仍尝试”，但原文未点名 Hamilton，读者可能不知出处 | 已补“（Hamilton 一节）”标明出处（见修复指令 ch03-2）；理论本身不另设块 |
| L3 | Fisher 引文：无反向选择时速度按已达成程度成正比、呈几何级数增长 | 同文件 68 行 | 提示（取舍）：块 9 已用“amplified”与“反选择止住”概括，数学细节非精读目标 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。500 英里、1,000 万倍体长、4g/6g、三分之一燃料、1930 年 Fisher、Zahavi/Grafen、Pekineses/dachshunds/St Bernards/Great Danes 均逐字可回原文。

## 三、错（原文有、精读说错）

| # | 精读原文 | 原文 | 判定 | 处置 |
|---|---|---|---|---|
| E1 | 块 9「为什么这样写」：“它和雄性的颜色基因在亲子之间交叉传递，因此两者可以**一起**被放大” | 引语只到 `it is later amplified`；“in lockstep with the evolution of male colour”在被 `…` 省去的句中 | **提示**：分析用了块外一句才有的“同步（lockstep）”含义 | 已改为“因此偏好可以在演化中被放大”（见修复指令 ch03-1），严格落在引语内 |

## 四、跨章/跨块核对

- 章号：书内 Chapter 2 ↔ md `ch03`，H1 `# 02. The Hummingbird’s Tale`，偏移 +0。
- 前后指认：块 2 括号 `at the beginning of this Tale` 指本章开头的海克尔图版，非跨章；章末提到岩鸽 `Columba livia` 是转场到下一则 Tale，md 未把它写成本章内容。
- 数字：500 英里、10 million、4g/6g、a third、1930 均在本章原文；`500` 与 `10 million` 在概览/论证结构/块 2 三处一致。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch03 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
