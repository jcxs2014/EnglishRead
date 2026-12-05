# 4-verdict.md · ch41《angeline the dhampir hunter》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch41_chapter_41_komal.txt`｜受审：`ch41 angeline the dhampir hunter.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 7/7（段 7，查无 0） |
| 对应 | 7/7 |
| 形态 | 7 块（本书建议 7–12）；H1/导航/子项齐全 |
| 断言 | 共核 7 条：相符 7 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Augustin 用血与藤蔓在她屋外布安保 | `text/ch41` 原句 1；md 原句 1 | 施事为 Augustin，未反转 | 相符 |
| V2 | 他说她的礼物给了他希望 | `text/ch41` 原句 2；md 原句 2 | 相符 | 相符 |
| V3 | Irene 断言不存在能伤 Upyr 的毒 | `text/ch41` 中段；md 概括 | 相符 | 相符 |
| V4 | Angeline 是 Dhampir，由修女与囚禁 Upyr 所生 | `text/ch41` 原句 5；md 原句 5 | 身世两侧正确 | 相符 |
| V5 | Irene 认输却主张这同样证明 Dhampir 是威胁 | `text/ch41` 后段；md 概括 | 认输与反对并存 | 相符 |

## 三、R4 逐块对应（7/7）

逐块核：原句 1 的血藤、原句 2 的「你给了我希望」、原句 3 的「早就是他」、原句 4 的「你招危险像我招选票」、原句 5 的 Angeline 身世、原句 6 的「Dhampir 不是必须杀掉的怪物」、原句 7 的「一定有办法修好」，全部与中文理解/关键词/为什么对应。施事：Augustin 布防/吻她/同行，Irene 否认/翻记载/认输，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “born from a human nun … and an imprisoned Upyr” 译「由一位人类修女……和一名被囚禁的 Upyr 所生」，父母双方正确。
- “I shall declare her to have passed my challenge” 译「承认 Komal 赢了她的挑战」在概括中方向正确，授予方是 Irene。
- “So this means that Dhampir aren’t terrifying monsters who must be killed at birth” 是 Komal 看完记载后的判断（下一句是她的心声），md 未误归给 Irene。
- “the only one stronger than me is my mother, and we can’t ask her” 译「唯一比我更强的是我母亲，而我们没法问她」，母亲已故的语义保留。
