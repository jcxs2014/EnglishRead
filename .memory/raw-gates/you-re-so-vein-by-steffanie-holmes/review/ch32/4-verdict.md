# 4-verdict.md · ch32《plums》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch32_chapter_32_augustin.txt`｜受审：`ch32 plums.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 4/4（段 4，含短引语人工 grep） |
| 对应 | 4/4 |
| 形态 | 4 块（微章，硬限 2–15；四句各一块） |
| 断言 | 共核 4 条：相符 2 / 提示 0 / 阻断 2（已修） / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 全章四句：大写 WHY / 小写 Why / She tastes like plums. / I want to do it again. | `text/ch32` 四段；md 原句 1–4 | 四句全部覆盖 | 相符 |
| V2 | 「I want to do it again.」共六个词 | `text/ch32` 末句；md 原句 4 | 六词相符 | 相符 |
| V3 | 小写重复句与大写首句内容相同 | `text/ch32` 第二段 | 已补入原句 2 | **阻断（已修）** |
| V4 | 「She tastes like plums.」为独立一段 | `text/ch32` 第三段 | 已补入原句 3 | **阻断（已修）** |

## 三、R4 逐块对应（4/4）

逐块核：原句 1 的全大写惊问、原句 2 的小写重问、原句 3 的李子味觉、原句 4 的「还想再来」，四块与四段一一对应；中文理解/关键词/为什么均在本块引语内，无施事问题（全为第一人称内心）。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- 原文确为四段：WHY DID I DO THAT? / Why did I do that? / She tastes like plums. / I want to do it again.，补块顺序与原文一致。
- 小写句不是新内容，而是同一问句的重复；md 原句 2 未把它误写成另一件事。
- 「She tastes like plums.」主语是她、味觉对象是李子，中文未反转成「他尝起来像李子」。
- 「I want to do it again.」的 it 不点名，中文「再来一次」同样不点名，未擅自补成「再吻她」。
