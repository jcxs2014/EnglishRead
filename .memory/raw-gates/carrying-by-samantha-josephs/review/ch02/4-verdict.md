# ch02 判定表（R5）

- 覆盖：R1（8 条）→ R2（chapter.sh --json rc=0，8 块）→ R3 → R4（8/8 块）
- 逐字：8 块，片段 8，查无 0
- 形态：H1 `02. Chapter 2`；导航 5 项；块数 8（本书中位 5，动作密集章，补块后偏离已记）

## 阻断 / 提示

| # | 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|---|
| 1 | 原 md 完全未写「车库摔倒 / 工具箱 / 车库门升起」这条近失手线 | `ch02:66` "Martha yelps, her ankle twisting. She falls forward..."；`ch02:69` "her husband’s toolbox on the floor"；`ch02:73` "The garage door roars to life." | 关键动作缺失，已新增 block 5 | **阻断（已修）** |
| 2 | Find My 定位倒计时未进任何块 | `ch02:51` "his handsome picture on Find My races dangerously towards her own blue dot" | 新 block 5 只承担「车库门升起」的时间压力，未写 Find My | 提示（不修，避免 9 块） |
| 3 | 塞垃圾袋、盖厨房垃圾的细节未逐字展开 | `ch02:81` "She shoves the garbage bag into the big black can..." | 新 block 5 引语止于车库门升起，分析未展开塞袋动作 | 提示（不修，动作链已完整） |

## R4 逐块施事三问

| 块 | 谁做的 | 谁的/谁说的 | 结论 |
|---|---|---|---|
| 1 | 玛莎修牛肝 | 她的裙子、她的手 | 正确 |
| 2 | 玛莎看牛肝「作品」 | 她六岁的记忆 | 正确 |
| 3 | 玛莎调猪血、点血 | 她拒绝食用色素 | 正确 |
| 4 | 玛莎的血沾到裙子 | 裙子是她的 thrifted Cavalli | 正确 |
| 5（新） | 玛莎被工具箱绊倒、扶起工具箱；车库门升起 | 工具箱是 Leon 的 | 正确 |
| 6 | 玛莎留门缝、倒地、拉裙 | 她让 Leon 看见 | 正确 |
| 7 | Leon 坐下抱她、说「My baby」 | 「My baby」是 Leon 说；不确定指她还是下水道里的东西 | 正确 |
| 8 | 玛莎淋浴、冲血；报警器停；她笑 | 成功者是玛莎 | 正确 |

## 已核实为正确

- `text/ch02:129` "At eleven, she might vaguely understand what’s happening."：Enid 十一岁，R1 与 md 一致。
- `text/ch02:112` "he reopens his eyes and flushes the bloody mess."：冲马桶的是 Leon，不是玛莎。
- `text/ch02:114` "He lowers himself to the floor and puts his arm around her."：抱住她的是 Leon。
- `text/ch02:141` "Martha grins—success."：最后的 success 是玛莎的自我评价。
