# 4-verdict.md · ch50《confessions in the dark》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch50_chapter_50_komal.txt`｜受审：`ch50 confessions in the dark.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 14/14（段 16，查无 0） |
| 对应 | 14/14 |
| 形态 | 14 块（本书建议 10–15）；H1/导航/子项齐全 |
| 断言 | 共核 8 条：相符 8 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 她不能生育：夜间救援后流产，宫颈纤维化手术致输卵管粘连，再流产 | `text/ch50` 原句 9；md 原句 9 | 病因链与次数正确 | 相符 |
| V2 | Sam 说她拖累他、让另一个军官 Katy 怀孕 | `text/ch50` 原句 10；md 原句 10 | 两人关系与第三者姓名正确 | 相符 |
| V3 | Augustin 说想当父亲、想收养孤儿 | `text/ch50` 原句 11；md 原句 11 | 相符 | 相符 |
| V4 | 他说她是太阳、此前世界是灰的 | `text/ch50` 原句 12；md 原句 12 | 比喻方向正确 | 相符 |
| V5 | 章末吹灭火花、只剩一线金光 | `text/ch50` 原句 14；md 原句 14 | 相符 | 相符 |

## 三、R4 逐块对应（14/14）

逐块核：原句 1 的「英勇后肾上腺素退去」、原句 2 的火焰花、原句 3 的救生索之吻、原句 4 的「只留给我的目光」、原句 5 的 Dhampir 法与孩子、原句 6 的「我不能生育」、原句 7 的「把痛倒进我这里」、原句 8 的「想飞」、原句 9 的血与流产、原句 10 的 Sam/Katy、原句 11 的想当父亲、原句 12 的「配得上」、原句 13 的「高贵还是愚蠢」、原句 14 的吹灭火花，全部与中文理解/关键词/为什么对应。施事：Komal 坦白/靠近，Augustin 制光/停手，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “I can’t have children” 译「我不能生育」，是第一人称自述，未误成 Augustin 的判断。
- “He got another girl pregnant. A pretty officer, Katy.” 译「他让另一个女孩怀了孕，一个漂亮军官，Katy」，施事是 Sam，第三者是 Katy。
- “before you, my world was grey” 译「遇见她之前，他的世界是灰的」，时间对照正确。
- “until the husker is caught and the laws change” 译「在 husker 落网、律法改变之前」，两个条件均保留。
