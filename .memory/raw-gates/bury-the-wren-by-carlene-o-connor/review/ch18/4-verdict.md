# ch18（Chapter 16）判定表

覆盖声明：全章 R1→R4（10 块）。R1 复用生产期素读；md 于 R1 之后重读。

| 断言 | 证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 原句 1：站在情敌家、死者躺卧室 | ch18:4 | 感受归属 Cormac | 通过 |
| 原句 2：三鹪鹩两尸、凶手是否慢慢来 | ch18:20 | 是 Cormac 的推测 | 通过 |
| 原句 3：二十四小时、圣诞节当天 | ch18:30 | 技术推断，有据 | 通过 |
| 原句 4：Cormac 正式受命、Barb 复出 | ch18:40 | 人事归属正确 | 通过 |
| 原句 5：溜冰路面、断电、Darragh 可能被困 | ch18:50 | 条件句，非事实 | 通过 |
| 原句 6：Darragh 否认去过 cottage | ch18:70 | 说话人是 Darragh | 通过 |
| 原句 7：最后一票、金额高、镇子补齐 | ch18:85 | 金额与“假设”分开 | 通过 |
| 原句 8：Rory 要上大学、挡不住见面 | ch18:95 | 是 Darragh 的辩解 | 通过 |
| 原句 9：Cormac 想看反应、要求保密 | ch18:105 | 目的明确 | 通过 |
| 原句 10：拍下物品、因 Darragh 紧张 | ch18:115 | 施事是 Cormac | 通过 |

## 机器层
- `chapter.sh --json` rc=0；引语查无 0。
- `structure.py order` 0 缺陷。

## 已核实为正确
- 「三倍多」：原文前文 `The triple increase definitely got his attention.`，不是审查估算。
- 「Darragh 说 Rory 与 Dervla 常见面」：原文只说 `if they wanted to see each other, I couldn’t have stopped him`，md 用“可能见面”，没有写成恋情确认。
- 「拍照片是因紧张」：原文 `It was Darragh’s nervousness that prompted him to do it.`，归因正确。
