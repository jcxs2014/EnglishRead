# ch09 判定表（R5）

- 覆盖：R1（8 条）→ R2（chapter.sh --json rc=0，7 块）→ R3 → R4（7/7 块）
- 逐字：7 块，片段 7，查无 0
- 形态：H1 `09. Chapter 9`；导航 5 项；7 块

## 阻断 / 提示

| # | 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|---|
| 1 | 「上一章她看恩迪用的是同一面镜子」 | `ch08:21` 后视镜 | 相对章号，已改为 `ch08` | 提示（已修） |
| 2 | 「another wife 在前一章出现过」 | `ch08:66` "another wife die in a car crash" | 相对章号，已改为 `ch08` | 提示（已修） |
| 3 | 「借健康问题推迟再孕」只在摘要层，无块展开 | `ch09:51` "I don’t know how soon I’ll be ready to try again." | 关键转折只在导航/一句话概括，block 4 未收 | 提示（不修，7 块已足） |
| 4 | 医院、Xanax 回忆来源、CRP/Sumatriptan 未展开 | `ch09:17/33/93` | 背景/诊断细节 | 提示（不修） |
| 5 | block 1–7 的中文理解、关键词、为什么这样写 | 逐块对照 `ch09:24–151` | 引语、说话人、动作归属均对应 | 已核实为正确 |

## R4 逐块施事三问

| 块 | 谁做的 | 谁的/谁说的 | 结论 |
|---|---|---|---|
| 1 | Leon 建议她别开车、叫 Uber | 建议是 Leon 给 | 正确 |
| 2 | Leon 闭眼见家人尸体；前妻死后吃抗焦虑药 | 恐惧/病史是 Leon | 正确 |
| 3 | 玛莎想象「Imaginary Fertile Woman」 | 假想敌是她的 | 正确 |
| 4 | 玛莎承认想要孩子、曾自我绝育 | 绝育是她自己的决定 | 正确 |
| 5 | 医生问她 HRT 多久；她答二十年 | 问句是医生，回答是玛莎 | 正确 |
| 6 | 医生用「parent」称呼她，又说「we women」 | 话是医生说的 | 正确 |
| 7 | 玛莎看医生额头细纹、要药、算钱 | 钱是 Leon 的 | 正确 |

## 已核实为正确

- `text/ch09:33` "his wife had been in a crash... She was dead before he even arrived"：前妻死于车祸，md 正确。
- `text/ch09:69` "When she sterilized herself long ago"：绝育是玛莎自己的决定，不是别人造成的。
- `text/ch09:141` "You’re a parent, a wife."：医生说 parent，随后又说 we women，md 的顺序正确。
- `text/ch09:150` "Thank God it’s Leon’s money."：两千美元是 Leon 的钱。
