# ch27 The Old Oak Tree’s Tale · R3 漏/编/错对账

- 语料：`text/ch27_26_the_old_oak_tree_s_tale.txt`（14,115 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：10 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 若燕子/猎豹/大象来排标准，会与人类不同；海绵在修复与长寿上可称 pinnacle | `text/ch27_26_the_old_oak_tree_s_tale.txt` 第四标准段 | 提示（取舍）：`论证结构` 表已概括“标准相对性；海绵可称 pinnacle”，正文未展开反讽细节 | 不修 |
| L2 | 海绵 1 mm/5 年→5,000 年的外推，作者自己提醒速率未必恒定 | 同文件 `:10553` 附近 | 提示：`可质疑处 3` 已标明不应引用 5,000 年这个数字 | 不修 |
| L3 | 祖先-后代进步与红皇后：装备效率不变，只是相对位置不变 | 同文件 `Red Queen` 段 | 已入 `论证结构` 表与 `可质疑处 4` | — |

## 二、编（原文没有、精读加了）

- 未发现。gnarled oak、sub-primate、Tiktaalik、bongololo、twenty-one segments、Wilson 1907、Red Queen 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “马脚更简单、人脚更原始”与 `A horse’s foot is simpler than a human foot, but the human foot is more primitive` 一致。
  - “海绵/龙虾共同祖先更像海绵”与 `it’s a reasonable guess that it was more like a sponge` 一致，未写成定论。
  - “一个动物可能后半身更原始、另一个前半身更原始”与原文 `One might be more primitive in its rear half, the other more primitive at the front` 同义，方向未反。

## 四、跨章/跨块核对

- 章号：书内 Chapter 26 ↔ md `ch27`，H1 `# 26. The Old Oak Tree’s Tale`，偏移 +0。
- 跨章引用：本章承接 ch26 的 primitive 问题、并预告 ch28 栉水母；篇名/顺序正确。
- 数字：1907、5,000 年、21 节、1 mm/5 年均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch27 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
