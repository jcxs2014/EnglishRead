# ch01 · T3 判定表

- 章：Chapter One（`ch01 chapter one.md`）
- R1：独立子代理，只读 `text/`，8 条，锚点 8/8。
- R2：`2-machine.json`；修复后 verdict=ok，7 块、11 片段、查无 0。
- 覆盖：全章 7 块逐块 R4＋R5；无未审块。

## R4 逐块对应

| 块 | 源文行 | 中文对应引语 | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 17 | ✓ 两种恐惧与代价 | ✓ Danny 是犯错者 | 通过 |
| 2 | 62 | ✓ 善意包装威胁 | ✓ Dominic 下令、Danny 记录 | 通过 |
| 3 | 77/81 | ✓ 回城、昨天、公寓 | ✓ Roman 报告 | 阻断→已修 |
| 4 | 89 | ✓ 松散监控与档案 | ✓ Dominic 监控 Sophia | 通过 |
| 5 | 110/122 | ✓ 礼貌带入＋消灭/管理 | ✓ Dominic 命令、Roman 主张消灭 | 阻断→已修 |
| 6 | 155 | ✓ 五年、照片与人脸识别 | ✓ Dominic 担心身份暴露 | 通过 |
| 7 | 179 | ✓ Viktor 短信与情报网 | ✓ Viktor 发、Dominic 判断 | 通过 |

## R5 判定表

| 断言 | 证据 | 结论 | 档位 |
|---|---|---|---|
| Roman 宣布 Sophia 昨天回城 | `:77` `Marco’s daughter is back in the city.`；`:81` `Yesterday. She’s at his apartment.` | 引发事件缺失；已补原句 3 | **阻断（已修）** |
| Dominic 命令“礼貌地”带入 | `:110` `“Bring her in. Politely.”` | 关键应对缺失；已并入原句 5 | **阻断（已修）** |
| 会议桌 12 座、仅 3 人 | `:13` 附近 `The conference table seats twelve. Only three chairs are occupied.` | 成立，场景信息未入块 | 提示 |
| 会议 35 分钟、Gregor 共事 11 年 | `:55` 附近 `thirty-five minutes`；`:57` 附近 `eleven years` | 成立，背景数据未入块 | 提示 |
| Viktor 现年 295 | `:185` 附近 `At two hundred and ninety-five` | 成立；精读块未展开年龄 | 已核实为正确 |

## 分组计数

- **逐字**：7/7 块，11 片段，MISS 0。
- **对应**：阻断 2（已修），提示 2。
- **形态**：H1/导航/子项/编号全过；7 块在本书分布内。
- **断言**：阻断 2（已修），提示 2，假红 0。

## 已核实为正确（防误修）

1. `:62` 的 `Add fifteen on top` 支持“五万之外再加一万五”的分析。
2. `:155` 的 `another five years` 与 `twenty years ago` 支持身份暴露时间线。
3. `:179` 的 `before I’ve made a single call` 支持 Viktor 情报网更活跃的判断。
