# ch31 R3 对账 / R4 逐块

- 语料：`text/ch31_chapter_20_thornfield_hall.txt`（18,524 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 1 的 Pink/8 具 Day Player 分配、fact 2 的 Bradshaw/Suetonius 与 05:00 炮击、fact 3 的 Millcote/Thornfield 6 英里等只由导航/总结概括，11 块已覆盖 Pipsqueak 暗杀言论、Day Player 待机表、十点半/减半、炮击引开、屋顶反转、跳楼。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [提示·已修] Q2「从半脱脂牛奶换成全脱脂牛奶」把 `skimmed to semi-skimmed` 译错；原文是脱脂→半脱脂，已改为「从脱脂牛奶换成半脱脂牛奶」。

## R4 逐块（11 块）

- Q1–Q11 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无其他施事反转。
- Q3 Day Player 待机：每分钟眨眼/每半小时表情/整点宣言/每 24 小时抖 8 分钟（text/ch31）一致。
- Q5 Jane and Edward undefeated / holding ground / Hades wants to meet（text/ch31）一致。
- Q6 4:45 / Ah-loo / hollow tree / steel and titanium（text/ch31）一致。
- Q7 Bertha 从背后打飞 Hades 一侧头（text/ch31）一致。
- Q8 Mk XV / multi-user consciousness / real me at Substation Hotel（text/ch31）一致。
- Q9 host body dead / nowhere to return（text/ch31）一致。
- Q10 seven shots / room 312 / Wexler & SLS（text/ch31）一致。
- Q11 ornamental pineapple / swallow dive / Heat-Ray / Aaah-Looo（text/ch31）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch31 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch31 片段全命中
