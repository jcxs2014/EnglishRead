# 4-verdict.md · ch03《the killer watches from the shadows》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch03_chapter_3_the_killer.txt`｜受审：`ch03 the killer watches from the shadows.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 2/2（段 2，查无 0） |
| 对应 | 2/2 |
| 形态 | 2 块（短章，硬限 2–15） |
| 断言 | 共核 6 条：相符 5 / 提示 1 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 凶手为 Augustin 来到 Argleton，曾向 Ordo Exsecrati 举报其「堕落」无果 | `text/ch03` 中段；md 概括 | 相符 | 相符 |
| V2 | 他吸干 Alyra 后确认自己的能力 | `text/ch03` 中段；md 概括 | 相符 | 相符 |
| V3 | 计划让「吸血鬼市长」死于同族之手、制造混乱 | `text/ch03` 原句 2；md 原句 2 | 相符 | 相符 |
| V4 | 章末「Komal 会赢。我会确保如此」 | `text/ch03` 末两句；md 总结 | 总结覆盖，未立块 | 提示（不修） |

## 三、R4 逐块对应（2/2）

逐块核：原句 1 的「暗处微笑/她和我很像/他不会看见我」、原句 2 的「高调凶案/同类下手/混乱」，与中文理解/关键词/为什么对应。施事：凶手观察/策划/吸干 Alyra，Komal 与 Augustin 仅被观察，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “I informed the Ordo Exsecrati about his depravity” 译「曾向 Ordo Exsecrati 举报他的堕落」，举报对象与机构正确。
- “After draining Alyra” 译「吸干 Alyra 之后」，施事是凶手，未误成 Augustin。
- “friend of Gideon Blake” 译「Gideon Blake 的朋友」，指吸血鬼市长与 Gideon 的关系，未反转。
- “Komal will win. / I’ll make certain of it.” 的中文转述保留「确保」的施事是凶手。
