# ch37 R3 对账 / R4 逐块

- 语料：`text/ch37_chapter_13_cross_lewis_number.txt`（10,747 字符）
- R1 素读：`1-suread.json` 7 条事实，锚点 7/7（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 5 之后的「friendly Muse 存在、Lap of the Gods 下一步、Ffaust / two hundred fifty K、Young Thursday 答应 join」仅由导航/总结概括，9 块未单独成块；主线（借 Landen 身、Field of Memories、Trawlers、Prudence 验证、Rogue Muse 阴谋、Electra 式结尾）已覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。
  - R1 fact 3 说「proves identity by naming Prudence and the other puppy names」略含混：原文是成年 Thursday 说出 Prudence，Young Thursday 再报出另外五只（Patch, Butch, Rudy, Monkey, Tiger）；md Q7 中文「她只记得一只……她记得另外五只」与原文一致。

## R4 逐块（9 块）

- Q1–Q9 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q2 16 号电车 / ChronoGuard / SHE（text/ch37 389 附近）一致。
- Q3 男声/voice box 的喜剧（text/ch37）一致。
- Q4 Field of Memories / tombstones / filing（text/ch37 2078 附近）一致。
- Q5 Trawler 一台 + 五台、旋转刀片、combine harvesters（text/ch37）一致。
- Q6 「You're a man」「Do I transition?」「two chapter Resets」（text/ch37 6141 附近）一致。
- Q7 Prudence / 另外五只名字 / 下巴伤疤（text/ch37 6976 附近）一致。
- Q8 Rogue Muse / Roger Thatt / Topside 科技公司 / 250K（text/ch37 9512）一致。
- Q9 `You’ll ace it, Mum`（text/ch37 末段）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch37 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch37 片段全命中
