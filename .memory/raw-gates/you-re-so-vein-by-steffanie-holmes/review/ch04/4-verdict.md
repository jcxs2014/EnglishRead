# 4-verdict.md · ch04《therefore augustin durant for mayor》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch04_chapter_4_augustin.txt`｜受审：`ch04 therefore augustin durant for mayor.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 4/4（段 4，查无 0） |
| 对应 | 4/4 |
| 形态 | 4 块（本章 1,100 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 6 条：相符 6 / 提示 0 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Hannah 下周生日；Augustin 每年二月过 Bloodeve | `text/ch04` 中段；md 概括 | 相符 | 相符 |
| V2 | Hannah 因希腊神话迷上迷宫；Augustin 为她建迷宫 | `text/ch04` 中段；md 叙事 | 相符 | 相符 |
| V3 | Gideon 把 Sanctus 一半控制权给 Arabella，她不知 Augustin 的秘密 | `text/ch04` 后段；md 概括 | 相符 | 相符 |
| V4 | 他断定 Komal 不会真参选，若参选就要拉下她 | `text/ch04` 原句 4；md 原句 4 | 相符 | 相符 |

## 三、R4 逐块对应（4/4）

逐块核：原句 1 的「她从狗后探头/身体垮下」、原句 2 的「Gideon 靠不住，所以我自己来」、原句 3 的「忒修斯娃娃像 Komal」、原句 4 的「她不会真选」，全部与中文理解/关键词/为什么对应。施事：Augustin 抱 Hannah/下决心，Hannah 玩娃娃，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “Therefore, Augustin Durant for mayor” 译「所以，Augustin Durant 竞选市长」，结论句的自我提名语气保留。
- “Theseus is a girl doll … The doll reminds me of Komal” 译「忒修斯是个女孩娃娃……这个娃娃让我想起 Komal」，联想方向正确。
- “next week” 生日与「二月 Bloodeve」两个时间点未混用。
- “if Gideon won’t help me … I’ll have to change them myself” 译「如果 Gideon 不肯帮我……我就只好自己来改变」，条件与施事正确。
