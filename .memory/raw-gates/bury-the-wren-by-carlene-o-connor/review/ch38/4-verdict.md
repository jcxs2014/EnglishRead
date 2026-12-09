# ch38（Chapter 36）判定表

覆盖声明：全章 R1→R4（7 块）。R1 复用生产期素读；md 于 R1 之后重读。

| 断言 | 证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 原句 1：药瓶摆到 Darragh 面前 | ch38:4 | 施事是 Lennon | 通过 |
| 原句 2：直问是否杀 Rory、Cormac 呛咖啡 | ch38:20 | 问者是 Lennon | 通过 |
| 原句 3：替 Rory 订货、Rory 付他钱 | ch38:35 | 金钱方向正确 | 通过 |
| 原句 4：肉店在见 Tadgh 后多久被偷 | ch38:60 | 时间关系正确 | 通过 |
| 原句 5：港务长确认约两周 | ch38:80 | 同一模式 | 通过 |
| 原句 6：Moira 要一万五欧戒指 | ch38:100 | 数字逐字、是珠宝商转述 | 通过 |
| 原句 7：Tadgh 是否故意拉警报 | ch38:120 | 明确是 What if | 通过 |

## 机器层
- `chapter.sh --json` rc=0；引语查无 0。
- `structure.py order` 0 缺陷。

## 已核实为正确
- 「一万五千欧」：原文 `at least fifteen thousand euro`，非审查估算。
- 「二十瓶一次、共三次」：原文 `Three times. Twenty vials a pop.`，导航数字正确。
- 「Darragh 说仅供研究」是嫌疑人说法；md 随后指出与“替 Rory 订购”并列时自相矛盾，未当事实。
