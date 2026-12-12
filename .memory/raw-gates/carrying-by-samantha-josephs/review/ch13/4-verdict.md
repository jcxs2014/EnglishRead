# ch13 判定表（R5）

- 覆盖：R1（8 条）→ R2（chapter.sh --json rc=0，8 块）→ R3 → R4（8/8 块）
- 逐字：8 块，片段 8，查无 0
- 形态：H1 `13. Chapter 13`；导航 5 项；8 块
- 块序：`structure order` 因引语展平后非唯一命中未判；人工按原文行号核对，块 1–8 顺序正确（15→48→57→87→114→165→180→213）。

## 阻断 / 提示

| # | 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|---|
| 1 | 原 md 无 Room A 的十把椅子/五个人/白墙场景 | `ch13:114` "Room A looks like how she imagines an AA meeting is set up..." | 本章标题场景缺失，已补 block 5 | **阻断（已修）** |
| 2 | 开车/候诊室/Angie 取罐未进块 | `ch13:12/24/147` | 到达前与仪式来源的背景 | 提示（不修） |
| 3 | block 1–8 的中文理解、关键词、为什么这样写 | 逐块对照 `ch13:15–219` | 引语、说话人、动作归属均对应 | 已核实为正确 |

## R4 逐块施事三问

| 块 | 谁做的 | 谁的/谁说的 | 结论 |
|---|---|---|---|
| 1 | 玛莎半夜到仓库，按门铃 | 地点来自 TikToker | 正确 |
| 2 | Bruce 露疤，说「another trans person」 | 话是 Bruce 说 | 正确 |
| 3 | 玛莎追问怎么看出；Bruce 答「cis women」 | 问句是玛莎，回答是 Bruce | 正确 |
| 4 | 玛莎说症状；Bruce 猜「汽油」 | 症状是玛莎的，猜测是 Bruce | 正确 |
| 5（新） | Room A 五个人停下看她 | 看她的人是五个成员 | 正确 |
| 6 | 玛莎看腐鸡干呕 | 腐鸡是 Angie 带来的 | 正确 |
| 7 | Bruce 递鸡腿说「你已经病了」 | 话是 Bruce 说 | 正确 |
| 8 | 偏头痛发作；Bruce 接住她 | 接住她的是 Bruce | 正确 |

## 已核实为正确

- `text/ch13:75` "She giggles, not from being so swept off of her feet, but from pure incredulity."：她确实笑了，md 的「giggle」有原文。
- `text/ch13:114` "ten chairs in a circle... Five people sit"：十把椅子、五个人，md 数字正确。
- `text/ch13:147` "Rescued tonight’s cuisine from the back of a Vons."：食材来源是 Vons 后面，说话人是 Angie。
- `text/ch13:213` "Strong arms wrap around her"：接住她的是 Bruce，不是 Leon。
