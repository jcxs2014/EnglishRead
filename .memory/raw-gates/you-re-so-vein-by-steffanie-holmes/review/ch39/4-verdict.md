# 4-verdict.md · ch39《the historically inaccurate heritage festival》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch39_chapter_39_komal.txt`｜受审：`ch39 the historically inaccurate heritage festival.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 5/5（段 5，查无 0） |
| 对应 | 5/5 |
| 形态 | 5 块（本章 2,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 6 条：相符 6 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Komal 不敢把 Augustin 的真相告诉朋友 | `text/ch39` 原句 2；md 原句 2 | 相符 | 相符 |
| V2 | 她编的「十岁女孩/罕见皮肤病/不能见阳光」 | `text/ch39` 原句 3；md 原句 3 | 年龄与病情相符（对应 Hannah） | 相符 |
| V3 | 「不准确历史遗产节」：轻松、滑稽、虚构关键时刻 | `text/ch39` 原句 4；md 原句 4 | 三项特征相符 | 相符 |
| V4 | 章末：也许搞砸了 Augustin，但不辜负 Hannah | `text/ch39` 原句 5；md 原句 5 | 相符 | 相符 |
| V5 | Mamma 的相亲对象细节未进 md | `text/ch39` 开头 | 细节 | 提示（不修） |

## 三、R4 逐块对应（5/5）

逐块核：原句 1 的「我是修东西的人」、原句 2 的「要帮忙就得交底」、原句 3 的编故事停顿、原句 4 的节庆方案、原句 5 的「不辜负 Hannah」，全部与中文理解/关键词/为什么对应。施事：Komal 编故事/抛点子，朋友们接力加码，Mamma 只在短信里，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “She’s ten years old” 是 Komal 编的谎话（原型是 Hannah），中文「十岁」未误写成事实陈述。
- “She’s human, but she’s got this… er, rare skin disease, so she can’t go out in the sunlight” 译「她是人类，只是得了……呃，一种罕见的皮肤病，不能见阳光」，谎言中的身份限定保留。
- “I’m not going to let Hannah down” 译「我不会让 Hannah 失望」，承诺对象是孩子。
- “Historically Inaccurate Heritage Festival” 译「不准确文化遗产节」，inaccurate 的反讽保留。
