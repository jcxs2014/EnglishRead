# 4-verdict.md · ch42《the gorilla gardener》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch42_chapter_42_komal.txt`｜受审：`ch42 the gorilla gardener.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 9/9（段 9，查无 0） |
| 对应 | 9/9 |
| 形态 | 9 块（本书建议 8–14）；H1/导航/子项齐全 |
| 断言 | 共核 7 条：相符 7 / 提示 0 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Komal 认出 Augustin 就是 Gorilla Gardener | `text/ch42` 原句 3 一带；md 原句 3 | 识别方向为「她认出他」，未反转 | 相符 |
| V2 | 他用血让仙人掌开花 | `text/ch42` 原句 2；md 原句 2 | 施事为 Augustin，未反转 | 相符 |
| V3 | 他说送花主要是想看她笑 | `text/ch42` 原句 3 后段；md 原句 3 | 相符 | 相符 |
| V4 | 她承认怕被家人占据的空间吞没 | `text/ch42` 中段；md 概括 | 相符 | 相符 |
| V5 | 他列出「仔细计划/不愿一夜用尽」等理由停下 | `text/ch42` 原句 8；md 原句 8 | 相符 | 相符 |
| V6 | 章末「黑暗是朋友」 | `text/ch42` 原句 9；md 原句 9 | 相符 | 相符 |

## 三、R4 逐块对应（9/9）

逐块核：原句 1 的「饥饿治不好」、原句 2 的开花、原句 3 的清单、原句 4 的「美住在黑暗里」、原句 5 的「对别人不够/对我从来不是」、原句 6 的「护不住她和你」、原句 7 的履约之吻、原句 8 的计划、原句 9 的黑暗朋友，全部与中文理解/关键词/为什么对应。施事：Augustin 滴血开花/停住，Komal 认出/坦白，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “The Gorilla Gardener. It’s you.” 是 Komal 说的，md 导航已改为「她认出他」，未误写成 Augustin 自认。
- “You planted all those red flowers for Papa” 译「你种了那些红花，为了 Papa」，受益者是 Papa，未误成 Komal。
- “I have made many careful, considered plans for the two of us” 译「我为我们的将来做过许多仔细的、反复掂量的计划」，two of us 指两人，未扩成三人。
- “With him, the darkness is a friend” 译「有他在，黑暗是朋友」，条件关系保留。
