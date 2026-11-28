# ch08 R5 判定表（T3 深审 2026-11-28）

覆盖声明：R1 盲读素读（8 条 suread 8/8）→ R2 机器层 exit=0 → R3 三单 → R4 全 12 块逐块人判。

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| R3 漏：Shane 交往时长 six months 未引 | text/ch08_chapter_8.txt:72 "only been dating for, like, six months" 在档 | 时长事实未采，非转折 | 提示（不修） |
| 块5"生日派对几天后"方向复核 | text/ch08:66 "a few days before that" 在档——通牒确在派对几天后 | md 正确 | 已核实为正确 |
| 施事三问全 12 块 | Maven/Aubrey/Dean/Shane 分工见 3-diff.md | 对应成立 | 已核实为正确 |

## 已核实为正确（防误修护栏）
- 块5 "就在 Dean 生日派对几天后"——T3 审查中曾被误改"前后"，已回滚；后续任何人不得以"读着不对"改动，除非给出 text/ch08:66 反证。
- 块7 "a reminder of his favorite person"是 Dean 收礼物时的原话——text/ch08:78 在档。
- 块9 "There were twenty minutes between me and my brother"——text/ch08:102 原文。
- 块10 "My water goes from scalding to freezing as soon as I speak"——text/ch08:218 原文。
- 块12 "I'll make pancakes for us tomorrow morning"——text/ch08:254 原文。
- 词汇表 13 例句 T1 期逐字回源全命中。

修后复验：chapter.sh rc=0。
