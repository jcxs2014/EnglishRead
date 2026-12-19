# ch04 R3 对账 / R4 逐块

- 语料：`text/ch04_chapter_2_breakfast_narrator.txt`（33,013 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 7 中 Narrator 警告「Fighting Machines 会借公有领域向其他世界扩张」、R1 中生词 `Communit Sentience` 等外围细节未逐条进块；主事件（Narrator 求救、被 Heat-Ray 融化）已覆盖。取舍不修。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [提示·已修] 导航「Wingco 用湿地小腿和鼻侧字母证明自己是虚构人物」——「湿地小腿」是对 `fluffy dampness on his shin` 的误译；已改为「小腿上袜与皮肉长在一起的湿绒毛和鼻侧挤出的字母」。

## R4 逐块（15 块）

- Q1–Q15 逐块核对：中文理解/关键词/为什么/提示均对应本块引语；无施事反转。
- Q7 Anthropocists 的 X/Y 轴（Objective/Subjective Truth）与 duvet 比喻还原准确（text/ch04:148）。
- Q11 Tuesday 封口威胁「punch you in the eye」→ 中文「打他眼睛」准确（text/ch04:283）。
- Q14「much time / Fighting Machines / last holdout / last human defender」→ text/ch04:418，OK。
- Q15「Ooh-La! 十八次 + 六页空白」→ text/ch04:466 区，OK。

## 机器层复跑
- `bash scripts/chapter.sh "<ch04 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch04 片段全命中
