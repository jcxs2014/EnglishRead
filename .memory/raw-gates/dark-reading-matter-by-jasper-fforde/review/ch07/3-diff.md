# ch07 R3 对账 / R4 逐块

- 语料：`text/ch07_chapter_5_friday_on_remand.txt`（20,461 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 2 的父亲 ChronoGuard 714 年生涯被 36 年水管工生涯替代等等背景只在导航以「被删除的 ChronoGuard 记忆」概括；未进 14 块取舍。
- [提示·不修] R1 fact 3 中 Lupton 的 Ladder Number 1398、961 项指控/600 年刑期未入块；主情报（Whistleblower 移位、684b、88.3%）已覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [阻断·已修] 导航「**Wednesday** 家族的时空残迹」——应为 Next 家/Thursday 一家；已改为「Next 家的时空残迹」。

## R4 逐块（14 块）

- Q1–Q14 逐块核对：中文理解/关键词/为什么/提示均围绕本引语；无施事反转。
- Q3 「theoretical alternative future and past that now wouldn’t and hadn’t happened」→ 中文准确（text/ch07:22）。
- Q9/Q10 Whistleblower 在 medulla oblongata、职级门槛 2,500，爆炸却移到 elbow（text/ch07:160、:193）一致。
- Q12 88.3% 门槛与「not to be approached」一致（text/ch07:241）。
- Q13 Swindon Philharmonic/Taiwan/spice（text/ch07:304）一致；Q14 Prestatyn 六岁（text/ch07:352）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch07 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch07 片段全命中
