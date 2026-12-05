# 4-verdict.md · ch45《stop》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch45_chapter_45_komal.txt`｜受审：`ch45 stop.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 8/8（段 8，查无 0） |
| 对应 | 8/8 |
| 形态 | 8 块（本章 4,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 7 条：相符 7 / 提示 1 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 她当众喊停，说「现在根本不想当市长，因为你们」 | `text/ch45` 原句 2；md 原句 2 | 相符 | 相符 |
| V2 | 「一百种细微方式」的索要与她从不说不 | `text/ch45` 原句 5；md 原句 5 | 相符 | 相符 |
| V3 | Augustin 僵硬念稿，举报她侵犯隐私/滥用职位 | `text/ch45` 原句 6–7；md 原句 6–7 | 罪名与施事正确 | 相符 |
| V4 | 击垮她的是 Papa 垂下眼睛的羞耻 | `text/ch45` 后段；md 概括 | 相符 | 相符 |
| V5 | Winnie 回来报 Augustin 失踪 | `text/ch45` 原句 8；md 原句 8 | 说话人正确 | 相符 |

## 三、R4 逐块对应（8/8）

逐块核：原句 1 的「爱不该是交易」、原句 2 的三重否定、原句 3 的「五年」、原句 4 的「裂开/不缩小」、原句 5 的「一百种方式」、原句 6 的僵硬念稿、原句 7 的「像 Alaric 的剑」、原句 8 的失踪通报，全部与中文理解/关键词/为什么对应。施事：Komal 喊停/说破，Augustin 念稿/举报，Papa 垂眼，Winnie 报信，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “I have spent the last five years showing up for you” 译「我这五年没有一直站在你们身边」，五年与施事方向正确。
- “a hundred tiny ways” 译「一百种细微的方式」，不是「一百次」，量词与原文一致。
- “reads stiffly from the paper, as if he’s auditioning” 译「僵硬地念着纸上的字，像在试镜」，施事为 Augustin，未误成 Komal。
- “I went back to tell Augustin what an idiot he was” 的说话人是 Winnie（上一段已标明），md 未误归给 Beth。
