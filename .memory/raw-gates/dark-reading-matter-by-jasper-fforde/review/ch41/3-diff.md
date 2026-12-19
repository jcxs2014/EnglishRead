# ch41 R3 对账 / R4 逐块

- 语料：`text/ch41_chapter_13_game_over.txt`（4,864 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 6 的「把 Antikytheria 的名字从世界文学中追溯删除」「only nine muses from now on」「Terpsichore 抱怨」「Clio 记录」只由导航/总结概括，9 块未单独成块；主线（Lancaster 轰炸、八秒命中、Wingco/Gavin 告别、Calliope 酬谢、Landen 之名、带走一样东西）已覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [提示·已修] 导航写「她报出的**真名**是 Landen Parke-Laine」，易读成她真名是 Landen；原文是 Calliope 问 real name，Thursday 说 “It’s Th— No, wait. It’s . . . Landen Parke-Laine.” 已改为「她报上的名字是 Landen Parke-Laine（而不是 Th—）」。

## R4 逐块（9 块）

- Q1–Q9 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q1 题记 nine / The Great Samuel Pepys Fiasco / TN-4.5（text/ch41 开头）一致。
- Q2 58 seconds / larger gravestone / shallow gasps / blur / paralysis（text/ch41 1001 附近）一致。
- Q3 Any ideas / forget something so you can remember it（text/ch41）一致。
- Q4 Subplot Resolve / clumsy fingers / less than ten minutes（text/ch41 1001 附近）一致。
- Q5 heavy bomber / four airscrews / number three trailing smoke（text/ch41）一致。
- Q6 dark confetti / timer eight seconds / atomised（text/ch41 2511 附近）一致。
- Q7 Wingco cockpit / Gavin mid-upper turret / neutral Wales（text/ch41 3006 附近）一致。
- Q8 Slaughterhouse-Five inspiration / Th— No / Landen Parke-Laine（text/ch41 3683、4629 附近）一致。
- Q9 One other favour / take something out with me（text/ch41 4825 附近）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch41 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch41 片段全命中
