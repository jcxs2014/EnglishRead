# 4-verdict.md · ch47《the accursed order》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch47_chapter_47_augustin.txt`｜受审：`ch47 the accursed order.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 8/8（段 8，查无 0） |
| 对应 | 8/8 |
| 形态 | 8 块（本章 4,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 7 条：相符 7 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Kael 杀了 Augustin 的父母与 Isabelle | `text/ch47` 开头与末段；md 概括 | 相符 | 相符 |
| V2 | 他在演讲中背叛 Komal 是故意的，为让她远离危险 | `text/ch47` 开头；md 概括 | 相符 | 相符 |
| V3 | Ordo Exsecrati 是秘密猎杀 Dhampir 的教团 | `text/ch47` 原句 3；md 原句 3 | 机构性质正确 | 相符 |
| V4 | Hannah 是 Isabelle 与 Dante 的女儿 | `text/ch47` 原句 4；md 原句 4 | 生父生母正确 | 相符 |
| V5 | Kael 不是剥皮者（体型/香水差异） | `text/ch47` 后段；md 概括 | 区分方向正确 | 相符 |
| V6 | Komal 坚持驾机、Augustin 让步 | `text/ch47` 末段；md 概括 | 相符 | 相符 |

## 三、R4 逐块对应（8/8）

逐块核：原句 1 的「背叛她」、原句 2 的「人性只剩一根线」、原句 3 的 Ordo 法理、原句 4 的「Isabelle 的孩子，我的孩子」、原句 5 的「她仍是我的」、原句 6 的「他的痛苦说服了我」、原句 7 的「先找孩子」、原句 8 的「两把剑/歌特超级英雄」，全部与中文理解/关键词/为什么对应。施事：Dante 讲真相/请求同行，Augustin 搜索/让步，Komal 坚持飞行，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “Isabelle’s child. My child.” 是 Dante 说 Hannah 是他的女儿，中文「Isabelle 的孩子，我的孩子」归属正确。
- “Kael Morrigan killed my parents, my Isabelle” 译「Kael Morrigan 杀了我的父母，我的 Isabelle」，三人受害关系正确。
- “Kael isn’t the husker … the husker was smaller, less broad” 译「Kael 不是剥皮者……对方更小、更不魁梧」，区分方向未反转。
- “I promised that Hannah would always have me” 译「我答应过 Hannah 永远有我在」，受益者是女儿。
