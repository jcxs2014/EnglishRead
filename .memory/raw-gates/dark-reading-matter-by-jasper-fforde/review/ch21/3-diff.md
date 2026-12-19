# ch21 R3 对账 / R4 逐块

- 语料：`text/ch21_chapter_18_lola_resurget.txt`（13,387 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 1 的婚戒被融成链环、牙齿恢复只在导航概括，未单独成块；R1 fact 6（Lola 邀 Thursday 上回顾展 panel 谈《The Eyre Affair》）未进精读/导航（仅词汇表 retrospective 例句）；R1 fact 7 的 Terspischore/Calliope 猜测未展开。主线（Lola 借丈夫、拒绝、Rogue Muse、Model Village）已覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。
  - Q6 `lend me your husband`、`two weeks`、`caviar, Bentleys and Glyndebourne` 与原文一致；Q7 `Landen is not for hire` 拒绝一致。

## R4 逐块（9 块）

- Q1–Q9 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q2 镜子刻字在 mirrored backing、正面玻璃未动（text/ch21 1050 附近）一致。
- Q4 Landen 误认 Lola 为 tribute act（text/ch21 对应段）一致。
- Q5 `looked as though Roger Thatt had brought Lola back` 是推测而非定论，md 提示已标明。
- Q6 借丈夫请求与 Q7 拒绝（text/ch21 6409 附近）一致。
- Q8 Rogue Muse in cahoots with Roger Thatt（text/ch21）一致。
- Q9 author existence at best conjectural（text/ch21）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch21 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch21 片段全命中
