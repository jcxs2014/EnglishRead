# ch08 · R3 对账

R1：`1-suread.json`（独立子代理，只读 text，8 条；主会话复验锚点 8/8）

| R1 事实 | md 覆盖 | 结论 |
|---|---|---|
| 1 Damien 背着父亲作曲，被 Neil 撞见；Neil 抢走稿纸当面扔进了壁炉火里 | 原句 3（新增） | 相符（已修） |
| 2 Logan 说他们仍被困住（暴风雪尚未过去） | 导航「雪困学校… 12 月 21 日」；无专属块 | 提示：背景，导航已言明 |
| 3 Sophia 说 Neil Monroe 想让她和他们一起过 Capodanno | 原句 6（新增） | 相符（已修） |
| 4 Aiden 在客厅炫耀橄榄球奖杯时把手放到 Esme 腰侧；Damien 咬牙嫉妒 | 原句 9 | 相符 |
| 5 Esme 拒绝转瓶游戏说要回房间；被 Sophia 用「Emma」挑衅后改口同意 | 原句 11（新增）＋原句 12（新增） | 相符（已修） |
| 6 Sophia 逼近叫错名，Damien 挡到两个女孩之间说「她叫 Esme」，称有问题的是自己 | 原句 12（新增） | 相符（已修） |
| 7 Aiden 提议改玩别的游戏；最终选捉迷藏，Sophia 立刻赞成 | 原句 13（新增） | 相符（已修） |
| 8 捉迷藏前 Damien 贴耳说一定会找到她，还早知道要索什么惩罚 | 原句 14 | 相符 |

## 编造检查

未发现 md 有而原文无的情节、关系或数字。核对：`21 dicembre`、`Quattro giorni al Natale`、`fiamme del camino`、`Capodanno`、`Emma`、`mi metto tra le due`、`Vada per nascondino`、`penitenza esigerò da te` 均在 text 命中。

## 提示（不修）及取舍

- 原 10 块 → 新增 5 块 = 15 块，已到硬限（本章 3,183 词，建议 6–10 块，超建议只提示）。原 10 块保留，5 个名额全给原块未覆盖、且构成本章转场的五幕：烧稿（R1-1）、Capodanno 邀约（R1-3）、Emma 挑衅（R1-5）、挡身报真名（R1-6）、改玩捉迷藏（R1-7）。
- R1-2「仍被困」是处境交代，已由导航「雪困学校… 12 月 21 日」与开篇宿醉处境承接，不另起块。
- 新块引语按原文句界截／接，跨段处用 `…` 桥接；`chapter.sh` 查无 0、无长度 ⚠️。

## 已修

- 原句 3（新，插旧 2 后）：`Sono stato così ingenuo… il camino sotto i miei occhi.… Quel giorno ha bruciato…`（:46–49）
- 原句 6（新，插旧 4 后）：`«Voleva che passassi il Capodanno con voi»…`（:136–140）
- 原句 11（新，插旧 8 后）：`«No. Io non ho nessuna intenzione di giocare»… «… Emma?»`（:424–430）
- 原句 12（新）：`Il mio corpo si muove… mi metto tra le due. … «Si chiama Esme…» … «Va bene… giochiamo»`（:433–449）
- 原句 13（新）：`«… è meglio trovare un altro gioco». … «Nascondino?». … «Vada per nascondino»…`（:460–494）
- 旧 3–10 顺延：新 4–5=旧 3–4；新 7–10=旧 5–8；新 14–15=旧 9–10（保持原文序）。
- 导航「一句话概括」「一句话总结」补烧稿、Capodanno、Emma 挑衅、挡身报真名、改玩捉迷藏；「情感弧线位置」「人物弧线」同步。
- 修后 `chapter.sh` rc=0（15 块、20 片段、查无 0、引语全部 ≤100 词）；`gate.sh` rc=0。
