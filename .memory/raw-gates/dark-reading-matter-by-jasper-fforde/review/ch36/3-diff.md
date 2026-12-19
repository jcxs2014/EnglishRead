# ch36 R3 对账 / R4 逐块

- 语料：`text/ch36_chapter_13_milton.txt`（7,856 字符）
- R1 素读：`1-suread.json` 7 条事实，锚点 7/7（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）；`structure.py order` 0 缺陷

## R3 三张单子

### 漏（素读有、md 无）
- [阻断·已修] R1 fact 4 的「假称拍纪录片、Thalia 联合制片、口袋掏出录音机」是把 Colins 从戒备转为配合的套话手段，原 6 块完全未引。已新增原句 5，旧原句 5–6 顺延为 6–7（块数 6→7）。
- [提示·不修] R1 fact 1 的替 Thursday 落地过 Ethical Control、fact 6 的 Field of Memories 仅在导航/总结概括；精读 7 块覆盖主线（能量只剩、Colins、纪录片、Inspiration 传送、下一章）。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。

## R4 逐块（7 块，含新增）

- Q1–Q4、Q6–Q7 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q1 题记 "Milton" 不知名/randomness（text/ch36 开头）一致。
- Q2 六小时二十一分/左臂/警告讯息（text/ch36）一致。
- Q3 Master Alarm / four Chapter Thirteens / no Muse（text/ch36）一致。
- Q4 the Colins / Simultaneous Man / 一起握手（text/ch36）一致。
- Q5（新增）纪录片/Thalia co-producing/录音机 引语逐字。
- Q6 Inspiration Resource and Delivery Operatives / funnel / nugget（text/ch36 5846 附近）一致。
- Q7 回豪车 → Something Rotten 第十四章 → 第五个 Thirteenth（text/ch36 7227 附近）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch36 md>"` → rc=0
- `python3 scripts/structure.py order "<book>"` → 413 块 0 缺陷
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch36 片段全命中
