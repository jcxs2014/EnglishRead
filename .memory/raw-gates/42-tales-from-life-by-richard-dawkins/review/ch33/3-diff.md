# ch33 The Nudibranch’s Tale · R3 漏/编/错对账

- 语料：`text/ch33_32_the_nudibranch_s_tale.txt`（7,226 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：8 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 其他“借力”例：海绵化学防御、蟹背海葵、鱼在海葵触手间免疫；Haeckelia 独立发现 | `text/ch33_32_the_nudibranch_s_tale.txt` 借力段 | 提示（取舍）：`论证结构` 表已概括，正文块 3 只取刺丝囊转移 | 不修 |
| L2 | 细胞 1/29 控制单侧鳃、3/33 扭身；脊椎动物控制对侧、Tritonia 同侧 | 同文件电极实验段 | 提示（取舍）：`论证结构` 表已列，正文块 7 只取提线木偶原则 | 不修 |
| L3 | 蟋蟀若虫能产生成虫歌声节奏 | 同文件 `:6830` 附近 | 提示（取舍）：`论证结构` 表已列，块 8 只取离体脑 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。nematocysts、Tritonia、cell 15/24、约 50 个大细胞、30 秒、Willows、Dorsett、Bentley/Hoy 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “不消化刺丝囊、转移到皮肤与背部触手”与 `instead of digesting... transfer them` 一致。
  - “一个细胞一种行为”与电极实验结果一致，未夸成“所有行为都由单细胞控制”（块 8/9 已修正）。
  - “细胞编号任意、作者说可叫 A/B”与原文一致，未把编号当功能排序。

## 四、跨章/跨块核对

- 章号：书内 Chapter 32 ↔ md `ch33`，H1 `# 32. The Nudibranch’s Tale`，偏移 +0。
- 跨章引用：块 2 `The Hummingbird’s Tale` → ch03，篇名正确；`The Sea Squirt’s Tale` 在章节定位中仅为顺序参照，未错标。
- 数字：约 50、15/24、30 秒均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch33 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
