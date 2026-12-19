# ch07 · R3 对账

R1：`1-suread.json`（独立子代理，只读 text，8 条；主会话复验锚点 8/8）

| R1 事实 | md 覆盖 | 结论 |
|---|---|---|
| 1 Nathan 认识 Ava Clark 超过八年，却从没勇气说自己爱她 | 导航「青梅竹马（八年暗恋）」「八年来没能说出口的那句话」＋原句 14 的 `da otto anni` | 提示：已入导航，未单列块（15 块硬限已满） |
| 2 说他们从去年圣诞起就没再见面 | 原句 15 `dopo il Natale scorso ci siamo allontanati`；导航「去年圣诞」 | 提示：句面是「疏远」，未直引 `Abbiamo smesso di vederci dal Natale scorso` |
| 3 在窗台发现纸条，系着红蝴蝶结和一片槲寄生叶 | 原句 2（新增） | 相符（已修） |
| 4 他告诉 Damien：怕 Ava 正「垮掉」 | 原句 5（新增） | 相符（已修） |
| 5 看见 Ava 坐在舞台上双腿悬空、头靠 Jamie 肩；Jamie 暗恋她许久 | 原句 7（新增） | 相符（已修） |
| 6 Ava 说感觉有人在看，见影子去追没追到，只在地上发现这只打火机 | 原句 13（新增） | 相符（已修） |
| 7 Ava 说那是 Scott Tavez，就是 Nathan 先前看见和 Jamie 在一起的男生 | 原句 13（新增） | 相符（已修） |
| 8 Nathan 不肯走，明确说要留在这里陪她 | 导航「坚持与她并肩，甚至表态要住进她的房间」 | 提示：已入导航，未单列块 |

## 编造检查

未发现 md 有而原文无的情节、关系或数字。核对：`20 dicembre`、`Cinque giorni al Natale`、`otto anni`（2 次）、`S.T.`、`davanzale`、`seduta sul palco`、`Abbiamo smesso di vederci`、`Resto qui con te` 均在 text 命中。

## 提示（不修）及取舍

- 本章 11→15 块，已到硬限（本章 3,654 词，建议 7–11 块，硬限 2–15）。4 个名额全给了原块没有、且是叙事关键的四场：窗台纸条（R1-3）、向 Damien 说「Ava 要垮」（R1-4）、舞台靠肩（R1-5）、追影得打火机＋Scott（R1-6/7）。
- R1-1/2/8 三条已各在导航（八年的暗恋、去年圣诞的疏远、表态留下住她房间）与相邻块（`da otto anni`、`dopo il Natale scorso ci siamo allontanati`）有落点，不另起块。
- `…` 桥接只在原句 13 用了一次（省 `Le mie sopracciglia…` 一句，59 词）；`chapter.sh` 查无 0、无长度 ⚠️。

## 已修

- 新增原句 2（:94–100 窗台纸条）、5（:172–178 他告诉 Damien「Ava 要垮」）、7（:244–250 舞台靠肩）、13（:529–541 追影＋打火机＋Scott）。
- 旧 2–11 顺延并保持原文顺序：新 1=旧 1；新 3–4=旧 2–3；新 6=旧 4；新 8–12=旧 5–9；新 14–15=旧 10–11。
- 导航「一句话概括」「一句话总结」补窗台、Damien 面前的话、舞台靠肩、追影拾得打火机与 Scott 指认。
- 修后 `chapter.sh` rc=0：15 块、16 片段、查无 0、引语全部 ≤100 词；`gate.sh` rc=0。
