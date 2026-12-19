# ch27 R3 对账 / R4 逐块

- 语料：`text/ch27_chapter_18_goliath_resurget.txt`（18,660 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 7 的 Jane Eyre 混入 fifty-calibre/M4A4 Sherman 的读者抱怨、fact 2 的 Gammon Equity 净资产翻倍等只在导航/一句话总结概括；10 块已覆盖梦醒/支线补插、Acheron 与 Roger、Hades “Keith”、Kafka’s 表格、700 本书、Spinks 登门。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。
  - 导航「Patrick Duffy 出现在 Wantage」「收音机放 I Got You Babe」→ text/ch27 3565、4832 附近原文，成立。
  - Q9 说话人在引语内无名，md 未硬安名字，正确。

## R4 逐块（10 块）

- Q1–Q10 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q1 题记 never meet your heroes / forever in his debt（text/ch27 开头）一致。
- Q3 retrospectively 补插 Goliath 支线（text/ch27 前段）一致。
- Q4 it was all a dream Plot Device / Bobby Ewing / Muses（text/ch27）一致。
- Q5 Acheron vs Roger Thatt 两种威胁（text/ch27）一致。
- Q6 Lola 缺席确认 Roger 不再控模拟（text/ch27）一致。
- Q7 Stricknene：Fighting Machines + Blytonian way（text/ch27）一致。
- Q8 Kafka’s 表格/公证人流程（text/ch27）一致。
- Q9 seven hundred books / multi-genre front / Human Drama 被打惨（text/ch27 16843 附近）一致。
- Q10 司法部长 Spinks 一行三人登门（text/ch27）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch27 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch27 片段全命中
