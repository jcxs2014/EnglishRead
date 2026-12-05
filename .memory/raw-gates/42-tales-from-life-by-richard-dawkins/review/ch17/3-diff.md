# ch17 The Hydroid’s Tale · R3 漏/编/错对账

- 语料：`text/ch17_16_the_hydroid_s_tale.txt`（4,225 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：6 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | Hydra 能用“可爱的小翻筋斗”移动 | `text/ch17_16_the_hydroid_s_tale.txt` `somersaults` 段 | 提示（取舍）：与“个体/群体”主线无关的趣味细节 | 不修 |
| L2 | 水母类的水螅型小而微不足道 | 同文件 `insignificant` 段 | 提示（取舍）：`论证结构` 未列，块 2 已用世代交替承担对照 | 不修 |
| L3 | Ophiodes 有三条分枝看起来像 Hydra | 同文件 `Ophiodes` 段 | 已入 `论证结构` 表（群体案例），块 5 只取 Hydra 芽体 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。Obelia、alternation of generations、strobilation、cricket umpire/bowlers’ hats、Ophiodes、`Words are our servants, not our masters` 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “水螅体与水母体是亲子般独立个体”与 `as separate as any animal is from its parents and from its children` 一致。
  - “横裂生殖一叠小水母依次脱落”与 `budded off in succession – a process called strobilation` 一致。
  - 章末把问题交给 `The Siphonophore’s Tale` → ch18，篇名正确。

## 四、跨章/跨块核对

- 章号：书内 Chapter 16 ↔ md `ch17`，H1 `# 16. The Hydroid’s Tale`，偏移 +0。
- 跨章引用：块 6 `The Siphonophore’s Tale` → ch18，篇名正确；`The Frog’s Tale` 在词汇例句中指向 ch43，篇名正确。
- 数字：无年份/数量级断言；`strobilation` 过程描述与原文一致。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch17 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
