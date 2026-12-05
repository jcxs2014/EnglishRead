# 4-verdict.md · ch37《you make it very hard》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch37_chapter_37_augustin.txt`｜受审：`ch37 you make it very hard.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 6/6（段 6，查无 0） |
| 对应 | 6/6 |
| 形态 | 6 块（本章 2,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 7 条：相符 5 / 提示 1 / 阻断 1（已修） / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 她只要提 Sanctus 贿赂，Conclave 就能把他踢出竞选 | `text/ch37` 原句 1；md 原句 1 | 相符 | 相符 |
| V2 | Kael 当众掐住她脖子，藤蔓夺刀缠头 | `text/ch37` 原句 2–3；md 原句 2–3 | 施事为 Augustin 的藤蔓，未反转 | 相符 |
| V3 | Kael 真正要的是 Hannah 的证据，她因此拒绝 | `text/ch37` 后段 | 关键转折；导航已补 | **阻断（已修）** |
| V4 | 她承诺若他出事会照顾 Hannah | `text/ch37` 原句 4；md 原句 4 | 承诺对象是 Hannah，正确 | 相符 |
| V5 | 「你让一个孤独的人很难继续孤独」收束 | `text/ch37` 原句 5；md 原句 5 | 十六词与语义相符 | 相符 |

## 三、R4 逐块对应（6/6）

逐块核：原句 1 的连锁代价、原句 2 的藤蔓夺刀、原句 3 的「保护所爱之人」、原句 4 的照顾 Hannah、原句 5 的「孤独的人」、原句 6 的「Kael 拼不出自己的名字」，全部与中文理解/关键词/为什么对应。施事：Augustin 藤蔓反击/收手，Komal 拒绝/承诺，Kael 掐人/离场，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “mention the Sanctus bribe” 译「提一句 Sanctus 那笔贿赂」，贿赂来源与用途未混淆。
- “vines shoot from the cuffs of my sleeves” 施事是 Augustin，中文「藤蔓从我袖口射出」正确。
- “I’d take care of Hannah” 译「我会照顾 Hannah」，承诺对象是孩子，不是 Augustin。
- “for a lonely man to stay lonely” 译「让一个孤独的人继续孤独」，双重否定式的抱怨语气保留。
