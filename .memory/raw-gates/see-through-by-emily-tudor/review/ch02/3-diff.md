# ch02 R3 对账 + R4 逐块（R1 盲读素读 8 条，suread 8/8）

## R3 三单
- 漏：①行 48"驱车二十分钟回家/警灯"未引——死讯核心已由块2覆盖、二十分钟在 ch08 块9 有完整引语 → 取舍级不阻断。②行 87"首支视频第一周播放破百万"未引——成就背景、非本章转折 → 提示记录不阻断。③西装/棺材细节（行 60）未引——块3 中文理解未涉及 → 无影响。
- 编：无。
- 错：无。R1 八条与 md 一致。

## R4 逐块（施事三问）——3 条阻断全修（commit 同章）
1. **块3 分析+读者视角**："如今被迫以死者家属身份走进同一空间的讽刺"与"后文'唯一一次被允许进入'的对照"依赖行 60（"The only time my parents actually let me into that part of our house was when he died"）——该段未收录，分析讲引语外事实。**修**：分析删该半句、提示改锚引语内"never allowed down there"。取证：/usr/bin/grep -c "only time my parents" ch02*.md → 0。
2. **块4 分析**："铺垫'两天没开口'"——引语说"the day after Adrian died…barely spoke two words"（当天）；"两天"来自行 69（"For those two days"）未收录，时间错位。**修**：改"几乎说不出话"。取证：text/ch02:69 "For those two days, I barely got out of bed"（在档）。
3. **导航人物弧线**："Dean 用两年不戳破的照顾稳住她"——"两年"全书查无（/usr/bin/grep -c "two years" text/ch02*.txt → 0；Adrian 死于大三≈三年前）。**修**：改"从不戳破"。

## 已核实为正确
- 块1 "It's not a job, Aubrey"为妈妈台词、块1 其余为 Aubrey——施事与原文话轮一致（text/ch02:21/24）。
- 块6 "he's always been a shameless flirt, and not just with me"主语 Dean——ch02:192 原文。
- 块5 stipulation 是 Dean 的条件（"when he agreed to be my cameraman"）——方向无误。
- 词汇表 11 条例句 T1 期已逐字回源（13/13 命中），本轮不再重核。
