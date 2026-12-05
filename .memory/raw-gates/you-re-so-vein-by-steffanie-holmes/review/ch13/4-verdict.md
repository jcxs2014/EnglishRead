# 4-verdict.md · ch13《he could be the killer》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch13_chapter_13_komal.txt`｜受审：`ch13 he could be the killer.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 6/6（段 6，查无 0） |
| 对应 | 6/6 |
| 形态 | 6 块（本书建议 7–12 下限附近；硬限 2–15） |
| 断言 | 共核 6 条：相符 6 / 提示 0 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Danny 无人想念、Patrick 是修窗匠、Alyra 受社区爱戴 | `text/ch13:1` 一带；md 原句 1 | 三人轻重与身份相符 | 相符 |
| V2 | Dusk Court 魔法需要血祭，越难的咒要越多血 | `text/ch13` 原句 2；md 原句 2 | 相符 | 相符 |
| V3 | 最强魔法集中在少数（多为男性）宫廷领袖手里 | `text/ch13` 原句 3；md 原句 3 | 相符 | 相符 |
| V4 | Augustin 随父母夜里消失、其父与祭司团不和 | `text/ch13` 原句 4；md 原句 4 | 相符 | 相符 |
| V5 | Komal 列四条理由辩护，最后仍承认他可能是凶手 | `text/ch13` 原句 5–6；md 原句 5–6 | 转折方向相符 | 相符 |

## 三、R4 逐块对应（6/6）

逐块核：原句 1 的三名死者、原句 2 的血祭规矩、原句 3 的「in practice」权力集中、原句 4 的「夜里消失/祭司团」、原句 5 的「能想象他取缔园丁、不能想象他吸人」、原句 6 的「不能总把人往最好处想」，全部与中文理解/关键词/为什么对应。施事：Lilac 讲规矩、Komal 辩护、Beth 追问、Mina 串证据，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “that git Danny” 译「那个混账 Danny」，贬义保留；未误写成「可怜的 Danny」。
- “Alyra was beloved” 译「Alyra 是人人喜爱的」，与 Danny/Patrick 的轻描淡写形成对照，符合原文分寸。
- “mostly male court leaders” 译「大多是男性的宫廷领袖」，未把「mostly」删成「全是」。
- “I can’t picture him husking anyone” 译「我没法想象他去把人吸干」，否定域正确，未误写成「我能想象」。
