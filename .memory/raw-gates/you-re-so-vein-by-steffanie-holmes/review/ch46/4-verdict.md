# 4-verdict.md · ch46《all of this is life》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch46_chapter_46_komal.txt`｜受审：`ch46 all of this is life.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 8/8（段 8，查无 0） |
| 对应 | 8/8 |
| 形态 | 8 块（本章 4,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 7 条：相符 5 / 提示 2 / 阻断 1（已修） / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 头条：市长候选人因隐私泄露被取消资格 | `text/ch46` 开头；md 概括 | 相符 | 相符 |
| V2 | Mamma 说 Papa 病情不会很快好转、她该搬出去 | `text/ch46` 原句 2；md 原句 2 | 相符 | 相符 |
| V3 | 「这就是生活，你不能一直修」 | `text/ch46` 原句 4；md 原句 4 | 相符 | 相符 |
| V4 | Beth 报信：Hannah 与 Reginald 失踪、Kael 也不见 | `text/ch46` 后段；md 概括 | 相符 | 相符 |
| V5 | Dante 与 Isabelle 相爱、指认 Kael | `text/ch46` 末段 | 关键证词；导航已补 | **阻断（已修）** |

## 三、R4 逐块对应（8/8）

逐块核：原句 1 的「修不好父亲」、原句 2 的「你该搬出去」、原句 3 的「你觉得辜负了我们」、原句 4 的「这就是生活」、原句 5 的「我需要这些话」、原句 6 的「Team Komal」、原句 7 的「像捕食者」、原句 8 的「Kael Morrigan」，全部与中文理解/关键词/为什么对应。施事：Mamma 劝搬/剖析，Beth 道歉/报信，Dante 喊冤/指认，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “He’s not getting better anytime soon. That’s why you should move out.” 译「他不会很快好起来，这就是为什么你该搬出去」，因果方向正确。
- “All of this is life, my daughter. … you can’t keep trying to fix it.” 译「这一切都是生活……你不能一直想着去修它」，说话人是 Mamma。
- “Hannah and Reginald are missing” 的中文「Hannah 与 Reginald 失踪」未把 Reginald 误写成 Kael。
- “I loved her” 是 Dante 说 Isabelle，不是 Augustin 说 Komal；中文「他爱伊莎贝尔」归属正确。
