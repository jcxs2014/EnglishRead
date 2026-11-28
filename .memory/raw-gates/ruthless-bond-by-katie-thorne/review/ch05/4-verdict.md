# ch05 · T3 判定表

- 章：Chapter Five（`ch05 chapter five.md`）
- R1：独立子代理，只读 `text/`，8 条，锚点 8/8。
- R2：`2-machine.json`；修复后 verdict=ok，7 块、11 片段、查无 0。
- 覆盖：全章 7 块逐块 R4＋R5；无未审块。

## R4 逐块对应

| 块 | 源文行 | 中文对应引语 | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 17 | ✓ 楼层与气味 | ✓ Dominic 感知 | 通过 |
| 2 | 35 | ✓ 正确问题与狼的冲动 | ✓ Gregor 转述、Dominic 反应 | 通过 |
| 3 | 62 | ✓ Roman 的世纪最蠢指控 | ✓ Roman 说、Dominic 被指责 | 通过 |
| 4 | 68/71/74 | ✓ asset/feds/Katya | ✓ Dominic/Roman 对话 | 阻断→已修 |
| 5 | 132/134 | ✓ 借口、三英尺、不是意外 | ✓ Dominic 主动擦碰 | 阻断→已修 |
| 6 | 137 | ✓ Sophia 的身体反应 | ✓ Sophia 反应、Dominic 观察 | 阻断→已修 |
| 7 | 155/163 | ✓ 自我命令与 lie | ✓ Dominic 自我说服 | 通过 |

## R5 判定表

| 断言 | 证据 | 结论 | 档位 |
|---|---|---|---|
| asset/feds/Katya 对话缺失 | `:68` `“She’s an asset,” I say.`；`:71` `hands it to the feds`；`:74` `Katya’s on her` | 关键权力对话缺失；已补块 | **阻断（已修）** |
| 擦碰行动与“不是意外”缺失 | `:132` `my hand brushed her arm`；`:134` `It wasn’t an accident.` | 转折动作缺失；已补块 | **阻断（已修）** |
| 原反应块写“双方意志之外” | `:134` `It wasn’t an accident. My body is incapable of being near her and not reaching for her.` | 错把 Dominic 的主动越界也说成意志外；已改 | **阻断（已修）** |
| 财务问题必须呈给 alpha | `:41` 附近 `go through the alpha’s desk` | 成立，控制细节未入块 | 提示 |
| Lex 报告 Cicero 帮派 | `:85` 附近 `A crew out of Cicero` | 成立，支线铺垫未入块 | 提示 |
| 擦碰时距桌三英尺 | `:132` `within three feet of her desk` | 成立 | 已核实为正确 |

## 分组计数

- **逐字**：7/7 块，11 片段，MISS 0。
- **对应**：阻断 3（已修），提示 2。
- **形态**：H1/导航/子项/编号全过；7 块在本书分布内。
- **断言**：阻断 3（已修），提示 2，假红 0。

## 已核实为正确（防误修）

1. `:62` 的 `single dumbest thing...in a century` 支持 Roman 的夸张指控。
2. `:132` 的 `within three feet` 支持精确距离。
3. `:155/:163` 的 `breaks me` / `tell myself that lie` 支持结尾自我欺骗。
