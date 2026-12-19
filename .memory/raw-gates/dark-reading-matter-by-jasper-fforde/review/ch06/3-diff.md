# ch06 R3 对账 / R4 逐块

- 语料：`text/ch06_chapter_4_jenny.txt`（17,475 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 3 中 1967 年 Gabon Orange 倒印邮票谋杀、fact 7 中 Tozer 父亲救过她两次等细节未进块；主事件（Jenny 假记忆、Hades 六兄妹、St. John Rivers 枪击、带血钳子与牙釉质）均有覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [阻断·已修] Q12 读者视角提示把「保住 Pickwick」的提醒归给 Millon：「警员的问题和 Millon 之前的提醒指向同一件事」。原文 ch05 中 Millon 明确否认说过（`“Not me.”`），提示来自 READ ALOUD 声音；已改为「此前脑中 READ ALOUD 的提醒（ch05）」。

## R4 逐块（14 块）

- Q1–Q14 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q7 六兄妹排除法：Aornis/Acheron/Styx/Cocytus/Lethe → Phlegethon，与 text/ch06:52 一致；Cleaning Lady 留下 lapse 与 text/ch06:70 后段一致。
- Q9 驴叫（loosen rivets on ocean liners）与躲弹（text/ch06:103）一致；提示中 Millon 否认驴、`hidden depths` 都在 ch05 原文。
- Q13/Q14 干血、tooth enamel、FN 缩写顺序（text/ch06:223、235）与中文一致。
- Q10/Q11 St. John Rivers 的复仇理由与「restore ending」要求（text/ch06:133、151）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch06 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch06 片段全命中
