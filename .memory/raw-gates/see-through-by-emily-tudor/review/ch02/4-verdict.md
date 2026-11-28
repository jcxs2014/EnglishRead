# ch02 R5 判定表（T3 深审 2026-11-28）

覆盖声明：R1 盲读素读（8 条 suread 8/8）→ R2 机器层 exit=0 → R3 三单 → R4 全 9 块逐块人判。

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 块3 分析"死者家属身份走进同一空间"+提示"唯一一次被允许进入"依赖行 60，未收录 | text/ch02_chapter_2.txt:60 "The only time my parents actually let me into that part of our house was when he died"；/usr/bin/grep -c "only time my parents" ch02*.md → 0 | 分析/提示讲引语外事实 | **阻断**（已修：分析删半句、提示锚"never allowed down there"） |
| 块4 分析"铺垫'两天没开口'"——引语为当天，"两天"在行 69 未收录 | text/ch02:69 "For those two days, I barely got out of bed" 在档；块4 引语 "the day after Adrian died…barely spoke two words" | 时间错位 | **阻断**（已修：改"几乎说不出话"） |
| 导航人物弧线"两年不戳破" | /usr/bin/grep -c "two years" text/ch02*.txt → 0；Adrian 死于 junior year≈三年前 | 数字无据 | **阻断**（已修：改"从不戳破"） |
| R3 漏项：行 48 二十分钟/行 87 首视频破百万未引 | 二十分钟在 ch08 块9 有引语覆盖；破百万为成就背景 | 取舍/提示 | 提示（不修） |
| 施事三问块1-9 | 妈妈台词/Aubrey 反驳、Dean 门外、stipulation 归 Dean、flirt 主语 Dean、Maven 丧友 | 对应成立 | 已核实为正确 |

## 已核实为正确
- 块1 "It's not a job, Aubrey"是妈妈——text/ch02:21 原文；"I have to go. I'm working"是 Aubrey——:33。
- 块2 "One in a million"独立句——text/ch02:51 原文。
- 块7 "that one thing my ex-boyfriend mentioned"主语 Aubrey、Dean 长发"he always changes the subject"——text/ch02:195/198 原文。
- 块9 "you can't do anything alone"——text/ch02:276 原文。
- 词汇表 13 例句 T1 期逐字回源全命中。

修后复验：chapter.sh rc=0（查无 0）。
