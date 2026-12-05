# 4-verdict.md · ch31《two can play this game》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch31_chapter_31_komal.txt`｜受审：`ch31 two can play this game.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 9/9（段 9，查无 0；原句 2 含 `…`，逐段独立取证命中） |
| 对应 | 9/9 |
| 形态 | 9 块（本书建议 8–14）；H1/导航/子项齐全 |
| 断言 | 共核 7 条：相符 5 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Mamma 讲 Komal 七岁办「最受宠孩子」选举 | `text/ch31` 原句 5；md 原句 5 | 年龄与事件相符 | 相符 |
| V2 | Komal 桌下摸腿，他绷紧/跳起撞翻桌椅 | `text/ch31` 原句 6；md 原句 6 | 施事为她主动，未反转 | 相符 |
| V3 | 她借闯入者推村务应用、举手机 | `text/ch31` 原句 7；md 原句 7 | 相符 | 相符 |
| V4 | 两人在桌布下接吻，他先抽身回台上拆方案 | `text/ch31` 原句 8–9；md 原句 8–9 | 先伸手/先抽身方向正确 | 相符 |
| V5 | 章末她承认「正在爱上对手」 | `text/ch31` 末段；md 原句 9 与概括 | 相符 | 相符 |

## 三、R4 逐块对应（9/9）

逐块核：原句 1 的「反派起源」、原句 2 的亲友/吸血鬼阵仗、原句 3 的磨剑声、原句 4 的两个 How 自问、原句 5 的七岁选举、原句 6 的桌下触碰、原句 7 的纸质系统/手机、原句 8 的「必然之吻」、原句 9 的「第一次面对真实可能」，全部与中文理解/关键词/为什么对应。施事：Mamma 揭短、Komal 桌下主动、Augustin 跳起/吻后先抽身，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “when Komal was seven years old” 译「Komal 七岁时」，年龄未写错。
- “I slowly slide my hand over Augustin’s thigh” 译「慢慢把手挪到 Augustin 的大腿上」，施事是 Komal，未反转成 Augustin。
- “He’s soft at first … then reckless” 译「他起初很轻……随后变得不管不顾」，先柔后烈的顺序正确。
- “That I’m falling for my rival” 译「自己正在爱上这个对手」，rival 的身份保留，未写成「爱上他」。
