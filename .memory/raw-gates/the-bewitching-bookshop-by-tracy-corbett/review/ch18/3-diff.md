# ch18 R3 对账（R1 素读 ↔ md）

R1：`1-suread.json`（8 条 facts，锚点 8/8 命中，text 27,768 字符）。
R2：`2-machine.json`（verdict=ok，13 块；本轮移 1 块、补 1 块后 14 块，rc=0）。

## 漏（素读有、md 无）
| R1 fact | 原 md | 处置 |
|---|---|---|
| 6 Evander 拿镇规小册子解释「诅咒是最严重违规」 | 完全未进块；导航只写「坦白全是巫师+修书店」 | **阻断（已修）**：补入新块7（`town rules... cursing someone is as bad as it gets`） |
| 3 Theo 闩门、说「不是押你去码头，是来帮你修书店」 | 块4/5 之间未引；导航写「来修书店」 | 提示（导航覆盖） |

## 编（md 有、原文无）
无。

## 错（两边都有但不一致）
| 位置 | 问题 | 处置 |
|---|---|---|
| 块序 | 原块6（Bella「We all voted」）在原文中位于 powers/rules 之前（text pos 4343 vs 7153） | **阻断（已修）**：把 vote 块移到块3 之后；`structure.py order` 现为 0 章缺陷 |

## 结论
R3 阻断 2（镇规解释漏引 + vote 块块序，已修）；提示 1（Theo 闩门/修书店句未引）；事实/数字/施受 0 错。
