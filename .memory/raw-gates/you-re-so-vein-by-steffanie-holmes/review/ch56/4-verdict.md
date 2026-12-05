# 4-verdict.md · ch56《we will conquer every danger together》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch56_chapter_56_komal.txt`｜受审：`ch56 we will conquer every danger together.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 7/7（段 7，查无 0） |
| 对应 | 7/7 |
| 形态 | 8 块（本书建议 8–14）；H1/导航/子项齐全 |
| 断言 | 共核 7 条：相符 7 / 提示 1 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 她报名搜救训练，将减少在 Argleton 的时间 | `text/ch56` 原句 1；md 原句 1 | 相符 | 相符 |
| V2 | 他承认当众伤她是为了把她推离自己 | `text/ch56` 中段；md 概括 | 动机方向正确 | 相符 |
| V3 | 她说「你没毁掉我们，我没那么脆弱」 | `text/ch56` 原句 4；md 原句 4 | 否定方向正确 | 相符 |
| V4 | Irene 准许 Augustin 给她 Kiss | `text/ch56` 原句 5；md 概括 | 许可方与对象正确 | 相符 |
| V5 | 她说「我想成为吸血鬼」、说「我爱你」 | `text/ch56` 原句 6–7；md 原句 6–7 | 两个表态均正确 | 相符 |
| V6 | 章末咬颈换血、醒来成为他们中的一员 | `text/ch56` 原句 8；md 原句 8 | 相符 | 相符 |

## 三、R4 逐块对应（8/8）

逐块核：原句 1 的报名、原句 2 的「你选了 Hannah 的安全」、原句 3 的「我不信任你能爱我」、原句 4 的「你毁不掉我们」、原句 5 的 Irene 信、原句 6 的「不觉得自己属于任何地方」、原句 7 的「城墙/大地」、原句 7 的「城墙/大地」、原句 8 的「醒来就是我们中的一员」，全部与中文理解/关键词/为什么对应。施事：Komal 报名/表白/要求 Kiss，Augustin 道歉/咬颈/喂血，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “You chose Hannah’s safety. You made the right decision.” 译「你选择了 Hannah 的安全。你做了正确的决定」，施事是 Augustin。
- “I’m not that weak … I don’t fall apart just because a few vampires think I’m corrupt” 译「我没那么脆弱……我不会因为几个吸血鬼觉得我腐败就垮掉」，否定域正确。
- “I want to be a vampire” 是 Komal 说的，中文保留第一人称。
- “when you wake, you will be one of us” 译「醒来后你就是我们中的一员」，对象是 Komal。
