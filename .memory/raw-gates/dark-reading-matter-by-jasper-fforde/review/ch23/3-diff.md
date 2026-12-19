# ch23 R3 对账 / R4 逐块

- 语料：`text/ch23_chapter_20_philaticide.txt`（18,660 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）；`structure.py order` 0 缺陷

## R3 三张单子

### 漏（素读有、md 无）
- [阻断·已修] R1 fact 6（`Acheron drove one of the nails through his brother’s penis` 及 Thursday「unnecessary detail ... changed everything」）是本章从尸体转向“对话被外来力量操控”的关键转折，原 10 块中完全未引。已新增原句 7，旧原句 7–10 顺延为 8–11（块数 10→11）。
- [提示·不修] R1 fact 3 的镜子取钥匙脱困、fact 4 的 mirror 反写等已在 Q2–Q4 覆盖；R1 relations 的 Cocytus 可能逃脱等支线未入块，导航概括。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。
  - 导航「十八年前在 Thornfield Hall 屋顶杀死 Acheron」→ text/ch23 11156 附近 Landen 原话，成立。

## R4 逐块（11 块，含新增）

- Q1–Q6、Q8–Q11 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q3 反写字 today everything comes to an end、镜中旅馆浴室、substration hotel（text/ch23 6393 附近）一致。
- Q4 镜子移动规则与「没有镜子就变弱」（text/ch23 对应段）一致。
- Q5 Penny Black 纹身/Rutland Water 胎记/死约一周（text/ch23 10171 附近）一致。
- Q6 Acheron 偷牙、复仇为自己（text/ch23 11122 附近）一致。
- Q7（新增）钉子/penis/unnecessary detail 引语逐字；中文对应。
- Q10 口型「I love you」vs 出声嘲讽（text/ch23 Q9 段）一致。
- Q11 三面镜子各一枪、镜后只是墙（text/ch23 18255 附近）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch23 md>"` → rc=0
- `python3 scripts/structure.py order "<book>"` → 411 块 0 缺陷
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch23 片段全命中
