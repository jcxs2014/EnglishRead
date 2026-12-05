# 4-verdict.md · ch02《running for mayor against a vampire》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch02_chapter_2_komal.txt`｜受审：`ch02 running for mayor against a vampire.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 6/6（段 6，查无 0） |
| 对应 | 6/6 |
| 形态 | 6 块（本章 2,800 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 6 条：相符 6 / 提示 1 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 施工预计 4–5 周、白天施工、商铺改傍晚营业 | `text/ch02` 开头短信；md 原句 1 一带 | 周数与安排相符 | 相符 |
| V2 | Augustin 说「You know what I am」并露獠牙 | `text/ch02` 原句 5；md 原句 5 | 身份揭示正确 | 相符 |
| V3 | 距选举三周，Komal 宣布参选 | `text/ch02` 后段；md 概括 | 三周相符 | 相符 |
| V4 | 她把生日蛋糕糊在他脸上 | `text/ch02` 末段；md 概括 | 施事为 Komal，未反转 | 相符 |
| V5 | 三名死者与 Celeste 狼人身份未展开 | `text/ch02` 中段 | 背景回顾 | 提示（不修） |

## 三、R4 逐块对应（6/6）

逐块核：原句 1 的脾脏玩笑、原句 2 的怪候选人、原句 3 的「维多利亚反派」、原句 4 的遮阳棚/独角兽、原句 5 的「你知道我是什么」、原句 6 的「爸爸生病牌」，全部与中文理解/关键词/为什么对应。施事：Komal 摔手机/追人/宣布参选/糊蛋糕，Augustin 承认身份/要选票，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “4–5 weeks” 译「4–5 周」，区间与原文一致。
- “You know what I am” 译「你知道我是什么」，不是「你知道我是谁」，身份语义保留。
- “I’m running for mayor. Against you.” 译「我也来竞选市长」并在总结点明「与你对选」，对手关系保留。
- “the life of the party / play the sick papa card” 译「派对上的开心果/打爸爸生病这张牌」，比喻均保留。
