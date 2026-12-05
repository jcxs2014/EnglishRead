# 4-verdict.md · ch15《the marriage resume plan》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch15_chapter_15_augustin.txt`｜受审：`ch15 the marriage resume plan.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 6/6（段 6，查无 0） |
| 对应 | 6/6 |
| 形态 | 6 块（本书建议 7–12 下限附近；硬限 2–15） |
| 断言 | 共核 6 条：相符 6 / 提示 1 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 爱人类被禁、危及二人与 Hannah | `text/ch15:1` 一带；md 原句 1 | 相符 | 相符 |
| V2 | 三个 Maybe：一周亮点／仍是有所欲的人／世界可更好 | `text/ch15` 原句 2；md 原句 2 | 排比层次相符 | 相符 |
| V3 | Hannah 反驳：Komal 知道吸血鬼却没跑、没拿圣水 | `text/ch15` 原句 4；md 原句 4 | 相符 | 相符 |
| V4 | 把简历投给 Chirag，让其判断；被丢开则 Komal 不必知道 | `text/ch15` 原句 5；md 原句 5 | 相符 | 相符 |
| V5 | 章末自嘲「最擅长填表」 | `text/ch15` 原句 6；md 原句 6 | 相符 | 相符 |

## 三、R4 逐块对应（6/6）

逐块核：原句 1 的四层收紧、原句 2 的三个 Maybe、原句 3 的「你是我的全世界」与 no matter… 的省略、原句 4 的 Hannah 反驳、原句 5 的「把自己交给父亲」、原句 6 的填表收束，全部与中文理解/关键词/为什么对应。施事：Augustin 自我否认/投简历，Hannah 点破并反驳，Chirag 尚未出场，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “You’re my whole world” 是对 Hannah 说，不是对 Komal 说；中文「你就是我的整个世界」在语境中指向女儿，未被误读成情话。
- “force Komal to consider me seriously” 译「逼 Komal 认真把我当成一个求婚者来考虑」，force 的施压意味保留，未软化成「让」。
- “If there’s one thing I’m good at, it’s filling in forms.” 译「要说我有什么擅长的，那就是填表」，自嘲语气与原文一致。
- “a man who wants, who wishes, who yearns” 三动词译「有所欲、有所愿、有所渴求」，未合并成一个「想要」。
