# 4-verdict.md · ch19《drink》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch19_chapter_19_komal.txt`｜受审：`ch19 drink.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 8/8（段 8，查无 0） |
| 对应 | 8/8 |
| 形态 | 8 块（本书建议 7–12）；H1/导航/子项齐全 |
| 断言 | 共核 7 条：相符 5 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 朋友认定 Augustin 爱她，Komal 承认「一丁点火花」 | `text/ch19` 中段；md 概括 | 相符 | 相符 |
| V2 | Reginald 传话：代表醒了，去 Black Crag | `text/ch19` 中段；md 概括 | 相符 | 相符 |
| V3 | Dante：Conclave 裁决人兽婚姻，champion 完成挑战，第一项属 Dusk Court | `text/ch19` 原句 6 一带；md 概括 | 挑战归属正确；「三项」未写 | 提示（数目未进 md） |
| V4 | Augustin 反对「她是人类」，Irene 称无条款禁止人类当 champion | `text/ch19` 后段；md 人物弧线 | 相符 | 相符 |
| V5 | Komal 为 Winnie 接受挑战 | `text/ch19` 后段；md 人物弧线 | 相符 | 相符 |
| V6 | 章末 Dante 只说一个词：Drink | `text/ch19` 原句 8；md 原句 8 | 相符 | 相符 |

## 三、R4 逐块对应（8/8）

逐块核：原句 1 的「他从没要我修东西」、原句 2 的「永远不会有孩子」、原句 3 的「他说他爱我」、原句 4 的编号自辩与心跳拆台、原句 5 的 Dora 四条建议、原句 6 的「连点头都没有」、原句 7 的「连恨都不恨了」、原句 8 的「Drink」，全部与中文理解/关键词/为什么对应。施事：朋友们逼问、Reginald 传唤、Dante 选人、Augustin 反对、Komal 接受，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “I’ll never have kids, not ever” 译「我永远不会有孩子，永远不会有」，重复加重保留。
- “He said he was in love with me” 译「他说他爱我」，过去时与 that 从句均保留，未改成「他爱我」。
- “which I definitely don’t” 译「我绝对没有」，否定强度保留；插入句「那我的心为什么在耳朵里轰响」是原文叙述，不是分析添加。
- “There is nothing prohibiting humans from being selected as champions” 译「没有条款禁止人类当 champion」，双重否定方向正确。
