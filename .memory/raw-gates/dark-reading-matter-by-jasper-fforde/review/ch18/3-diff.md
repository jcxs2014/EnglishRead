# ch18 R3 对账 / R4 逐块

- 语料：`text/ch18_chapter_15_married_before.txt`（11,874 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 5 的 Eckleburg 早已说过她摧毁 Fighting Machine、fact 8 的 `That was why Zhark Flashbacked me ... Plot Armour. Failure` 只在摘要/导航之外未入块；8 块覆盖旧事坦白、歌词对照、模拟世界与 2004/2024 推断、White Horse 收束。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。
  - 导航「把两岁女儿交给酒鬼的母亲」→ text/ch18 4421 附近 `the mother of a drunk`，成立。
  - 导航「Uffington White Horse … 艺术加工」→ text/ch18 11439–11737 `artistic licence`，成立。

## R4 逐块（8 块）

- Q1–Q8 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q3 A levels/Clapham Common/shared food/called me a lady（text/ch18 3289 附近）一致。
- Q4 Squeeze 1979《Up the Junction》对照（text/ch18 5051 附近）一致。
- Q5 连续性错误/闪回/Plot Armour/五次飞镖（text/ch18 6784 前）一致。
- Q6 Caravaggio 单向视线（text/ch18）一致。
- Q7 copyright/author died 1956（text/ch18 Q7 段）一致。
- Q8 only set in 2004 / 2024 / lagging twenty years（text/ch18 9238 附近）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch18 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch18 片段全命中
