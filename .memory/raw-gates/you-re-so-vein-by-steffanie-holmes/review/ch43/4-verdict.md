# 4-verdict.md · ch43《the di sangro siphon》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch43_chapter_43_augustin.txt`｜受审：`ch43 the di sangro siphon.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 6/6（段 6，查无 0） |
| 对应 | 6/6 |
| 形态 | 6 块（本章 3,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 7 条：相符 6 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Komal 提出退选，Augustin 也说自己退，最后交给命运 | `text/ch43` 原句 1–2；md 原句 1–2 | 双方争退的方向正确 | 相符 |
| V2 | 三人盟约「你、我、Hannah」 | `text/ch43` 原句 2；md 原句 2 | 三人称谓正确 | 相符 |
| V3 | 她走后三步遇袭，机器是 di Sangro Siphon | `text/ch43` 原句 5 与概括；md 原句 5 | 识别方向正确 | 相符 |
| V4 | 他用花瓣魔法确认 Komal 到家 | `text/ch43` 中段；md 概括 | 施事为 Augustin，未反转 | 相符 |
| V5 | Hannah 找到 Zen and Tonic 的 Enlightenment Elixir 碎瓶 | `text/ch43` 后段；md 概括 | 瓶名与店属正确 | 相符 |
| V6 | 他是 husker 的下一个目标 | `text/ch43` 原句 5；md 原句 5 | 相符 | 相符 |

## 三、R4 逐块对应（6/6）

逐块核：原句 1 的「我先退」、原句 2 的「Fate decides/三人」，原句 3 的「久违的太阳」、原句 4 的 Hannah 证据链、原句 5 的 Siphon 推断、原句 6 的「冷如坟墓」，全部与中文理解/关键词/为什么对应。施事：Augustin 争退/被袭/窥看/查瓶，Komal 提议/盟约，Hannah 坚持同行/找瓶，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “You, me and Hannah” 译「你、我，还有 Hannah」，三人关系与顺序正确。
- “a di Sangro Siphon” 译「di Sangro Siphon」，机器归属 di Sangro 家族，未误成「Dante 的机器」（书中是家族名）。
- “my attacker is the husker, and I’m their next victim” 译「袭击我的就是那个 husker，而我是他的下一个目标」，施事与受害者方向正确。
- “It makes me as cold as the grave” 译「让我冷得像坟墓一样」，吸血鬼双关保留。
