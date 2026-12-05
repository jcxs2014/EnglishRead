# 4-verdict.md · ch53《that and a helicopter》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch53_chapter_53_komal.txt`｜受审：`ch53 that and a helicopter.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 6/6（段 6，查无 0） |
| 对应 | 6/6 |
| 形态 | 6 块（本章 3,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 6 条：相符 6 / 提示 1 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Augustin 被洪水冲走、藤蔓缠滑橇获救 | `text/ch53` 原句 1；md 原句 1 | 施事与工具正确 | 相符 |
| V2 | 朋友用橙色喷漆画 K 字停机位 | `text/ch53` 中段；md 概括 | 相符 | 相符 |
| V3 | Preeti 道歉：把妹妹当佣人、视付出为理所当然 | `text/ch53` 原句 4；md 原句 4 | 道歉方向正确 | 相符 |
| V4 | Irene 已带走 Hannah，Dante 阻止失败 | `text/ch53` 后段；md 概括 | 相符 | 相符 |
| V5 | Komal 说「还有一架直升机」 | `text/ch53` 原句 6；md 原句 6 | 相符 | 相符 |

## 三、R4 逐块对应（6/6）

逐块核：原句 1 的「她稳住/他攀爬」、原句 2 的「湿男人爬过来」、原句 3 的功劳簿、原句 4 的道歉、原句 5 的「不能又失去她」、原句 6 的「还有一架直升机」，全部与中文理解/关键词/为什么对应。施事：Komal 驾驶/救人，Augustin 攀爬/被拖入，Preeti 道歉，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “rescued me and my daughter … saved your grandparents” 的获救者分别是 Augustin/Hannah 与外公外婆，中文未错置。
- “I’ve been treating you like a servant” 译「我一直把你当佣人使」，施事是 Preeti，受害者是 Komal。
- “Irene has taken Hannah” 译「Hannah 被 Irene 带走了」，施事方向正确。
- “That, and a helicopter.” 译「那个，还有一架直升机」，That 指前文的「决心/鞋」，未误指。
