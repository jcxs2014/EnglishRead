# 4-verdict.md · ch54《the causeway to dusk court》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch54_chapter_54_komal.txt`｜受审：`ch54 the causeway to dusk court.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 6/6（段 6，查无 0） |
| 对应 | 6/6 |
| 形态 | 6 块（本章 3,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 6 条：相符 6 / 提示 1 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Augustin 挥手破幻，现出石堤与圆岛巨堡 | `text/ch54` 原句 1；md 原句 1 | 相符 | 相符 |
| V2 | 未受 Thrall 的人类禁止入庭 | `text/ch54` 原句 2；md 原句 2 | 禁令对象正确 | 相符 |
| V3 | Komal 拒绝搀扶、自己走上石堤 | `text/ch54` 原句 4 一带；md 原句 4 | 施事为她自己爬 | 相符 |
| V4 | 她说「如果他们杀了你俩，总得有人照顾 Hannah」 | `text/ch54` 原句 3；md 原句 3 | 相符 | 相符 |
| V5 | Hannah 在祭坛中央、血滴入沟槽 | `text/ch54` 原句 6；md 原句 6 | 相符 | 相符 |

## 三、R4 逐块对应（6/6）

逐块核：原句 1 的石堤长镜头、原句 2 的禁令通牒、原句 3 的「我要去」、原句 4 的「安全 vs 未来」、原句 5 的「更怕失去 Hannah」、原句 6 的祭坛画面，全部与中文理解/关键词/为什么对应。施事：Augustin 破幻/引路/搀扶被拒，Komal 自己走/硬撑，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “I ignore his outstretched hand and scramble up on my own” 译「我拒绝他伸出的手，自己爬上去」，施事是 Komal。
- “If they kill you both … someone needs to look after Hannah” 译「如果他们把你俩都杀了，总得有人照顾 Hannah」，预设与受益者正确。
- “he still can’t see a future for us” 译「他仍然看不到我们两个人的未来」，否定对象是 Augustin。
- “blood drips from a wound in her arm into the channels of the altar” 译「手臂伤口里的血一滴滴落进下方祭坛的沟槽」，方向与部位正确。
