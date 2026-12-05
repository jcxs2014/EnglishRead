# 4-verdict.md · ch17《a launch party full of vampires and aunties》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch17_chapter_17_komal.txt`｜受审：`ch17 a launch party full of vampires and aunties.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 13/13（段 13，查无 0） |
| 对应 | 13/13 |
| 形态 | 13 块（本书建议 8–14）；H1/导航/子项齐全 |
| 断言 | 共核 8 条：相符 5 / 提示 2 / 阻断 1（已修） / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 三位代表：Kael Morrigan / Irene / Dante di Sangro，分属三法庭 | `text/ch17:120` 一带；md 原句 5 与导航 | 姓名与出场相符；法庭归属本章未全列 | 相符 |
| V2 | Irene 宣布挑战：Komal 与 Augustin 共同完成，没有人类活下来 | `text/ch17:303` | 关键设定；导航已补 | **阻断（已修）** |
| V3 | Dante 吻手、嗅香、称她 hostess；Augustin 挡前 | `text/ch17:120–123` | 未进 md | 提示（不修） |
| V4 | Kael 两次动剑（抵喉/挥砍），剑锋差一寸掠过鼻尖 | `text/ch17:165` 起；md 原句 5 | 第二次收场与原文一致 | 相符 |
| V5 | Harish 自称未来丈夫、以 Titterjays 终生配对作比 | `text/ch17` 原句 8；md 原句 8 | 相符 | 相符 |
| V6 | Augustin：「宁学招魂术也不约会」「我不可能爱上你」 | `text/ch17` 原句 10/12；md 原句 10/12 | 相符 | 相符 |

## 三、R4 逐块对应（13/13）

逐块核：原句 1 的观鸟自述、原句 2 的风滚草自嘲、原句 3 的「没请他」、原句 4 的喉结、原句 5 的「先捅再问」、原句 6 的女巫团救场、原句 7 的旧日客厅、原句 8 的 Titterjays、原句 9 的狼与「我的」、原句 10 的招魂术、原句 11 的恐龙公园、原句 12 的自我反驳、原句 13 的塑料恐龙，全部与中文理解/关键词/为什么对应。施事：Dante 按 Kael 手臂、Augustin 挡人、Harish 自称丈夫、Augustin 否认后离开，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “We will not drink the hostess” 译「我们不喝女主人」，保留吸血鬼把 hostess 当饮品的双关，未译成「不许对女主人无礼」。
- “take up necromancy before dating me” 译「宁可去学招魂术，也不会跟我约会」，施事是 Komal（她宁可），未反转成 Augustin。
- “I cannot possibly be in love with you” 的否定与「我不可能爱上你」一致，未译成「我不爱你」。
- “two West Argleton Titterjays, mating for life” 译「两只西 Argleton 的 Titterjays，终生配对」，鸟名保留原文，未虚构译名。
