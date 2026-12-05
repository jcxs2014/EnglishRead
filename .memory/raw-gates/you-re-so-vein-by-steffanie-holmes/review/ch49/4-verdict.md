# 4-verdict.md · ch49《into the dark》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch49_chapter_49_komal.txt`｜受审：`ch49 into the dark.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 8/8（段 8，查无 0） |
| 对应 | 8/8 |
| 形态 | 8 块（本章 3,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 6 条：相符 5 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Augustin 双肩各中一剑、银镶边令伤口不愈 | `text/ch49` 原句 1；md 原句 1 | 伤情与原因正确 | 相符 |
| V2 | Irene 破例不杀 Hannah，但要研究她 | `text/ch49` 原句 5；md 原句 5 | 破例与条件并存 | 相符 |
| V3 | Augustin 留下把尸体当堆肥 | `text/ch49` 后段；md 概括 | 相符 | 相符 |
| V4 | Komal 折返接他，两人被困关灯 | `text/ch49` 原句 8；md 原句 8 | 相符 | 相符 |
| V5 | Reginald 死而复生未进 md | `text/ch49` 中段 | 配角细节 | 提示（不修） |

## 三、R4 逐块对应（8/8）

逐块核：原句 1 的双剑钉肩、原句 2 的军人式玩笑、原句 3 的「浪费了恨你的时间」、原句 4 的「爱吸血鬼有什么用」、原句 5 的 Irene 条件、原句 6 的 Beth 点破、原句 7 的「你真是不可理喻」、原句 8 的关灯，全部与中文理解/关键词/为什么对应。施事：Komal 救援/折返/关灯，Augustin 被钉/拔剑/抱她，Irene 判决，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “a sword through each shoulder” 译「一边肩膀一把」，双肩均中剑，未写成单肩。
- “I will have to make a study of her” 译「我必须对她做一番研究」，研究对象的「她」是 Hannah。
- “What good is loving a vampire if they can’t come back from the abyss?” 译「爱一个吸血鬼，如果他回不来，那又有什么用？」反问的挽留意味保留。
- “turn off the ignition … total darkness” 译「关掉点火开关……彻底的黑暗」，动作与结果均正确。
