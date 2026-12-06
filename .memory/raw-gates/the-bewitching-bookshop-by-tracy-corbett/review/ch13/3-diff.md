# ch13 R3 对账（R1 素读 ↔ md）

R1：`1-suread.json`（8 条 facts，锚点 8/8 命中，text 25,305 字符）。
R2：`2-machine.json`（verdict=ok，13 块；本轮移动 1 块、补 1 块后 14 块，rc=0）。

## 漏（素读有、md 无）
| R1 fact | 原 md | 处置 |
|---|---|---|
| 8 Remy 情绪外泄→书飞离书架→Seb 伸手定住→Flossie 看见 | 完全未进块；结尾只引 Hudson 大笑 | **阻断（已修）**：补入新块13（`a book flew off the shelf`），置于大笑之前（text 顺序） |
| 5 Isla 保证拆烛台、Hudson 只说 Thank you | 块7 只引 Thank you；烛台承诺未引 | 提示（上下文已在分析层） |
| 6 Hudson 重复「你这周不用付钱」「I'm not making myself clear」 | 块10 只引第一次与 hiatus；重复句未引 | 提示（核心已覆盖） |

## 编（md 有、原文无）
无。

## 错（两边都有但不一致）
| 位置 | 问题 | 处置 |
|---|---|---|
| 块序 | 原块5（Hudson 电话）在原文中位于块2–4（Isla 身世问答）之前 | **阻断（已修）**：把电话块移到块1 之后；`structure.py order` 不再报 ch13 |

## 结论
R3 阻断 2（飞书/Flossie 漏引 + 电话块块序，已修）；提示 2（烛台承诺/重复句未引）；事实/数字/施受 0 错。
