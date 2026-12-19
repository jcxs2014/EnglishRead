# ch15 R3 对账 / R4 逐块

- 语料：`text/ch15_chapter_11_wantage_bound.txt`（26,654 字符）
- R1 素读：`1-suread.json` 7 条事实，锚点 7/7（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 1 的 Great Expectations 图像小说 2019/Hay Prinz 版权页、fact 7 的 Landen 指出该系列版权到 2026（twenty-two years from now）而非两年，均只由导航/总结概括，未单独成块；14 块已覆盖主线（版权年份、Bowden 三家共址、父亲时间理论、M4 绕行、HMAC 公驴、阅读率暴涨/Word Engine）。
- [R1 校正] R1 fact 5 写公驴“revealed to be Donkey from Shrek”不准确：text/ch15 18922 处 Thursday 猜 Donkey from Shrek，公驴答 `What? No.`；md 只写「名字因版权被隐去」正确，不予采纳 R1 该推断。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。
  - Q12「超级读者」→ 上文 `“A super reader?”`（text/ch15 21685 附近），引语 `“No. Nothing happened for a year...` 对应准确。
  - Q7 `no copyright notice ... until 2021` → 中文准确。

## R4 逐块（14 块）

- Q1–Q14 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q4 Jolly Hilly 被马踢头右转的讽刺→原文一致。
- Q5 Cornball 叛逃与 Goliath 发言人的连环否认→原文一致。
- Q6 三家出版社共址 Wantage 电影院隔壁→原文一致。
- Q8 父亲 Anthropic Reality Field Theory 解释→原文一致。
- Q9 M4 Junction 14 封闭/绕行牌→原文一致。
- Q11 HMAC/Zhark/vulnerable/bigger plan→原文一致。
- Q12–Q13 无魂新书/Word Engine 推测→原文一致。
- Q14 worst-case scenario/ devilry brewing→原文一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch15 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch15 片段全命中
