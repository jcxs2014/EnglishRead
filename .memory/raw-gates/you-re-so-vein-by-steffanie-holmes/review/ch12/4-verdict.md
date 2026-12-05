# 4-verdict.md · ch12《what neither of us will ever have》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch12_chapter_12_komal.txt`｜受审：`ch12 what neither of us will ever have.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 9/9（段 9，查无 0） |
| 对应 | 9/9 |
| 形态 | 9 块（本书建议 7–12）；H1/导航/子项齐全 |
| 断言 | 共核 7 条：相符 7 / 提示 0 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 夜售首夜满店，Komal 承认 Augustin 说对了 | `text/ch12:1` 一带；md 原句 1 | 相符 | 相符 |
| V2 | Beth 的冰箱血被撬窗偷走，且对方知道要找什么 | `text/ch12` 原句 2；md 原句 2 | 相符 | 相符 |
| V3 | 血取自客户，Alyra 教她混血做护理 | `text/ch12` 原句 3；md 原句 3 | 施事为 Alyra 教 Beth，未反转 | 相符 |
| V4 | Beth 是孤儿，Nevermore 是她唯一的家人 | `text/ch12` 原句 6；md 原句 6 | 相符 | 相符 |
| V5 | 窗外 Augustin 对女孩说「太冒险了」 | `text/ch12` 原句 7；md 原句 7 | 相符 | 相符 |
| V6 | Komal 想起他抱婴儿、自己不能生育 | `text/ch12` 原句 8–9；md 原句 8–9 | 相符 | 相符 |

## 三、R4 逐块对应（9/9）

逐块核：原句 1 的「Damn him」认输、原句 2 的「知道要找什么」、原句 3 的「是 Alyra 教我的」、原句 4 的「锁着的典籍/人皮装订」、原句 5 的「被锁文具柜」、原句 6 的「三个丈夫/唯一的家人」、原句 7 的「像上次那样遮掩」、原句 8 的「僵、笨、悄悄高兴」、原句 9 的三个 what 从句，全部与中文理解/关键词/为什么对应。施事：Beth 取客户血、Alyra 教她、Augustin 在窗外护女孩，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “I take it from my clients” 的主语是 Beth，不是 Alyra；中文「我从客户身上取的」保留第一人称，未误归。
- “Alyra was the one who showed me” 译「是 Alyra 教我的」，施事方向正确。
- “Mina’s three husbands” 译「Mina 的三个丈夫」，数字与原文一致（Mina 确有三任丈夫）。
- “what neither of us will ever have” 不点明具体所指，中文同样保持「我们两个人都永远不会拥有的东西」，未擅自补成「孩子」。
