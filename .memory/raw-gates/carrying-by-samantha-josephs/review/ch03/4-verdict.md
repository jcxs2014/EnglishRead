# ch03 判定表（R5）

- 覆盖：R1（8 条）→ R2（chapter.sh --json rc=0）→ R3 → R4（4/4 块）
- 逐字：4 块，片段 4，查无 0
- 形态：H1 `03. Chapter 3`；导航 5 项；4 块

## 阻断 / 提示

| # | 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|---|
| 1 | 「Roger 就是上一章莱昂提过的医生」 | `ch02:120` "Let’s get you to the doctor, to Roger." | 事实正确，但用相对章号；已改为 `ch02` | 提示（已修） |
| 2 | 「莱昂用它保护女儿」 | `ch03:44` "I told her you were dealing with a ‘girl problem.’" | 「保护」是推断，已改为「替女儿遮住」 | 提示（已修） |
| 3 | 斯堪的纳维亚被子、豆腐饭、烧鸡、Dr. Reeder 未进块 | `ch03:14/31/44/63` | 均为生活细节或过渡信息，不影响事件链 | 提示（不修） |
| 4 | block 1–4 的中文理解、关键词、为什么这样写 | 逐块对照 `ch03:17–93` | 引语、说话人、动作归属均对应 | 已核实为正确 |

## R4 逐块施事三问

| 块 | 谁做的 | 谁的/谁说的 | 结论 |
|---|---|---|---|
| 1 | 玛莎看电视、对 Leon 换表情 | 她的「悲伤」是演的 | 正确 |
| 2 | Leon 说「girl problem」；玛莎憋笑、补一句 | 「girl problem」是 Leon 说 | 正确 |
| 3 | 玛莎认定自己不能怀孕、配得上安慰 | 她的悲痛是真的 | 正确 |
| 4 | 玛莎亲 Leon、擦酱、舔手指；Leon 说再试 | 「try again」是 Leon 说 | 正确 |

## 已核实为正确

- `text/ch03:38` "Leon never cooks."：md 写他「无能」有原文支撑。
- `text/ch03:44` "I told her you were dealing with a ‘girl problem.’"：说话人是 Leon。
- `text/ch03:89` "Leon is comforting her for something real—she can’t get pregnant. That part is true."：不能怀孕是玛莎的真实处境，不是编造。
- `text/ch03:92` "He whispers, “You should ask Roger how long before we can try again.”"：提议再试的是 Leon。
