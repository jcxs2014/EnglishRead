# ch34 R3 对账 / R4 逐块

- 语料：`text/ch34_chapter_13_mount_pleasant.txt`（11,308 字符）
- R1 素读：`1-suread.json` 7 条事实，锚点 7/7（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）；`structure.py order` 0 缺陷

## R3 三张单子

### 漏（素读有、md 无）
- [阻断·已修] R1 fact 5 的「约 5% 失传作品消失、Bottom Trawler / Dyson 吸尘器」是 Roger Thatt 打捞计划的核心线索，原 8 块无一引用（仅导航/线索结构概括）。已新增原句 8，旧原句 8 顺延为原句 9（块数 8→9）。
- [提示·不修] R1 fact 6 的 Wanted 通缉海报（female likeness / Crimes against the Realm / may be in disguise）仍未单独成块，导航已述「通缉海报与 Scouts 追捕」。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。

## R4 逐块（9 块，含新增）

- Q1–Q7、Q9 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q2 送 Pickwick 与蛋去 Mum、去大阪几天（text/ch34 482 附近）一致。
- Q3 Day Player 无嗅觉味觉/视觉模拟/咖啡像肉汁颗粒（text/ch34）一致。
- Q4 two Chapter Thirteens / five to go / no Muse/Thatt（text/ch34）一致。
- Q5 Deliveroo / eighteen years in future / modified by observer（text/ch34）一致。
- Q6 WATFORD 全称/Lady of Shalott/Gatsby 被删最后一章（text/ch34 6259 附近）一致。
- Q7 Omar Khayyam 笑话集/帐篷论/Muses/Nothing ever deleted（text/ch34）一致。
- Q8（新增）5% / Bottom Trawler / Dyson 30% suction 引语逐字；中文对应。
- Q9 Cardenio / Pickwick 蛋滚落 / next Chapter 13（text/ch34 11211 附近）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch34 md>"` → rc=0
- `python3 scripts/structure.py order "<book>"` → 412 块 0 缺陷
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch34 片段全命中
