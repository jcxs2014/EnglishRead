# ch02 · T3 判定表

- 章：Chapter Two（`ch02 chapter two.md`）
- R1：独立子代理，只读 `text/`，8 条，锚点 8/8。
- R2：`2-machine.json`；修复后 verdict=ok，10 块、16 片段、查无 0。
- 覆盖：全章 10 块逐块 R4＋R5；无未审块。

## R4 逐块对应

| 块 | 源文行 | 中文对应引语 | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 29 | ✓ 咖啡杯→死亡日常化 | ✓ 父亲是动作主体 | 通过 |
| 2 | 59 | ✓ 搜查与血缘观察力 | ✓ 搜查者/ Sophia 分清 | 通过 |
| 3 | 107 | ✓ 密码本与指定解读者 | ✓ 父亲藏、Sophia 读 | 通过 |
| 4 | 122 | ✓ 敲门节奏与三小时 | ✓ 两名来客/Sophia | 通过 |
| 5 | 137 | ✓ 机会、忠诚与预留桌位 | ✓ Voronovs 给机会、父亲服从 | 通过 |
| 6 | 194 | ✓ 灰眼与胸骨牵引 | ✓ Dominic 的目光、Sophia 的感受 | 通过 |
| 7 | 236 | ✓ 财务关系与未结余额 | ✓ Marco 管理、Dominic 说明 | 通过 |
| 8 | 287 | ✓ 多年抵债与身体距离 | ✓ Sophia 计算、Dominic 控制空间 | 通过 |
| 9 | 311 | ✓ 陷阱下的主动欲望 | ✓ Sophia 自己想进入 | 通过 |
| 10 | 314/317/323 | ✓ 怀疑→提问→周一 | ✓ Sophia 问、Dominic 答 | 阻断→已修 |

## R5 判定表

| 断言 | 证据 | 结论 | 档位 |
|---|---|---|---|
| 章节转折只写“想进入机器”，未写实际接受 | `text/ch02_chapter_two.txt:317` `“When do I start?” I ask.`；`:323` `“Monday,” he says.` | 关键事件缺失；已补原句 10 | **阻断（已修）** |
| 父亲公寓有三道锁 | `:26` `Three locks in total.` | 属实，但未入块不影响本章论证 | 提示 |
| 开门前藏笔记本 | `:125` `I slide the notebook under the couch cushion before I open the door.` | 属实，过程性动作未入块 | 提示 |
| 密码是八岁所教 | `:107` `using a cipher he taught his eight-year-old daughter` | 成立 | 已核实为正确 |
| 敲门前三小时 | `:122` `for three hours` | 成立 | 已核实为正确 |
| Marco 留下 significant balance | `:236` `there was an outstanding balance. A significant one.` | 成立 | 已核实为正确 |

## 分组计数

- **逐字**：10/10 块，16 片段，MISS 0。
- **对应**：阻断 1（已修），提示 2。
- **形态**：H1/导航/子项/编号全过；10 块在本书建议 6–10 内。
- **断言**：阻断 1（已修），提示 2，假红 0。

## 已核实为正确（防误修）

1. `:107` 的 `eight-year-old daughter` 支持“八岁所教密码”。
2. `:122` 的 `three hours` 支持“三小时解题”。
3. `:236` 的 `outstanding balance. A significant one.` 支持“未结余额”。
4. `:311` 的 `this is exactly where I want to be` 支持原句 9 的主动欲望判断。
