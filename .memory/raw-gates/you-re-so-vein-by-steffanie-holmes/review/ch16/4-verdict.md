# 4-verdict.md · ch16《the marriage resume read aloud》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch16_chapter_16_komal.txt`｜受审：`ch16 the marriage resume read aloud.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 9/9（段 9，查无 0） |
| 对应 | 9/9 |
| 形态 | 9 块（本书建议 7–12）；H1/导航/子项齐全 |
| 断言 | 共核 7 条：相符 7 / 提示 3 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 朗读简历的是 Isis（不是 Beth） | `text/ch16:38` 一带 “Isis is reading it aloud”；md 概括/原句 4 | 说话人正确 | 相符 |
| V2 | 年龄：生理 36、按儒略历 150 | `text/ch16` 原句 4；md 原句 4 | 数字与历法名相符 | 相符 |
| V3 | 饮食：只喝经同意的成人血、绝不喝 di Sangro 年份酒 | `text/ch16` 原句 4；md 原句 4 | 相符 | 相符 |
| V4 | Komal 撕简历、撒彩纸、宣布嫁给「绝对不是你」的人 | `text/ch16` 原句 8；md 原句 8 | 相符 | 相符 |
| V5 | Augustin 离开时脚步拖沓，Komal 觉得他像失望 | `text/ch16` 末段；md 概括 | 相符 | 相符 |

## 三、R4 逐块对应（9/9）

逐块核：原句 1 的驾驶平静、原句 2 的香料与父亲空位、原句 3 的择偶条件、原句 4 的简历年龄/饮食、原句 5 的摩羯自述、原句 6 的「镶钻的疮」、原句 7 的风险评估、原句 8 的撕纸、原句 9 的侧聊，全部与中文理解/关键词/为什么对应。施事：Isis 朗读、Komal 撕纸、Augustin 承认并离开、Dora/Maisie 侧聊，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- 朗读简历的是 Isis：`text/ch16:38` 明写 “Isis is reading it aloud over my shoulder”，md 未误归给 Beth。
- “Julian calendar, one hundred and fifty” 译「按儒略历算，一百五十」，历法名与数字均未改写。
- “Absolutely no di Sangro vintage” 译「绝对不碰 di Sangro 家的年份酒」，否定强度保留。
- “I’m going to marry someone fabulous and fun and absolutely not you” 译「绝妙、有趣、绝对不是你」，三重形容与否定落点均在。
