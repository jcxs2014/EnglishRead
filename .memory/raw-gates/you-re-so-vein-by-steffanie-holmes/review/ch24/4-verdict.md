# 4-verdict.md · ch24《honey in the chai》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch24_chapter_24_komal.txt`｜受审：`ch24 honey in the chai.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 7/7（段 7，查无 0） |
| 对应 | 7/7 |
| 形态 | 7 块（本书建议 7–12）；H1/导航/子项齐全 |
| 断言 | 共核 6 条：相符 6 / 提示 1 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Hannah 把 Komal 按在泥地咬伤，皮肤像水泥 | `text/ch24:1` 原句 1；md 原句 1 | 相符 | 相符 |
| V2 | 咬伤带来极乐，她任黑暗带走 | `text/ch24` 原句 2；md 原句 2 | 相符 | 相符 |
| V3 | 她在小屋醒来，闻到奶茶蜂蜜与金属味 | `text/ch24` 原句 3；md 原句 3 | 相符 | 相符 |
| V4 | Augustin 说 Hannah 只咬一小口、自己锉过她的牙 | `text/ch24` 原句 5；md 原句 5 | 相符 | 相符 |
| V5 | 章末揭示 Hannah 是 Dhampir | `text/ch24` 原句 7；md 原句 7 | 相符 | 相符 |

## 三、R4 逐块对应（7/7）

逐块核：原句 1 的「水泥皮肤/甜嘴全是暴力」、原句 2 的「听说极乐/没准备好」、原句 3 的「影子/关切滴落/金属味」、原句 4 的「巧克力芝士蛋糕」、原句 5 的「一小口/都怪我/锉牙」、原句 6 的「他怎么知道我的口味」、原句 7 的「她是 Dhampir」，全部与中文理解/关键词/为什么对应。施事：Hannah 咬人、Augustin 揽责并解释，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “a bit of a nibble” 译「咬了一小口」，轻重被故意调低的语气保留，未写成「咬伤」。
- “I used to file down her fangs” 译「我以前会锉她的牙」，施事是 Augustin，未误成 Hannah 自己锉。
- “honey … just the way I like it / how does he know” 译「正是我喜欢的样子/他怎么会知道」，两个方向（他懂我/我该防他）均在。
- “She is Dhampir” 译「她是 Dhampir」，新名词未翻译成「半吸血鬼」，保留章末的陌生感。
