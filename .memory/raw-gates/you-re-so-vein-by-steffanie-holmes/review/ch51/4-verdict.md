# 4-verdict.md · ch51《the rescue on the roof》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch51_chapter_51_komal.txt`｜受审：`ch51 the rescue on the roof.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 8/8（段 8，查无 0） |
| 对应 | 8/8 |
| 形态 | 8 块（本章 3,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 7 条：相符 7 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 三条件：改法、Hannah 安全、husker 落网前不能在一起 | `text/ch51` 开头；md 概括 | 三项条件正确 | 相符 |
| V2 | 排水系统垮塌、Argleton 中心被淹、居民撤往 Black Crag | `text/ch51` 中段；md 概括 | 地点与事件正确 | 相符 |
| V3 | 父母被困屋顶，彩灯拼 HELP | `text/ch51` 中段；md 概括 | 相符 | 相符 |
| V4 | 她让 Augustin 咬她以强化藤蔓 | `text/ch51` 原句 5；md 原句 5 | 施事为她主动要求 | 相符 |
| V5 | 藤蔓被风削断，Augustin 坠水 | `text/ch51` 原句 8；md 原句 8 | 相符 | 相符 |

## 三、R4 逐块对应（8/8）

逐块核：原句 1 的「想明白三条件」、原句 2 的「石阵很美」、原句 3 的雨中之吻、原句 4 的「没有吊索」、原句 5 的「咬我」、原句 6 的「想当妈」玩笑、原句 7 的藤蔓灼热、原句 8 的坠水，全部与中文理解/关键词/为什么对应。施事：Komal 驾驶/放血，Augustin 做吊索/爬升，父母互相让先，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “Bite me, vampire” 是 Komal 对 Augustin 说的，中文保留「咬我，吸血鬼」，施事方向正确。
- “Aishwarya isn’t an S&R helicopter with a sling” 译「Aishwarya 不是带吊索的搜救直升机」，否定与机型正确。
- “saved your grandparents from the roof of your house” 是 Augustin 对孩子说，受益者是外公外婆。
- “Augustin drops into the churning waters below” 译「Augustin 掉进下方翻涌的水里」，七词与施事正确。
