# ch43 R3 对账 / R4 逐块

- 语料：`text/ch43_chapter_23_gods_from_the_machine.txt`（10,000+ 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 7（Calliope 邀 Thursday 两年后加入神祇团队接替 Thalia 的 Light Verse 与 Comedy）与 fact 8 的 Dough Raimy 安置 Daisy 细节只在导航/总结概括，8 块未单独成块；主线（Woking 前史/喷嚏计划/Calliope 抓包/代作者受罚/penance 结局/最后告别）已覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。

## R4 逐块（8 块）

- Q1–Q8 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q1 题记 God from the Machine / preordained / spaniel（text/ch43 开头）一致。
- Q2 Bookjumping / Day Player strong / Sixteen going on seventeen years（text/ch43）一致。
- Q3 Woking Crown Square / fictional version（text/ch43 953 附近）一致。
- Q4 计划：cough/sneeze/spread germs / twenty-seven years / three-volume set / foaming at the gills（text/ch43 1512 附近）一致。
- Q5 Calliope 戳穿 unlicensed deus ex machina / Daisy 承认（text/ch43 2572 附近）一致。
- Q6 惩罚作者六年写作阻塞/婚姻/破产、Thursday 代罚（text/ch43 3989–4306 附近）一致。
- Q7 penance ending / humiliating / no choice（text/ch43 4759 附近）一致。
- Q8 职业生涯回顾 / Styx 公寓楼梯间 / warm bench / would not be returning（text/ch43）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch43 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch43 片段全命中
