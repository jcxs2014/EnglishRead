# 4-verdict.md · ch55《the altar and the poison garden》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch55_chapter_55_augustin.txt`｜受审：`ch55 the altar and the poison garden.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 9/9（段 9，查无 0） |
| 对应 | 9/9 |
| 形态 | 9 块（本书建议 8–14）；H1/导航/子项齐全 |
| 断言 | 共核 7 条：相符 7 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Komal 用狮鹫雕像腿砸祭坛、碎石堵沟槽 | `text/ch55` 原句 2–3；md 原句 2–3 | 施事为她，工具正确 | 相符 |
| V2 | 她割开手臂验证 Hannah 能自控 | `text/ch55` 中段；md 概括 | 相符 | 相符 |
| V3 | Dante 作证看见 Kael 提血剑离开 | `text/ch55` 原句 6；md 原句 6 | 证人、凶手、动作均正确 | 相符 |
| V4 | Hierophant 水晶验真话、判决拖到破晓 | `text/ch55` 中段；md 概括 | 相符 | 相符 |
| V5 | 章末她否认「我们」、说自己已放下 | `text/ch55` 原句 9；md 原句 9 | 相符 | 相符 |

## 三、R4 逐块对应（9/9）

逐块核：原句 1 的「解剖/抽血/串骨」、原句 2 的狮鹫腿、原句 3 的灰雪与堵槽、原句 4 的「不该背叛她」、原句 5 的「这不叫作吸血鬼吗」、原句 6 的 Dante 证词、原句 7 的舒适牢房、原句 8 的母亲花园、原句 9 的否认，全部与中文理解/关键词/为什么对应。施事：Komal 砸坛/割臂，Dante 作证，Hierophant 验真，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “I saw Kael Morrigan leave with his bloody sword” 是 Dante 的证词，中文「我看见 Kael Morrigan 提着带血的剑离开」施事与目击者正确。
- “You force Hannah to hide away … Isn’t that called ‘being a vampire’?” 是 Komal 对祭司说的，中文保留反问对象。
- “I’ve moved on” 译「我已经放下了」，是 Komal 的否认，未误成 Augustin。
- “a high-ranking priest” 的监护条件在 ch57 才完整出现，本章未提前写成 Dante。
