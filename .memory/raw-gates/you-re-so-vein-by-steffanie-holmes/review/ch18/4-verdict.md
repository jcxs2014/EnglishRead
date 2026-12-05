# 4-verdict.md · ch18《i must forget komal ahuja》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch18_chapter_18_augustin.txt`｜受审：`ch18 i must forget komal ahuja.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 4/4（段 4，查无 0） |
| 对应 | 4/4 |
| 形态 | 4 块（本章 1,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 5 条：相符 5 / 提示 1 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Alaric 可为真爱破例，Augustin 无爵位/无 Lady of Agony 撑腰 | `text/ch18:1` 一带；md 原句 1 | 相符 | 相符 |
| V2 | Dante 在车道拦住他，说「多年未见，以为可以谈谈」 | `text/ch18` 中段；md 概括 | 相符 | 相符 |
| V3 | Augustin 推倒 Dante 逃开；Dante 喊「我爱过她，也失去了你」 | `text/ch18` 原句 3；md 原句 3 | 施事正确 | 相符 |
| V4 | 他判断 Komal 厌恶自己，决定忘记她 | `text/ch18` 原句 4；md 原句 4 | 相符 | 相符 |
| V5 | Hannah 的派对留言未进 md | `text/ch18` 章首 | 喜剧引子 | 提示（不修） |

## 三、R4 逐块对应（4/4）

逐块核：原句 1 的「别人可以破例」、原句 2 的「至少我以为那是雨」、原句 3 的「你不懂爱/我失去了她和你」、原句 4 的「有人会选我」，全部与中文理解/关键词/为什么对应。施事：Augustin 推人、Dante 追喊、Augustin 心里回「我知道」，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “I don’t have ‘Lord’ before my name or the Lady of Agony on my side” 译「名字前没有勋爵，身边也没有痛苦夫人」，两处缺失都保留。
- “At least, I think they’re raindrops” 译「至少，我以为那是雨珠」，不确定语气保留，未写成「我在哭」。
- “I lost her, and I lost you, too” 译「我失去了她，也失去了你」，两个宾语方向正确。
- “might choose me” 译「也许会选我」，被动等待被选中的语义保留，未改成「也许会选择她」。
