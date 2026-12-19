# ch33 R3 对账 / R4 逐块

- 语料：`text/ch33_chapter_13_the_church_at_capel_y_ffin.txt`（7,330 字符）
- R1 素读：`1-suread.json` 7 条事实，锚点 7/7（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- [提示·已修] R1 指出叙述者此刻用的是 Landen 的 Day Player（Jenny 称她 “Hey, Landen”，Aornis 称 “Mr. Parke-Laine”，并问 “Is Thursday with you?”），原 md 导航/精读未交代这层借身关系，读者会困惑为何被叫 Landen；已在导航补明（借 Landen 的 Day Player 之身）。
- [提示·已修] 导航「Thursday 回到车上」原文是回到倒映颜色的停车场/矮墙坐下、Bowden 在车内看书；已改为「回到停车场」。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。

## R4 逐块（7 块）

- Q1–Q7 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q1 Capel-y-ffin 词义/St. Mary’s/“change your mind”（text/ch33 开头）一致。
- Q2 blank page 142/guerrilla signing/giveaway postcards（text/ch33 1257 附近）一致。
- Q3 115 billion、Dark Reading Matter 定义（text/ch33 3124 附近）一致。
- Q4 mnemonomorph/circular economy/Is Thursday with you（text/ch33）一致。
- Q5 Scouts 传信+清除闯入者（text/ch33）一致。
- Q6 Aornis 隐瞒原因：Jenny 与她在 DRM 团聚、部分 Topside 靠 Thursday 记忆活着（text/ch33 6655 附近）一致。
- Q7 Oxford Road → Chapter Fourteen / figure it out（text/ch33 7215 附近）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch33 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch33 片段全命中
