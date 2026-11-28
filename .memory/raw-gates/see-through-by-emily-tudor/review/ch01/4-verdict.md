# ch01 R5 判定表（T3 深审 2026-11-28）

覆盖声明：R1 盲读素读（未接触 md 的子代理，8 条 suread 8/8）→ R2 机器层（2-machine.json exit=0）→ R3 三单（3-diff.md）→ R4 全 5 块逐块人判。

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 块4 分析"她鼠标一直悬停的那一个"依赖行 90 hover 句，该句未收录任何块 | text/ch01_chapter_1.txt:90 "I see her mouse start to hover over the first one on the list"；/usr/bin/grep -n "hover" ch01*.md → 仅词汇表例句 1 处（合法），分析层 0 | 分析讲引语外事实 | **阻断**（已修：改"随 her smile widens 的瞬间把决定权递回她手上"） |
| R1#6 校园凶杀案伏笔未引 | text/ch01:81 "a murder on campus where a student found the body" 在档；ch09/ch12 回收各有引语 | 非本章转折、后续有覆盖 | 提示（不修） |
| R1#5/#7/#8 未引（投屏/摄像师动机/身高） | 摄像师线 ch02 块5 有引语；余为细节 | 取舍 | 提示（不修） |
| 施事三问块1-3、5 | "Aubrey laughs to herself"/"I have to stop myself"/"She turns around"/"I blame her parents" 主宾与原文一致 | 对应成立 | 已核实为正确 |

## 已核实为正确
- 块1 "they'd be right"的 they=评论区网友——text/ch01:18/21 原文（comment section…think you're in love→they'd be right）。
- 块2 "I was gone"主语 Dean、破冰话题 a ghost——text/ch01:24 原文。
- 块3 "Few thousand."是 Aubrey 的答话（房间对话非电话）——text/ch01:42 原文；分析未涉及电话。
- 块5 "isn't in the cards…or ever"主语 Dean——text/ch01:138 原文。
- 词汇表 12 例句 T1 期逐字回源全命中；subconsciously 例句（行 90 原文）合法覆盖 hover 事实，词汇层无缺口。

修后复验：chapter.sh rc=0（查无 0）；gate 全书复跑见汇总行。
