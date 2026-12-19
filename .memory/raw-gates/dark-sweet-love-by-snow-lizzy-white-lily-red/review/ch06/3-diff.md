# ch06 · R3 对账

R1：`1-suread.json`（独立子代理，只读 text，8 条；主会话复验锚点 8/8）

| R1 事实 | md 覆盖 | 结论 |
|---|---|---|
| 1 Damien 闯房脚关门要「谈」，Esme 叫他出去，他说她身上没有一寸没看过上百遍、还摸过舔过 | 原句 4（扩写至含对白）＋导航人物弧线 | 相符（已修） |
| 2 Esme 把衣柜里的槲寄生连同红蝴蝶结砸向 Damien | 原句 5 | 相符 |
| 3 Damien 否认与 Nathan 参与，从制服口袋取出另一枝同款槲寄生和同样卡片 | 原句 8（新增）＋导航 | 相符（已修） |
| 4 Damien 说 Nathan 昨天在墓碑前找到了 Ava | 导航「一句话概括」「一句话总结」 | 提示：已入导航，未单列块（15 块硬限满） |
| 5 Nathan 在处理，会留在一楼（primo piano）陪 Ava 盯着她，并警告她管不住嘴的后果 | 导航「一句话概括」「一句话总结」 | 提示：已入导航，未单列块 |
| 6 Gavin Murray 低声笑着解释：暴风雪加学校半空想讲鬼故事吓她，夜里响的是旧楼管道 | 导航「一句话概括」「一句话总结」 | 提示：已入导航，未单列块 |
| 7 Aiden 称她 Lady Dracula，扣下她掉落的水瓶当人质，要她做自己的朋友 | 导航「一句话概括」「一句话总结」＋「人物弧线」吸血鬼玩笑 | 提示：已入导航，未单列块 |
| 8 走廊尽头黑影几乎与墙融为一体，被看前拐角消失，只留急促脚步声 | 原句 15 | 相符 |

## 编造检查

未发现 md 有而原文无的情节、关系或数字。核对：`19 dicembre`、`Sei giorni al Natale`、`in cinque`、`capelli rosa`、`Lady Dracula`、`borraccia in ostaggio`、`solo Nathan e Ava` 均在 text 命中；新块原文逐字（含 `Fa un passo verso di me` 至 `lo stesso biglietto`、`tasca della divisa`、`fiocco identico`）。

## 提示（不修）及取舍

- 本章 15 块已达硬限（修前 14）。唯一空位给了 R1-3 的「第二枝槲寄生」（本章核心反转：顿时「两人都收到」），R1-1 用扩写原句 4 覆盖；R1-4/5（Nathan 找到 Ava）、R1-6（Murray 解释）、R1-7（Aiden 水瓶）三条情节已全部写进导航「一句话概括」「一句话总结」，不另立块。
- R1-1 的「Ho toccato, leccato e…」属引语截取；`…` 桥接跨段引文，chapter.sh 查无 0，无「引语偏长」。
- 人物弧线原句「Damien 从拿旧床事逞口舌之快」已对应 R1-1 的看过/摸过/舔过。

## 已修

- 漏 2 处（R1-1 扩写、R1-3 新增）：原句 4 由 29 词扩写/拼接为 67 词（`Damien è già dentro la stanza…` + `Io e te dobbiamo parlare` + `Esci subito!` + `È del tutto inutile… Ho toccato, leccato e…`）；新增原句 8（:116–131 的原段）并从旧 8–14 顺延为 9–15；导航「一句话概括」「一句话总结」补 Nathan/Ava、Murray 解释、Aiden 水瓶。
- 修后 `chapter.sh` rc=0：15 块、20 片段、查无 0、引语长度全部 ≤100；`gate.sh` rc=0。
