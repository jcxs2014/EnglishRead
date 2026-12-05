# 4-verdict.md · ch05《komal enters the mayoral race》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch05_chapter_5_komal.txt`｜受审：`ch05 komal enters the mayoral race.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 6/6（段 6，查无 0；原句 5 含 `…`，逐段独立取证命中） |
| 对应 | 6/6 |
| 形态 | 6 块（本章 2,900 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 6 条：相符 6 / 提示 1 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 父亲邀 Augustin 把简历放进征婚那叠 | `text/ch05` 原句 4；md 原句 4 | 相符 | 相符 |
| V2 | Komal 喂他咖喱，他仍咽下并称赞 | `text/ch05` 原句 3；md 原句 3 | 施事为 Komal 喂、Augustin 咽，未反转 | 相符 |
| V3 | 她宣布参选，父亲要做竞选经理 | `text/ch05` 后段；md 概括 | 相符 | 相符 |
| V4 | 报道：RAF 驾驶直升机、五年前因父亲生病回乡 | `text/ch05` 原句 6；md 原句 6 | 年数与经历相符 | 相符 |
| V5 | Shera 二十二年老主顾未进 md | `text/ch05` 开头 | 配角细节 | 提示（不修） |

## 三、R4 逐块对应（6/6）

逐块核：原句 1 的「完美脑袋」、原句 2 的「抢走父亲职位」、原句 3 的「目光在父亲与我之间」、原句 4 的「她会开直升机/把简历放进来」、原句 5 的「病床上替我操盘」、原句 6 的报道导语，全部与中文理解/关键词/为什么对应。施事：Komal 摔袋/喂咖喱/宣布参选，父亲邀请/振作，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “she flies helicopters” 译「她会开直升机」，是父亲夸女儿，不是 Komal 自夸。
- “five years ago … returned home because her father was ill” 译「五年前因父亲生病回乡」，时间与原因一致。
- “daughter of Chirag Ahuja” 译「Chirag Ahuja 之女」，亲属关系正确。
- “a pilot, not a politician” 的中文转述保留 Durant 的贬义评价。
