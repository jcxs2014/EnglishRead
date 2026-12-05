# ch14 The Sand Dollar’s Tale · R3 漏/编/错对账

- 语料：`text/ch14_13_the_sand_dollar_s_tale.txt`（13,421 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：8 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 招潮蟹大螯可用来“掰手腕”式打斗，对繁殖成功有作用 | `text/ch14_13_the_sand_dollar_s_tale.txt` `arm-wrestling` 段 | 提示（取舍）：`可质疑处 3` 已用它校正“大螯实用价值为负”的修辞，正文未展开 | 不修 |
| L2 | 海胆五条管足“大道”、五向对称的 72° 不变性 | 同文件 `invariant on 72` 段 | 提示（取舍）：`论证结构` 表已概括，块 2 只取 72°/120° 对照 | 不修 |
| L3 | 水母随波漂流、海葵固着岩石，两者都面对各方向等概率的世界 | 同文件 `They sit firmly on a rock` 段 | 提示（取舍）：`论证脉络` 已概括，未单独设块 | 不修 |
| L4 | 图 (c) 的“双向对称”图与内部器官不对称的补充 | 同文件 `biradially`/`locomotion` 段 | 提示（取舍）：概念图与例外说明，未入块 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。72°/120°/360°、Tribrachidium、五亿年寒武纪、五条沟、肛门偏向后端、literally negative 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “大螯够不到嘴、小螯负责进食”与原文一致。
  - “沙钱五条沟中一条没有镜像伙伴”与 `one odd one out, with no mirrored partner` 一致。
  - “双重折返（double doubling back）”的方向：先回辐射、再回两侧，未倒置。

## 四、跨章/跨块核对

- 章号：书内 Chapter 13 ↔ md `ch14`，H1 `# 13. The Sand Dollar’s Tale`，偏移 +0。
- 前后指认：章末“又一个双重折返”与龟类（后续 Tale）呼应，md 未错标章号；`Haeckel’s above illustration` 指本章图版，非跨章。
- 数字：72°、120°、360°、五亿年均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch14 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
