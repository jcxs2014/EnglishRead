# ch16 判定表（R5）

- 覆盖：R1（7 条）→ R2（chapter.sh --json rc=0，6 块）→ R3 → R4（6/6 块）
- 逐字：6 块，片段 6，查无 0
- 形态：H1 `16. Chapter 16`；导航 5 项；6 块
- 块序：原报「原句 2 在原文里位于原句 1 之前」，已交换并复跑归零。

## 阻断 / 提示

| # | 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|---|
| 1 | 原 md 无「电话结果→摔茶杯→Leon 欢呼」这一转折 | `ch16:67` "She drops the teacup..."；`ch16:69` "I’m going to be a daddy!" | 本章结果揭示缺失，已补 block 4 | **阻断（已修）** |
| 2 | 块序倒置：false-positive 段在前、第二次验孕在后 | `ch16:15` vs `ch16:18` | 已交换 block 1/2 | **阻断（已修）** |
| 3 | 抽血、Leon 请假未进块 | `ch16:11/18` | 场景/行动细节 | 提示（不修） |
| 4 | block 1–6 的中文理解、关键词、为什么这样写 | 逐块对照 `ch16:15–160` | 引语、说话人、动作归属均对应 | 已核实为正确 |

## R4 逐块施事三问

| 块 | 谁做的 | 谁的/谁说的 | 结论 |
|---|---|---|---|
| 1 | Roger 解释假阳性可能 | 话是 Roger 说 | 正确 |
| 2 | 玛莎做第二次验孕；Enid 准备上学 | 验孕的是玛莎 | 正确 |
| 3 | 玛莎为 Leon 心碎，怕他失望 | 情绪是玛莎的 | 正确 |
| 4（新） | 玛莎摔杯；Leon 站起欢呼 | 摔杯是玛莎，欢呼是 Leon | 正确 |
| 5 | Roger 指认卵巢/子宫；玛莎重复「my uterus」 | 话是 Roger 说，重复是玛莎 | 正确 |
| 6 | Leon 说「our baby」；玛莎晕倒 | 话是 Leon 说 | 正确 |

## 已核实为正确

- `text/ch16:15` "False positives on at-home tests are rare..."：解释假阳性的是 Roger。
- `text/ch16:18` "Martha took a second at-home pregnancy test"：第二次验孕是玛莎做的。
- `text/ch16:67` "She drops the teacup."：摔杯的是玛莎。
- `text/ch16:69` "I’m going to be a daddy!"：喊话的是 Leon。
