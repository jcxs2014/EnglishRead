# 4-verdict.md · ch22《a man about a spark》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch22_chapter_22_komal.txt`｜受审：`ch22 a man about a spark.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 6/6（段 6，查无 0） |
| 对应 | 6/6 |
| 形态 | 6 块（本书建议 7–12 下限附近；硬限 2–15） |
| 断言 | 共核 6 条：相符 6 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Komal 草拟短信，手指停在 SEND 上 | `text/ch22:1` 一带；md 原句 1 | 相符 | 相符 |
| V2 | Papa 说 Augustin 整晚在花园除草、陪孩子玩 | `text/ch22` 原句 2；md 原句 2 | 施事为 Augustin，未反转 | 相符 |
| V3 | Papa 说「一个男人不会为不喜欢的女人跪一晚上」 | `text/ch22` 原句 4；md 原句 4 | 相符 | 相符 |
| V4 | Papa 劝她别让恐惧赢 | `text/ch22` 原句 5；md 原句 5 | 相符 | 相符 |
| V5 | 她发「a man about a spark」 | `text/ch22` 原句 6；md 原句 6 | 相符 | 相符 |

## 三、R4 逐块对应（6/6）

逐块核：原句 1 的「SEND 前停住」、原句 2 的「保姆/屁股」玩笑、原句 3 的「我知道那种滋味」、原句 4 的「realness 哪怕难看」、原句 5 的「别让恐惧赢」、原句 6 的「火花短信」，全部与中文理解/关键词/为什么对应。施事：Komal 拖短信/出门，Papa 递外套并劝说，双胞胎送回外套，Celeste 给地址，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “I know what that feels like” 是 Komal 说自己认得那种绝望，不是 Papa 说；中文「我知道那是什么滋味」主语正确。
- “A man does not spend the evening … for a woman he doesn’t like” 译「一个男人不会……为一个他不喜欢的女人」，双重否定方向正确。
- “You are real with each other” 译「你们对彼此是真的」，realness 译「这份真」，未改成「般配」。
- “Don’t let this be one of them” 译「别让这次变成其中之一」，指代「后悔的时候」，未误指「机会」。
