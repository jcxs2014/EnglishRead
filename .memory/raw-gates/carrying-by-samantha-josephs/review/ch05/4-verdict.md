# ch05 判定表（R5）

- 覆盖：R1（7 条）→ R2（chapter.sh --json rc=0，6 块）→ R3 → R4（6/6 块）
- 逐字：6 块，片段 6，查无 0
- 形态：H1 `05. Chapter 5`；导航 5 项；块数 6
- 块序：`structure.py order` 原报「原句 2 在原文里位于原句 1 之前」，已交换并复跑归零。

## 阻断 / 提示

| # | 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|---|
| 1 | 块序倒置：block 2「看别的女人」在原文中先于 block 1 | `ch05:35` "When Martha looks at other women..."；`ch05:38` "But Martha must serve fiercely..." | 已交换 block 1/2 | **阻断（已修）** |
| 2 | 上车/书包、Christine 邀约、长椅场景未进块 | `ch05:17/52/56/65` | 场景/社交细节，不影响事件链 | 提示（不修） |
| 3 | block 6 的引语不含 Enid 的两次追问，分析却提到 | `ch05:92` "What wasn’t right though? Did you do something wrong?"；`ch05:104` honesty 句 | 分析主点是 honesty 反讽，追问只作上下文；未改 | 提示（不修） |
| 4 | block 1–6 的中文理解、关键词、为什么这样写 | 逐块对照 `ch05:35–105` | 引语、说话人、动作归属均对应 | 已核实为正确 |

## R4 逐块施事三问

| 块 | 谁做的 | 谁的/谁说的 | 结论 |
|---|---|---|---|
| 1 | 玛莎看别的女人、替她们开医美处方 | 她自己的脸/身体也是作品 | 正确 |
| 2 | 玛莎维持外貌；男人回头看她 | 身体是她的「作品」 | 正确 |
| 3 | 玛莎观察 Enid、想给她儿童份 | 纯素冰淇淋是玛莎的选择 | 正确 |
| 4 | 玛莎为自己身材自豪，也为 Enid 心疼 | 「choice」是玛莎的选择 | 正确 |
| 5 | 玛莎告诉 Enid 自己流产 | 话是玛莎说 | 正确 |
| 6 | 玛莎说永远诚实、爱她、放手在她腿上 | 话是玛莎说；「woman to woman」是她的自我评价 | 正确 |

## 已核实为正确

- `text/ch05:86` "She considers her body to be her life’s greatest work... carving a gorgeous woman from the marble of a boy."：md 的「作品/雕刻」解读有原文。
- `text/ch05:56` "Martha was only going to have a kids’ scoop of vegan ice cream"：md 写纯素/儿童份准确。
- `text/ch05:89` "Yesterday, I had a miscarriage"：流产是玛莎对 Enid 说的谎，md 归因正确。
- `text/ch05:104` "Martha has gotten so good at this charade that she feels absolutely no guilt"：无愧疚是原文直述，不是分析者推断。
