# 4-verdict.md · ch09《the dark cupboard confession》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch09_chapter_9_komal.txt`｜受审：`ch09 the dark cupboard confession.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 9/9（段 9，查无 0） |
| 对应 | 9/9 |
| 形态 | 9 块（本书建议 7–12）；H1/导航/子项齐全 |
| 断言 | 共核 8 条：相符 8 / 提示 3 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 36 岁、申请获批、本人完全同意后受 Kiss | `text/ch09:54` 一带；md 原句 6 | 年龄与三条件逐字相符 | 相符 |
| V2 | 受 Kiss 一百年后母亲想要女儿，Isabelle 仪式出错、三人死亡 | `text/ch09:59` 起；md 原句 7 | 时间与人数相符（all three = 父母+Isabelle） | 相符 |
| V3 | Komal 对灯承认「不是为 Papa，是人生搞砸了」 | `text/ch09` 末段；md 原句 8 | 否定域正确（not because of Papa） | 相符 |
| V4 | 群聊里仍拒绝退选 | `text/ch09` 群聊；md 原句 9 | 相符 | 相符 |
| V5 | Mamma 消息（Rishi/segway）未进 md | `text/ch09` 章首 | 喜剧引子 | 提示（不修） |
| V6 | 小屋来历（Preeti 离婚后父母所买）未进 md | `text/ch09` 中段 | 背景 | 提示（不修） |
| V7 | Arabella 在群聊中的共同投资人身份与警告未展开 | `text/ch09` 群聊 | 细节 | 提示（不修） |

## 三、R4 逐块对应（9/9）

逐块核：原句 1 的「墨盒吸气」、原句 2 的棺材便利贴、原句 4 的「不是活物，是围巾」、原句 5 的「他们是来救我的」、原句 6 的受 Kiss 程序、原句 7 的三人死亡、原句 8 的自我更正、原句 9 的豪言与忘词，全部与中文理解/关键词/为什么对应。施事：Augustin 讲身世并踹门、Komal 恐慌并自白，无颠倒；「他们是来救我的」主语是孤儿院孩子，未被误写成 Komal。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；quote_long 0、keyword_bad 0、cjk_low 0、template 0、hole 0。

## 五、已核实为正确

- “all three of them died” 的三人指 John、Dulcina、Isabelle（前文原句 5–6 已交代），中文「他们三个」未误指成「三人以外的谁」。
- “not because of Papa” 译「不是因为 Papa」保留否定域，未被误读成「不是为了 Papa 参选」。
- “I became their son 五个词” 按 “and I became their son” 计 5 词，成立。
- “keep my insides on the inside” 译「把我的内脏留在体内」保留黑色玩笑，未弱化成「保住小命」。
