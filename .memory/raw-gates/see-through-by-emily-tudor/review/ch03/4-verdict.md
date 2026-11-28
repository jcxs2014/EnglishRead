# ch03 R5 判定表（T3 深审 2026-11-28）

覆盖声明：R1 盲读素读（8 条 suread 8/8）→ R2 机器层 exit=0 → R3 三单 → R4 全 10 块逐块人判。

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 块8 中文理解与分析"商定周四调查时"——Thursday 对话（行 232）未收录，引语只有 "good to go for then" | text/ch03_chapter_3.txt:232 "Does Thursday work for you?" 在档；/usr/bin/grep -c "Thursday" ch03*.md → 0（修后） | 分析讲引语外事实 | **阻断**（已修：改"敲定调查日期时"） |
| 块6 分析"研究过她的每一个'最爱'"复数推论——引语内仅 "It's her favorite color—pink" | "your favorite cake"在 text/ch03:175（未收录） | 推论超引语 | **提示**（已修：改"连她最爱的颜色都记得"） |
| R3 漏：行 262 Dean"他会骄傲"+退学原因对话未引 | "He's the whole reason I decided to drop out"（text/ch03:262）在档；退学原因 ch18 块2 有引语覆盖 | 本章 Adrian 台词未采，情感线由块7 延续 | 提示（不修） |
| R3 漏：合影环节（行 190-193）/香槟未引 | 香槟由词汇表 champagne 例句（行 175 原句）覆盖 | 取舍 | 提示（不修） |
| 施事三问块1-10 | Dean 刷频道/Cooper 揭底/Dean 说漏/Dean 偷看评论区/Dean 说 proud/Dean 视角 Shane——主宾与原文一致 | 对应成立 | 已核实为正确 |

## 已核实为正确
- 块2 "the scrub cap she got you"是 Cooper 对 Dean 说——text/ch03:69 原文；帽子系 Aubrey 送（"she got you"）。
- 块3 "the boyfriend you despised"——text/ch03:87 Cooper 台词；"Even the mention of him has my blood boiling"主语 Dean——:90。
- 块5 "There are hundreds of them talking about the two of us"——text/ch03:147 原文；评论主体是视频观众。
- 块7 "looking at me behind it"——text/ch03:199 原文；"她哭"="You're going to make me cry"（她自述）+:208 "wipes a tear"（引语外，分析未引）。
- 块9 "One day, he was here, and the next day, he wasn't"——text/ch03:295 原文；Shane 消失叙述归 Dean 视角。
- 词汇表 10 例句 T1 期逐字回源全命中（gorgeous 例句含弯引号原文形）。

修后复验：chapter.sh rc=0（查无 0）。
