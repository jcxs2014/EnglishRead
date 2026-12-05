# 4-verdict.md · ch28《time to bite again》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch28_chapter_28_the_killer.txt`｜受审：`ch28 time to bite again.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 4/4（段 4，查无 0） |
| 对应 | 4/4 |
| 形态 | 4 块（本章 600 词左右，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 5 条：相符 5 / 提示 0 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 杀手写信给「不想见的人」谈 Augustin，对方随 Conclave 亲自来 | `text/ch28:1` 原句 1；md 原句 1 | 相符 | 相符 |
| V2 | 对方若知真相会杀他，尽管两人共享血缘 | `text/ch28` 原句 1；md 原句 1 | 血缘方向正确 | 相符 |
| V3 | 门外看见 Augustin 抱 Komal 进屋、按门框吻她 | `text/ch28` 原句 2；md 原句 2 | 相符 | 相符 |
| V4 | 三个「万一」：退选/怀孕/再被夺走 | `text/ch28` 中段；md 概括 | 三问顺序相符 | 相符 |
| V5 | 末句「又该我咬人了」 | `text/ch28` 原句 4；md 原句 4 | 七词与语义相符 | 相符 |

## 三、R4 逐块对应（4/4）

逐块核：原句 1 的「计划崩/共享血缘」、原句 2 的「像需要她才能呼吸」、原句 3 的「once again/被夺走」、原句 4 的「bite again」，全部与中文理解/关键词/为什么对应。施事：杀手蹲守/嫉妒/决定动手，Augustin 抱人/吻，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “even though we share blood” 指杀手与 Conclave 来人共享血缘（不是与 Augustin），中文「我们流着同样的血」保留这一关系。
- “what he has taken from me” 的 he 是 Augustin，与杀手有旧账；中文「他拿走本该属于我的东西」未误指 Conclave 来人。
- “It’s time for me to bite again.” 共七个词（It’s/time/for/me/to/bite/again），md 写「七个词」正确。
- “like he needs her to breathe” 译「像要靠她才能呼吸」，比喻未弱化成「深情地吻」。
