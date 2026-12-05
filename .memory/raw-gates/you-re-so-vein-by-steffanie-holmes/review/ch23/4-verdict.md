# 4-verdict.md · ch23《the labyrinth shoe shop》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch23_chapter_23_komal.txt`｜受审：`ch23 the labyrinth shoe shop.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 5/5（段 5，查无 0；原句 4 含 `…`，逐段独立取证命中） |
| 对应 | 5/5 |
| 形态 | 5 块（本章 2,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 6 条：相符 6 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 黑暗中胸口发紧，独自走夜路 | `text/ch23:1` 原句 1；md 原句 1 | 相符 | 相符 |
| V2 | Quoth 送来 Dora 的 spell bag | `text/ch23` 原句 2 一带；md 概括 | 相符 | 相符 |
| V3 | Augustin 陪女孩玩迷宫鞋店，鞋被涂水钻 | `text/ch23` 原句 3–4；md 原句 3–4 | 相符 | 相符 |
| V4 | 她踩灌木暴露，被叫出来后划伤、倒下 | `text/ch23` 原句 5；md 原句 5 | 相符 | 相符 |
| V5 | Sam 的嘲讽未进 md | `text/ch23` 中段 | 内心旧伤细节 | 提示（不修） |

## 三、R4 逐块对应（5/5）

逐块核：原句 1 的「世界边缘缩拢」、原句 2 的「靠他的气味迈步」、原句 3 的「卷袖的随意性感」、原句 4 的「两个尺码/胸口发酸」、原句 5 的「该跑/需要跑/必须跑」与「官僚变捕食者」，全部与中文理解/关键词/为什么对应。施事：Quoth 送袋、Augustin 陪女孩玩、Komal 踩灌木被发现，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “Quoth” 是 Mina 的渡鸦丈夫，md 译「一只渡鸦」并在概括点名 Quoth，未误写成 Dora 的鸟。
- “from Dora” 的符袋归属 Dora，md 写「署名 Dora 的符袋」，来源正确。
- “two sizes – the girl’s size, and Augustin’s size” 译「只有两个尺码——女孩的，和 Augustin 的」，两个所有格方向正确。
- “for the first time, Augustin Durant looks less stuffy bureaucrat and more predator” 译「看上去不再像一本正经的官僚，而像捕食者」，比较方向未反转。
