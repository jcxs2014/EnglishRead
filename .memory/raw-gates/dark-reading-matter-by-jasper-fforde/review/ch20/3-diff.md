# ch20 R3 对账 / R4 逐块

- 语料：`text/ch20_chapter_17_arctic_roll.txt`（17,547 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 1/8 中 Bowden 地址空跑、电视新闻流程细节只在导航/总结概括；R1 fact 5 的 Book eight / 脆弱推理在 Q9/Q10 中已覆盖。主线（Lola 婚史、Hades 地址、试探复活、Roger 条件、模拟作者、龙虾蜕壳、第八本、why Wantage）已覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [阻断·已修] Q6 中文理解把 `as he had the ear of the Creator` 译成「像听得进 Creator 意见那样操纵事件」，方向译反（原文是 Roger 在 Creator 那里说得上话、Creator 听他的）。已改为「Roger 自称在 Creator 那里说得上话，能借此操纵事件……」。

## R4 逐块（11 块）

- Q1–Q11 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无其他施事反转。
- Q4 1974-07-07 到 1975-01-11、four-p 邮票、twenty grand、Wantage 结婚（text/ch20 4458 附近）一致。
- Q5 借「Shame she died in that car accident」试探 Lola 未复活（text/ch20）一致。
- Q7 「模拟内虚构作者」/ series of books about books（text/ch20）一致。
- Q8 龙虾蜕壳 / 旧壳空、新壳未硬（text/ch20）一致。
- Q11 Toad Late Show、Cerberus/疑似 Lucifer、why now/why Wantage（text/ch20）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch20 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch20 片段全命中
