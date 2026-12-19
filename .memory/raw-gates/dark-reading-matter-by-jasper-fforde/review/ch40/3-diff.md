# ch40 R3 对账 / R4 逐块

- 语料：`text/ch40_chapter_13_thatt_man_out.txt`（1,607 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- 无。R1 的 8 条（书八本/第八个十三存在、Reset 耗竭躲五十码、Young Thursday 报 1:37、被发现、Roger 称赞并令再杀、Antikytheria 白热、九个 Thirteen 与 Day Player 濒临极限）由 4 块 + 导航覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [R1 备注] R1 fact 1 的 who 把叙述者写作「Wednesday/本书主角」，角色名有误（实为 Thursday，借 Landen 外形）；md 写 Thursday，正确，无需改 md。

## R4 逐块（4 块）

- Q1 题记：Thatt 错、我也错 / 七本→八本 / 第八个 Thirteen / frontispiece / moral（text/ch40 96 附近）一致。
- Q2 Reset 耗竭、五十码墓碑、偷看 Antikytheria/Roger、miscounted、down but not yet out（text/ch40 388 附近）一致。
- Q3 1:37 / uh-oh / seen / extra Chapter Thirteen / Kill them again / Give my best to your wife（text/ch40 911–1245）一致。
- Q4 white-hot hand / held hand / There were nine / Last go, last jump, last Thirteen / Glucosate vapours / next Thursday Next（text/ch40 1308–1605）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch40 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch40 片段全命中
