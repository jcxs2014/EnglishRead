# 4-verdict.md · ch61《dante di sangro》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch61_chapter_61_the_killer.txt`｜受审：`ch61 dante di sangro.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 4/4（段 4，含短引语人工 grep；「Dante di Sangro.」三词） |
| 对应 | 4/4 |
| 形态 | 4 块（短章，硬限 2–15） |
| 断言 | 共核 4 条：相符 4 / 提示 0 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 他退到人群边缘，自评做事彻底 | `text/ch61` 原句 1；md 原句 1 | 相符 | 相符 |
| V2 | 因 Augustin 有女儿、真爱 Komal 而暂不杀 | `text/ch61` 原句 2；md 原句 2 | 两个理由与「暂时」均正确 | 相符 |
| V3 | Kael 同门将涌来、Dulcina 笔记本被找到 | `text/ch61` 中段；md 概括 | 相符 | 相符 |
| V4 | 下一个目标 Dante di Sangro | `text/ch61` 原句 4；md 原句 4 | 目标正确 | 相符 |

## 三、R4 逐块对应（4/4）

逐块核：原句 1 的 slink/最新受害者、原句 2 的「暂时不杀」、原句 3 的「拼图式调查」、原句 4 的单独人名，全部与中文理解/关键词/为什么对应；全章第一人称反派，无施事混淆。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “I won’t be killing him. For now, at least.” 译「我就不杀他了。至少暂时不。」「暂时」未丢。
- “his love for Komal is real” 译「他对 Komal 的爱是真的」，判断对象是 Augustin。
- “The others in his order will flock to Argleton” 的 his order 指 Kael 的同门，不是 Augustin 的。
- “Dante di Sangro.” 是下一个目标，不是已被杀；中文未加「已死」。
