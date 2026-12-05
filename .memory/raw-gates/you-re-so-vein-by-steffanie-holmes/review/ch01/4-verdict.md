# 4-verdict.md · ch01《squeaky chairs at the council meeting》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch01_chapter_1_komal.txt`｜受审：`ch01 squeaky chairs at the council meeting.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 6/6（段 6，查无 0） |
| 对应 | 6/6 |
| 形态 | 6 块（本章 2,000 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 6 条：相符 6 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 商铺从下周一起四周内白天关门 | `text/ch01` 原句 4；md 原句 4 | 四周/周一起均相符 | 相符 |
| V2 | 表决通过，Komal 说「这事没完」 | `text/ch01` 末段；md 概括 | 相符 | 相符 |
| V3 | 掷出的球被盆栽卷住 | `text/ch01` 原句 6；md 原句 6 | 施事为盆栽主动接球，与叙述一致 | 相符 |
| V4 | Augustin 眼里有火光/黑瞳心 | `text/ch01` 原句 5；md 原句 5 | 相符 | 相符 |

## 三、R4 逐块对应（6/6）

逐块核：原句 1 的两个绰号、原句 2 的 desi law、原句 3 的「父亲本该是市长」、原句 4 的官腔通告、原句 5 的「我正看着你的眼睛」、原句 6 的盆栽接球，全部与中文理解/关键词/为什么对应。施事：Komal 挑衅/掷球、Augustin 主持/表决，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “for the next four weeks, starting Monday” 译「从周一起的四周内」，起止时间与原文一致。
- “the plant slams into the ball” 译「植物猛地撞向球」，主动方是植物，未误写成「球砸中植物」。
- “Madam MacGyver” 保留原文绰号，未意译成「万能修理工」。
- “Papa’s supposed to be our mayor” 译「爸爸本该是我们的市长」，supposed to 的「应然」语气保留。
