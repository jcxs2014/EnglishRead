# 4-verdict.md · ch21《coffinitis》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch21_chapter_21_komal.txt`｜受审：`ch21 coffinitis.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 6/6（段 6，查无 0） |
| 对应 | 6/6 |
| 形态 | 6 块（本书建议 7–12 下限附近；硬限 2–15） |
| 断言 | 共核 6 条：相符 6 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Dante 用 Midnight Murmur 传话，叫她别露声色 | `text/ch21` 开头；md 概括 | 相符 | 相符 |
| V2 | 警告：调查被盯、Conclave 派系、Kael 冲着 Augustin | `text/ch21` 中段；md 概括 | 方向相符 | 相符 |
| V3 | 提示 Look carefully at Lilac. She’s more than she seems. | `text/ch21` 原句 1；md 原句 1 | 五词句与内容相符 | 相符 |
| V4 | Augustin 对盔甲说话、披亮珠布片 | `text/ch21` 原句 2；md 原句 2 | 相符 | 相符 |
| V5 | 他把表白说成 coffinitis/误判，说「我没一句当真」 | `text/ch21` 原句 3–4；md 原句 3–4 | 相符 | 相符 |
| V6 | 她走到 Reginald 车旁才哭 | `text/ch21` 原句 6；md 原句 6 | 相符 | 相符 |

## 三、R4 逐块对应（6/6）

逐块核：原句 1 的「送礼—排除—指路」、原句 2 的给盔甲披布、原句 3 的公文体否认、原句 4 的「机器的眼睛/Or anything else」、原句 5 的心里喊话、原句 6 的「像木桩插进肋骨」，全部与中文理解/关键词/为什么对应。施事：Dante 传话/提示 Lilac、Augustin 对盔甲说话并否认、Komal 追问后落泪，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “She’s more than she seems” 译「她不止表面那样」，未提前泄露 Lilac 的具体身份。
- “the eyes of a machine – cold and clear, devoid of the warm fire” 译「一双机器的眼睛——冷、清，没有从前那团火」，三重形容均在。
- “Or anything else” 译「或者其他任何事」，三个词的范围扩大义保留（此前 T1 已把「五个词」修正为「三个词」）。
- “a stake between the ribs” 译「像一根木桩插进肋骨之间」，stake 的吸血鬼双关（木桩）保留。
