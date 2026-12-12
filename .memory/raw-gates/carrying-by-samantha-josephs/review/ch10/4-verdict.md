# ch10 判定表（R5）

- 覆盖：R1（8 条）→ R2（chapter.sh --json rc=0，8 块）→ R3 → R4（8/8 块）
- 逐字：8 块，片段 8，查无 0
- 形态：H1 `10. Chapter 10`；导航 5 项；8 块

## 阻断 / 提示

| # | 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|---|
| 1 | 原 md 完全未写 Enid 没带泳衣、戴训练胸罩、玛莎自认伪君子 | `ch10:170` "Enid didn’t even bring a bathing suit... total hypocrite..." | 继女身体焦虑是本章母职主题的一半，已补 block 5 | **阻断（已修）** |
| 2 | 「她咒骂一个自己并不信的上帝」 | `ch10:83` "She curses a cruel God" | 原文未说她不信，已删「自己并不信的」 | 提示（已修） |
| 3 | 「第一次在床上说真话」 | `ch10:230` "Put a baby in me." | 跨全书「第一次」未证，已改为「少有的、未经设计的真话」 | 提示（已修） |
| 4 | 失眠时间、Kayla/Kent 背景、Ted 支线未进块 | `ch10:21/29/74/128` | 背景/支线，不影响事件链 | 提示（不修） |
| 5 | block 1–8 的中文理解、关键词、为什么这样写 | 逐块对照 `ch10:29–276` | 引语、说话人、动作归属均对应 | 已核实为正确 |

## R4 逐块施事三问

| 块 | 谁做的 | 谁的/谁说的 | 结论 |
|---|---|---|---|
| 1 | 玛莎刷孕妇恐怖故事 | 内容是她选的 | 正确 |
| 2 | 玛莎从 Emma 手里接过 Grover | 孩子是 Kayla 的，抱孩子的是玛莎 | 正确 |
| 3 | 玛莎逗 Grover、嫉妒 Kayla | 她的身体「只产黏液和粪便」 | 正确 |
| 4 | Kayla 说怀孕轻松、想再要一个 | 话是 Kayla 说 | 正确 |
| 5（新） | Enid 没带泳衣、戴训练胸罩；玛莎自认伪君子 | 身体焦虑是 Enid 的，伪君子是玛莎自评 | 正确 |
| 6 | 玛莎说「Put a baby in me」；Leon 射精 | 话是玛莎说 | 正确 |
| 7 | 偏头痛发作；她看见多重交缠 | 疼痛是玛莎的 | 正确 |
| 8 | 玛莎站起、看见裙子泡在马桶 | 裙子是她的，落水因 Leon 慌乱 | 正确 |

## 已核实为正确

- `text/ch10:74` "Kayla, the assistant that Christine’s ex-husband, Kent, ran off with."：Kayla 是 Kent 的助理/现任，md 关系正确。
- `text/ch10:170` "She hasn’t had her period yet, but she wears a training bra."：Enid 未来月经但戴训练胸罩，md 正确。
- `text/ch10:230` "Put a baby in me."：说话人是玛莎。
- `text/ch10:275` "her once-pink sundress now soaked to a red, swimming in the toilet bowl."：裙子是她的，泡在马桶里。
