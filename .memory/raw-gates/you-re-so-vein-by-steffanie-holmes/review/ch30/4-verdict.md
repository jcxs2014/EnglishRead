# 4-verdict.md · ch30《twenty minutes to the debate》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch30_chapter_30_komal.txt`｜受审：`ch30 twenty minutes to the debate.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 4/4（段 4，查无 0） |
| 对应 | 4/4 |
| 形态 | 4 块（本章 2,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 5 条：相符 5 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 短信：仍参选、不辜负 Papa、胜选保留夜售与 Hannah 想要的东西 | `text/ch30` 原句 1；md 原句 1 | 相符 | 相符 |
| V2 | 她自问怎么能在台上否定他关心孩子/治安 | `text/ch30` 原句 2；md 原句 2 | 三个问句层次相符 | 相符 |
| V3 | 对镜打气：初吻只算意外、赢了逼吸血鬼改法、为 Hannah | `text/ch30` 原句 4；md 原句 4 | 相符 | 相符 |
| V4 | Beth 把她推出门 | `text/ch30` 末段；md 概括 | 相符 | 相符 |

## 三、R4 逐块对应（4/4）

逐块核：原句 1 的四句短信、原句 2 的三个 How can I、原句 3 的十三分钟眼线、原句 4 的 Just because/Now that/No matter 三层自我说服，全部与中文理解/关键词/为什么对应。施事：Komal 发短信/自问/打气，Beth 摇醒并推出门，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “I couldn’t disappoint Papa” 译「我不能让 Papa 失望」，否定与对象正确。
- “the best kiss of your life” 译「此生最好的一个吻」，不是「初吻」；原文指的是昨晚的吻，未被误写成 first kiss。
- “thirteen minutes I don’t have” 译「十三分钟——我根本没有的十三分钟」，数字与自嘲保留。
- “Hannah deserves this” 译「Hannah 应该得到这个」，受益者是 Hannah，未误成 Komal 自己。
