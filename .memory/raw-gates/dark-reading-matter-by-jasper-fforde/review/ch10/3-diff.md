# ch10 R3 对账 / R4 逐块

- 语料：`text/ch10_chapter_8_norman_johnson.txt`（16,932 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 5 中 Princess 用腰带扎止血带、说动脉断得太高、Zhark 说「she has Plot Armour」等细节只在导航提及「处理伤口、设法止血」，未单独成块；fact 6 的 Power Borer 与「Snodds 战死」誓言亦只见导航/人物弧线（text/ch10 10532–14300）。属取舍，未影响主线（Minotaur 死、Danvers 围攻、Flashback）。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。
  - 导航「Snodds 家族」→ text/ch10 14300 `as Snodds have before me` 成立。
  - 导航「被隐去的目标」→ text/ch10 8396 空白名字句 `the donkey named ______`（被涂白的名字）成立。

## R4 逐块（10 块）

- Q1–Q10 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q3 Minotaur 身份「the Wingco 砍手的那只」与 text/ch10 对应句一致。
- Q6 大腿骨被打穿与疼痛延迟（text/ch10 中段）一致。
- Q7 Zhark 用 Zorch Death Ray 把 Minotaur 轰成「生汉堡肉」、我笑他不笑（text/ch10 9736 附近）一致。
- Q8 Princess 用 Zorcher 击碎三名 Danvers、炸成文字如枯叶（text/ch10 12222 附近）一致。
- Q9 Hades 复仇 + 按 outside interests 重塑 BookWorld（text/ch10 12794 附近）一致。
- Q10 Uffington/山堡/八座飞艇/猛犸（text/ch10 15357 附近）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch10 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch10 片段全命中
