# 4-verdict.md · ch48《the sword and the storm》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch48_chapter_48_augustin.txt`｜受审：`ch48 the sword and the storm.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 9/9（段 9，查无 0） |
| 对应 | 9/9 |
| 形态 | 9 块（本章 4,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 7 条：相符 7 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Komal 给直升机命名 Aishwarya | `text/ch48` 开头；md 概括 | 相符 | 相符 |
| V2 | 飓风 Mindy 次日早晨登陆，必须赶回 | `text/ch48` 中段；md 概括 | 时间与风险相符 | 相符 |
| V3 | Hannah 被绑在石坛、胸口刻符号、血流不止 | `text/ch48` 原句 5；md 原句 5 | 伤情与位置正确 | 相符 |
| V4 | Kael 自曝与 husker 是笔友、十年前杀其父母 | `text/ch48` 原句 8；md 原句 8 | 双方关系与时间正确 | 相符 |
| V5 | Beth 抡杖、Komal 驾机、旋翼削头 | `text/ch48` 末段；md 概括 | 三个施事均正确 | 相符 |

## 三、R4 逐块对应（9/9）

逐块核：原句 1 的机库、原句 2 的 Aishwarya、原句 3 的 Airfix、原句 4 的从政初衷、原句 5 的 Hannah 祭坛、原句 6 的「我不能再失去你」、原句 7 的双剑被钉、原句 8 的「这算哪门子拯救 Upyr」、原句 9 的旋翼斩首，全部与中文理解/关键词/为什么对应。施事：Komal 驾驶、Augustin 挡剑、Beth 抡杖、Kael 被斩，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “your husker is my pen pal” 译「你的 husker 是我的笔友」，指 Kael 与剥皮者有通信，未误成 Kael 就是剥皮者。
- “Kael’s head falls neatly from his shoulders” 译「Kael 的头被切下」，施事是旋翼（Komal 驾驶），未误成 Augustin 砍的。
- “Hurricane Mindy” 译「飓风 Mindy」，名字与时间（次日早晨）均未改。
- “I’m terrified that I can’t protect her and I can’t protect you” 是 Augustin 说，对象为 Hannah 与 Komal。
