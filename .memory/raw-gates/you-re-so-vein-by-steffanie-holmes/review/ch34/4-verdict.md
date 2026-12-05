# 4-verdict.md · ch34《a crown of antlers》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch34_chapter_34_augustin.txt`｜受审：`ch34 a crown of antlers.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 9/9（段 9，查无 0） |
| 对应 | 9/9 |
| 形态 | 9 块（本书建议 8–14）；H1/导航/子项齐全 |
| 断言 | 共核 7 条：相符 7 / 提示 0 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Hannah 用花楸/苔藓/夜花编鹿角王冠 | `text/ch34` 原句 2；md 原句 2 | 材料与形态相符 | 相符 |
| V2 | Herne the Hunter 是鹿角混血被弃的传说 | `text/ch34` 原句 3；md 原句 3 | 身世要点相符 | 相符 |
| V3 | Komal 否认两人可能、但坚称他不是凶手 | `text/ch34` 原句 7；md 原句 7 | 两件事并存，未合并 | 相符 |
| V4 | Lilac 看见 Dante 浑身血从 Durant 卧室窗爬出 | `text/ch34` 原句 8；md 原句 8 | 施事与地点正确 | 相符 |
| V5 | 他起疑：Hannah 可能只是顶罪 | `text/ch34` 原句 9；md 原句 9 | 可能性的方向正确 | 相符 |

## 三、R4 逐块对应（9/9）

逐块核：原句 1 的青蛙王子、原句 2 的王冠、原句 3 的 Herne、原句 4 的「换一张皮」、原句 5 的「没有游乐场/只有她一个」、原句 6 的电梯门开、原句 7 的「克星/不是凶手」、原句 8 的「浑身是血」、原句 9 的三个「如果」，全部与中文理解/关键词/为什么对应。施事：Hannah 编王冠、Komal 否认/辩护、Lilac 传话，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “the cursed child of a vampire and a werewolf” 译「吸血鬼和狼人生下的受诅咒的孩子」，混血双方正确。
- “she saw Dante … covered in blood” 的证人是 Lilac，不是 Komal；中文「Lilac 看见」未误归。
- “the bane of my existence” 译「我的克星」，关系性质保留，未弱化成「讨厌的人」。
- “Hannah hadn’t killed my parents … Dante killed them all” 的两个假设方向未互换。
