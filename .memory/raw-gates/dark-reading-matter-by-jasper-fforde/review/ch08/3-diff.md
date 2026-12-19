# ch08 R3 对账 / R4 逐块

- 语料：`text/ch08_chapter_6_library.txt`（28,502 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 5 中 SO-5 名单、14 项 philaticide、46 起邮票盗窃未入块，导航只概括「会分尸报复的恐怖传闻」。
- [提示·不修] R1 fact 8（Stricknene 借 Gammon Equity 组织 Baconians 军事翼、Jolly Hilly 以火炬集会安保换 Shakespeare Authorship Question 承认）未进精读/导航，属午饭前会议支线；主线 Hamlet 异变/Phlegethon/Jocasta 已覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。
  - Q7 Hamlet 结局复述与 text/ch08 对话一致（Fortinbras 继位并进军、Horatio 守 legacy）。
  - Q8 伪古语引文逐字；Q13 nootropics/spoilers/Dark Reading Matter 对应 text/ch08 23490 附近。

## R4 逐块（14 块）

- Q1–Q14 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q4 被嘲讽的 Toby Farnsworth/Jocasta & Barnaby 小说套路 → 原文一致。
- Q10 Thursday 私下把 “engine” 译回机器并联想 Martian Heat-Ray（text/ch08 14544 附近）一致；提示明确「私下判断，非已证实」。
- Q11 Phlegethon 分尸级报复、24 小时内死亡/失踪、尸体部件签名（text/ch08 17509 附近）一致。
- Q13 Jocasta 的 nootropics + spoilers 最后通牒 → 原文逐字；提示未误读。
- Q14 心事清单（lost tooth/Friday/Hamlet/Phlegethon/Wantage）与午餐见 Spike 一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch08 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch08 片段全命中
