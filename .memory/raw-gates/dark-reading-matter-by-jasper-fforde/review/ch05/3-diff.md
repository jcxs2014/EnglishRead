# ch05 R3 对账 / R4 逐块

- 语料：`text/ch05_chapter_3_day_player.txt`（14,630 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 3 后半：Millon 反对 kill me off，提出 Lazarus 式假死（十页后借诗人 e e cummings 回归）；原句 7 只引到 "kill me off"，md 导航/总结未收该反应（text/ch05:58 后、:67）。属对话支线，非章节转折；取舍不修。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [阻断·已修] Q3 中文理解把 `somewhere in his sixth decade` 译成「年龄大概六十多岁」。原文指五十多岁（第六个十年，text/ch05:22）。已改为「年龄大概五十多岁（in his sixth decade）」。

## R4 逐块（12 块）

- Q1–Q12 逐块核对：中文理解/关键词/为什么/提示均对本引语；无施事反转。
- Q4「 Heaven or Hell，不看你是否道德，看作者安排」→ text/ch05 对应句，OK。
- Q8「voices...bus/train/Liz」→ 引语逐字，分析未把 Liz 归为某具体人物，OK。
- Q9「only Day Player on mainland England」→ text/ch05:214，OK。
- Q11「DRM 与 BookWorld 两条路不再可能」→ text/ch05:238，OK。
- Q12「sentient nano-particles / neural ID」→ text/ch05:274，OK。

## 机器层复跑
- `bash scripts/chapter.sh "<ch05 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch05 片段全命中
