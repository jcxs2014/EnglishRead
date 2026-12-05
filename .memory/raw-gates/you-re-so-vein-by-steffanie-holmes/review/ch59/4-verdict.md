# 4-verdict.md · ch59《she said yes》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch59_chapter_59_komal.txt`｜受审：`ch59 she said yes.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 6/6（段 6，查无 0） |
| 对应 | 6/6 |
| 形态 | 6 块（本章 3,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 7 条：相符 7 / 提示 1 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Conclave 修法允许人类与吸血鬼结婚 | `text/ch59` 原句 1；md 原句 1 | 相符 | 相符 |
| V2 | Lady of Agony 因 Kael 缺席任 Nightshade 代表并投赞成 | `text/ch59` 开头；md 概括 | 相符 | 相符 |
| V3 | Augustin 输给 Reggie，Komal 被取消资格 | `text/ch59` 中段；md 概括 | 选举结果与原因相符 | 相符 |
| V4 | 地块是 Komal 母亲替 Augustin 找到的 | `text/ch59` 原句 5；md 原句 5 | 归属与经手人正确 | 相符 |
| V5 | 求婚：藤蔓托盒、三颗红宝石戒指 | `text/ch59` 后段；md 概括 | 相符 | 相符 |
| V6 | 「Yes」是 Komal 与 Hannah 一起说 | `text/ch59` 原句 6；md 原句 6 | 两人同时说，未写成三人 | 相符 |

## 三、R4 逐块对应（6/6）

逐块核：原句 1 的「不一夜改变/最大改动」、原句 2 的 Mamma、原句 3 的「仍不敢相信被选中」、原句 4 的「只属于你/不会选错」、原句 5 的「地是我的/母亲找的/还有你」、原句 6 的「我们同时说/冷暖对顶」，全部与中文理解/关键词/为什么对应。施事：Winnie 宣读、Augustin 求婚、Komal 与 Hannah 答 yes，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “Your mother found it for me” 是 Augustin 说 Komal 的母亲替他找的地，中文「你母亲替我找到的」归属正确。
- “For Hannah and me. And you.” 三个人名/代词分层，中文「给 Hannah 和我。还有你。」保留。
- “we say together” 的 we 是 Komal 与 Hannah（Hannah 刚问结果），中文「我们同时说」未扩成三人。
- “beaten by Reggie” 译「输给 Reggie」，胜者与败者方向正确。
