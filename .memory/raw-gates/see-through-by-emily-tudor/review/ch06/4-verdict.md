# ch06 R5 判定表（T3 深审 2026-11-28）

覆盖声明：R1 盲读素读（8 条 suread 8/8）→ R2 机器层 exit=0 → R3 三单 → R4 补块后全 10 块逐块人判。

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 事业动摇转折（"Maybe my parents are right"）未收录，导航/分析层悬空引用 | text/ch06_chapter_6.txt:96 在档；修前 /usr/bin/grep -c "Maybe my parents are right" ch06*.md → 0 | 转折级缺失 | **阻断**（已修：补块，插为原句 6） |
| "Listen."第二次声音未引 | text/ch06:48 在档 | Stay. 已代表场景 | 提示（不修） |
| 医生诊断细节未引 | text/ch06:87 在档 | 块8 girlfriend 线覆盖病房场景 | 取舍（不修） |
| 施事三问全 10 块 | 见 3-diff.md | 对应成立 | 已核实为正确 |

## 已核实为正确
- 块1 "I officially found something…can't be explained"主语 Dean——text/ch06:24 原文。
- 块2 "I swear I switched it off"——text/ch06:30 原文；"Stay."非 Dean 自语（whip around 确认无人）。
- 块4 "He was barely breathing"指 Dean——text/ch06:78 原文（Aubrey 视角半场）。
- 块8 "Girl friend."拆词归 Dean——text/ch06:156 原文。
- 词汇表 11 例句 T1 期逐字回源全命中。

修后复验：chapter.sh rc=0（10 块，查无 0）。
