# ch44 R3 对账 / R4 逐块

- 语料：`text/ch44_chapter_28_gone_girl.txt`（19,549 字符后段；整章约 21,000）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 5 的手稿题名《The Last Flight of P for Percy》by Cornelius Stampton-Tappett、fact 6 的纸条、fact 7 的牛排引开 Cerberus（Toby）、fact 8 的面具撕揭（Hannah / Barbara Plankton）与 Gammon Equity/NeoBlytonians 选举阴谋细节只在导航/总结概括，未单独成块；补强：本章 15 块已达本书上限（2–15），故以导航概括保留。主线（回到原样 Wantage、Adele 确认病亡、无 Daisy 辞职、Master Reset 回真身、Tuesday 认错、Friday 回家、与 Landen 谈交易与告别、Stricknene 大谎、假地狱机关、pesky meddling）已覆盖。
- [已核] 导航「当众揭穿 Plankton 假扮的 Gateway to the Underworld 恶魔闹剧与 Stricknene 借 Gammon Equity 操纵大选、资助 NeoBlytonians 的图谋」→ R1 fact 8 支撑，成立。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。

## R4 逐块（15 块）

- Q1–Q15 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q1 题记 Everything comes to an end / either real or imagined（text/ch44 开头）一致。
- Q2 回到 pristine Wantage / Day Player（text/ch44 275 附近）一致。
- Q3 Adele：病灶一周后死 / deus ex machina trope / SF classic（text/ch44 2965 附近）一致。
- Q4 Daisy 辞职、留物 locker（text/ch44）一致。
- Q5 Master Reset / singing nuns（text/ch44 4602 附近）一致。
- Q6 Tuesday：telemetry / responsible / equal of Mycroft（text/ch44）一致。
- Q7 Landen 把 Friday 谈成软禁、代签（text/ch44 6818 附近）一致。
- Q8 手写稿（text/ch44 7885 附近）一致。
- Q9 《Love’s Labour’s Won》terrible（text/ch44）一致。
- Q10 与 Calliope 的交易（text/ch44 9152 附近）一致。
- Q11 Stricknene 大谎 / Stuffed Shirts / Britain for people we decide are British（text/ch44）一致。
- Q12 以后只能重温 old（text/ch44）一致。
- Q13 代作者受罚 / existence（text/ch44）一致。
- Q14 假地狱硫化氢 / 旧特效 / Dark Horse（text/ch44）一致。
- Q15 pesky meddling（text/ch44）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch44 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch44 片段全命中
