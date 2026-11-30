# R4/R5 判定表 · ch22

覆盖：R1 盲读 8 条 → R3 → R4 逐块 15/15。

## 施事三问（每块）
- B1：主语=Claire 定计划；受事=Hamilton；归属/说话人=Claire=策划者；结论=正确。
- B2：主语=Claire 观察 Hamilton；受事=安保室；归属/说话人=Claire=观察者；结论=正确。
- B3：主语=Claire 下药；受事=Hamilton；归属/说话人=Claire=行动者；结论=正确。
- B4：主语=Claire 利用 Hamilton 孤独；受事=Hamilton；归属/说话人=Claire=利用者；结论=正确。
- B5：主语=Claire 取 PID 后悔；受事=Hamilton；归属/说话人=Claire=行动者；结论=正确。
- B6：主语=系统给 override 对话框；受事=Claire；归属/说话人=系统=授权者；结论=正确。
- B7：主语=Claire 打开处决数据库；受事=档案；归属/说话人=Claire=检索者；结论=正确。
- B8：主语=Claire 确认中央库；受事=各 compound；归属/说话人=Claire=判断者；结论=正确。
- B9：主语=Claire 找到父亲记录；受事=父亲；归属/说话人=Claire=发现者；结论=正确。
- B10：主语=Claire 确认录像证据；受事=父亲；归属/说话人=Claire=判断者；结论=正确。
- B11：主语=Julius 说 Starlings 全灭；受事=父亲；归属/说话人=Julius=威胁者；结论=正确。
- B12：主语=Julius 以蚂蚁威胁；受事=父亲；归属/说话人=Julius=施威胁者；结论=正确。
- B13：主语=Claire 明白 Julius 非旧识；受事=父亲；归属/说话人=Claire=判断者；结论=正确。
- B14：主语=父亲求 Julius 留女儿；受事=女儿；归属/说话人=父亲=保护者；结论=正确。
- B15：主语=Claire 见银液理解收割；受事=父亲；归属/说话人=Claire=理解者；结论=正确。

## 跨章 / 数字 / 第一次 / 唯一
- 数：字 → /。

## 断定
| 断言 | 证据（text:行 + 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| F1/F5/F6/F7 未入块 | text/ch22_22_claire.txt:20/167/170/194；原文：“On Friday night, I waited until it was late before I put my plan into motion. Over the last few weeks, I’d carefully observed Major Hamilton’s movements while I was in the house. I knew he’d moved into the security room on the main floor full-time, because he never went home. The security room had screens that showed a live feed of all the cameras, which he watched periodically, along with a small single cot that’d clearly been shoved into a corner at the last minute. Otherwise, he lived out of a large suitcase.” | 补 B2/B8/B9/B12 | 阻断 |
| F4 原只到 sites are compounds，漏 central database | text/ch22_22_claire.txt:161；原文：“This goes back decades, I realized with horror. And the ‘sites’ are the compounds. This is a central database with executions from all the compounds, not just the Delta. That’s why there are so many.” | 已补全库覆盖 | 阻断 |
| B4 理解含块外 out cold | text/ch22_22_claire.txt:101 末句；原文：“I picked up the PID and spared Hamilton a backward glance, regretting what I’d done. I’d given him a triple dose of what’d been recommended to me. I hoped it wouldn’t do any lasting damage, but it was hard to be sure. All I knew was that I needed him out cold.” | 已删 | 阻断 |
| B6 why 含块外 Hamilton they do shit like that | text/ch18_18_claire.txt:50；原文：““My money’s on the Order hacking into it,” he said with a sigh. “They do shit like that. Just to disrupt things. Cause chaos and uncertainty, even in little ways. That’s the problem with them: they’re not a straightforward enemy. They hide in the shadows and use espionage most of the time instead of coming right out and attacking.”” | 已改析对话框本身 | 阻断 |
| B7 why 含块外 goes back decades | 原引语未选该句；原文：“text/ch22_22_claire.txt:158 The files themselves were labeled with the date, the location, and what seemed to be the surname of the deceased; I passed over a video titled 10.10.2091, Site 11, Mason.” | 已改引语内 all compounds | 阻断 |
| B10 原引语拼接且中文越界讲孩子/碾碎 | text/ch22_22_claire.txt:214 后文；原文：“text/ch22_22_claire.txt:212 Each and every one. You’re the last left alive.” For the first time, my father paled, and my heart hurt as despair seeped into the cracks of his furious façade.” | 已缩为蚂蚁/抽纸/反驳三句 | 阻断 |
| B13 原文结尾缺右引号 | text/ch22_22_claire.txt:212；原文：“Julius smiled coldly. “Ah, yes, about that. We’ve discovered your little underground network—Starlings, I believe you call them?—and have eliminated them. Each and every one. You’re the last left alive.”” | 已补齐 | 阻断 |
| B1 动机块删除以让出 15 块配额 | R1 核心节点优先 | R1 核心节点已覆盖，保留 15 块限额 | 提示：不修 |

## 已核实为正确
- B8 日期地点：`21.08.2084, Site 2, Ainsley` 原文“text/ch22_22_claire.txt:167”。
- B9 十五年：`for fifteen years` 原文“text/ch22_22_claire.txt:170”。

结论：**逐字 15/15 / 对应 15/15 / 形态 15/15 / 断言（阻断 7 · 提示 1 · 假红 0 · 跳过 0）**。

已核实为正确
