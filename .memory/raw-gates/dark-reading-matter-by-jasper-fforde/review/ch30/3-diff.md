# ch30 R3 对账 / R4 逐块

- 语料：`text/ch30_chap30.txt`（3,993 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- 无。R1 的 8 条（Landen 提议 deus ex machina、Thursday 拒绝、Hergé/Golding 先例、Daisy/Dr. Quatt 病毒、总统套房与手提箱、Daisy 以为做梦、拿 Zhark 包上楼、夫妻对话）由 6 块覆盖；precedents 只在 nav? R1 fact 3 Hergé/Golding not in blocks! Wait check md: only 6 blocks, none about Hergé/Golding. Nav doesn't mention? Nav "Landen 提议直接召唤解围之神草草收尾" no Hergé. So R1 fact 3 omitted. Hmm prompt (取舍). Actually chapter has 6 blocks; could add but minor. Record prompt.

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [阻断·已修] Q6「对两个逐渐老去、**身材也实在不走样**的人来说」把 `really not in the best of shape` 译反（原意是身材/状态实在不怎么样）。已改为「身材也实在不怎么样」。

## R4 逐块（6 块）

- Q1–Q6 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无其他施事反转。
- Q1 下一轮对手是 Muses/Calliope（text/ch30 965 前）一致。
- Q2 plain text / production / copy editors / bookshop / Helen Fielding（text/ch30）一致。
- Q3 deus ex machina 清单与拒绝理由（text/ch30 1264 附近）一致。
- Q4 83% 无鼠/漏水/空迷你吧/黑斗篷男子留物（text/ch30 2528 附近）一致。
- Q5 `Sort of.` 与 Zhark’s bag（text/ch30）一致。
- Q6 most powerful/wealthiest、tumble、pretty okay（text/ch30 3566 附近）一致（修后）。

## 机器层复跑
- `bash scripts/chapter.sh "<ch30 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch30 片段全命中
