# 4-verdict.md · ch29《i ll win for you papa》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch29_chapter_29_komal.txt`｜受审：`ch29 i ll win for you papa.md`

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
| V1 | 她答应对手退选（此前在绿地） | `text/ch29` 开头；md 概括 | 相符 | 相符 |
| V2 | Papa 在工棚打磨书桌并说「我女儿当市长该有好桌子」 | `text/ch29` 原句 3；md 原句 3 | 相符 | 相符 |
| V3 | Papa 从德里移民、母亲怀孕时孤单 | `text/ch29` 原句 4；md 原句 4 | 移民来源与怀孕对象正确 | 相符 |
| V4 | 他说她是 visionary、会为村子带来改变 | `text/ch29` 原句 5；md 原句 5 | 评价方向正确 | 相符 |
| V5 | 她听见自己说「我会赢，为你赢」 | `text/ch29` 原句 6；md 原句 6 | 相符 | 相符 |

## 三、R4 逐块对应（6/6）

逐块核：原句 1 的「我哪里坏了要修」、原句 2 的「暴雨后像梦」、原句 3 的书桌、原句 4 的移民往事、原句 5 的「他保持原样，你会改变它」、原句 6 的「听见自己说」，全部与中文理解/关键词/为什么对应。施事：Papa 打磨书桌/讲往事，Komal 承诺赢，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “When your mother and I immigrated from Delhi” 译「当年你母亲和我从德里移民过来」，移民双方正确。
- “she was pregnant with Preeti” 译「怀着 Preeti 的时候」，怀孕对象是母亲、孩子是 Preeti，未错置。
- “He will keep Argleton the same, but you will change it” 译「他会让 Argleton 保持原样，而你会把它变得更好」，对比双方未反转。
- “I’ll win for you, Papa” 译「我会为你赢，Papa」，受益者是父亲，未误成「为我自己赢」。
