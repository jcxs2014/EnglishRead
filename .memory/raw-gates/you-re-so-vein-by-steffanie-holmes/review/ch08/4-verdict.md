# 4-verdict.md · ch08《the stationery cupboard conversation》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch08_chapter_8_augustin.txt`｜受审：`ch08 the stationery cupboard conversation.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 7/7（段 7，查无 0） |
| 对应 | 7/7 |
| 形态 | 7 块（本书建议 7–12）；H1/导航/子项齐全 |
| 断言 | 共核 6 条：相符 6 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Conclave 表面谈「人类性关系律法」、实查 Sanctus Estate | `text/ch08` 原句 6；md 原句 6 | 明暗两层均保留 | 相符 |
| V2 | Komal 以「竞选对手 / 唯一知情人类 / 旅游理事会主席」三重身份要求参与 | `text/ch08` 原句 7；md 原句 7 | 三重身份逐条对上 | 相符 |
| V3 | 只有 Komal 知道 Augustin 是吸血鬼，故用隔音柜 | `text/ch08` 开头；md 导航 | 相符 | 相符 |
| V4 | 门被反锁、灯泡熄灭收束 | `text/ch08` 末段；md 导航/总结 | 相符 | 相符 |
| V5 | 十五分钟后大厅交给 Naughty Knitting Club | `text/ch08:1` 一带 | 细节未进 md | 提示（不修） |
| V6 | 锁门者为 Councillor McDougal | `text/ch08` 中段 | 姓名未进 md | 提示（不修） |

## 三、R4 逐块对应（7/7）

逐块核：原句 1 的括号自白、原句 2 的「捣蛋鬼/意大利气味」、原句 4 的「对乌发烦人精过敏」、原句 5 的「若能告诉你」、原句 6 的明暗议程、原句 7 的三重身份，均与中文理解/关键词/为什么一一对应。施事：Augustin 约谈与让步、Komal 亮护符并坚持参与、 vines 关门（非 Komal），无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；quote_long 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数 7 在建议区间。

## 五、已核实为正确

- “human copulation” 译作「人类性关系」保留了原文的直白程度，未过度露骨化或删改。
- “eighty-five per cent” 译「八成」是中文习惯比例，数值等价（85%→八成）且保留自嘲语气。
- “sharp and Italian” 不点明是蒜味，中文同样只写「刺鼻的、意大利式的东西」，未擅自补成「大蒜」。
- “the only human on the council who knows about vampires” 译「议事会里唯一知道吸血鬼存在的人类」，唯一性作用域在议事会内，未扩大成全书。
