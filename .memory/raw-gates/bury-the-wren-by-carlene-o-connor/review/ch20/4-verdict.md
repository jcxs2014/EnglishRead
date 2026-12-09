# ch20（Chapter 18）判定表

覆盖声明：全章 R1→R4（8 块）。R1 复用生产期素读；md 于 R1 之后重读。

| 断言 | 证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 原句 1：电力恢复、雪夜步行 | ch20:4 | 场景正确 | 通过 |
| 原句 2：Tadgh 说餐馆财务困难 | ch20:20 | 是转述，来源 Tadgh | 通过 |
| 原句 3：停卖龙虾、顾客回避 | ch20:30 | 两个原因都不混主语 | 通过 |
| 原句 4：Darragh 怪 Wren Boys 偷钱 | ch20:45 | 说话人是 Darragh | 通过 |
| 原句 5：Moira 说 Paul 追问 Rory | ch20:60 | 是 Moira 的说法 | 通过 |
| 原句 6：Barb 定性为蓄意袭击 | ch20:70 | 说话人是 Barb | 通过 |
| 原句 7：三十年经验反驳意外 | ch20:75 | 判断依据正确 | 通过 |
| 原句 8：铲雪车下来 Dimpna 与 Sheila | ch20:90 | 两人身份正确，Sheila 醉态属实 | 通过 |

## 机器层
- `chapter.sh --json` rc=0；引语查无 0。
- `structure.py order` 0 缺陷。

## 已核实为正确
- 「一万欧」：原文 `Nearly ten thousand euro in cash had been stolen.`，md 写“一万欧/近一万”，未夸大。
- 「Barb 承认退休后说话自由」：原文有她对退休身份的坦然，md 归给她，不是 Cormac 的评语。
- 「Dimpna 与 Sheila 坐铲雪车抵达」：原文明确两人从 plow 上下来（ch20 结尾）。
