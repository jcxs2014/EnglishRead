# R4/R5 判定表 · ch22 Last Rites

覆盖：R1 盲读 8 条 → R3 → R4 逐块 15/15。

## 施事三问（重点块）
- B1：钟没响（主语=bell 否定）✓；"a silence with a hole in it" ✓
- B2：法衣绽开/念珠勒进肉（主语=暴力/念珠）✓
- B3：脸上凝着判决（主语=look）✓
- B4："gladness is the coldest thing"——他=感受者 ✓
- B5：Bertrand 退下台阶（主语=Bertrand）✓
- B6："I sold them that word myself"——他=卖者 ✓
- B7：跪血冰读尸（主语=他）✓；"If I'd killed him, would I be on my knees"——反问主语=他 ✓
- B9：Reynaud 引九尼微（主语=神父）✓
- B10："like a parishioner late for Mass"——兽=迟到者 ✓；"Not one dog…Nobody's"——狗=否定全称 ✓
- B12：藏骨堂（主语=他=收藏者）✓
- B13：Anselme 最后提醒（主语=Anselme）✓
- B14："Fear with no shepherd…packs"——恐惧=无牧者成群者 ✓
- B15："It feels like a trap going shut"——他=被夹者（首次）✓

## 跨章/数字/第一次/连续性
- 题记 OCTOBER 1766 ✓；"four to the set, set twice" ✓
- **连续性核查（批8子代理发现）**：ch22 "Two nights past she crossed" vs ch23 "Three nights ago I crossed"——非缺陷。两章各从不同参考日回溯同一夜访：ch22=发现日晨（访问后第 2 夜）、ch23=次日（第 3 夜），天数各加一天、数学一致。取证：/usr/bin/grep -n "Two nights past" text/ch22_21_last_rites.txt → 行 162，exit 0；/usr/bin/grep -n "Three nights ago" text/ch23_22_no_brake.txt → 行 119，exit 0。**已核实为正确**。

## 断定
| 断言 | 证据 | 结论 | 档位 |
|---|---|---|---|
| R3 漏 1 | text/ch22 素读区间 | 章内自指 | 提示（不修） |

## 已核实为正确
- "Two nights past"（ch22）/ "Three nights ago"（ch23）：同一事件从相隔一天的参考日回溯，2/3 夜各正确——**非连续性缺陷**（取证命令与退出码见上）。
- B6 "dressed in a showman's certainty"：原文同句——他=卖者，方向一致。

结论：**阻断 0 / 提示 1 / 通过**。
