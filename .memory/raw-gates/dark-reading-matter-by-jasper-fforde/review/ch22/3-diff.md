# ch22 R3 对账 / R4 逐块

- 语料：`text/ch22_chapter_19_model_village.txt`（6,828 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 1/4/6/7（Lyttle 自我介绍、管理 16 年、挪六个垃圾桶的破坏、Head of Operations 10 万英镑邀约与拒绝）只在导航/一句话总结概括，6 块精读未单独成块。主线（模型村细节/套娃/Tuesday 硅片/比赛/叙事喘息）已覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [R1 校正] R1 fact 3/relations 称 Tuesday 是 Thursday 的「sister」，有误；原文与全书设定中 Tuesday 是 Thursday 与 Landen 的女儿（md 用「天才女儿」正确）。

## R4 逐块（6 块）

- Q1–Q6 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q1 题记 AD 60/Colchester/Camulodunum/1952/Autumn 1985（text/ch22）一致。
- Q2 覆盖 Mainline Station→Shakesmania、monorail/traffic lights（text/ch22）一致。
- Q3 村中村递归逻辑（text/ch22）一致。
- Q4 Tuesday 的 tunnelling electron microscope / silicon wafer 原子排布（text/ch22 2244 附近）一致。
- Q5 520 万英镑/十倍赞助/24 分钟延迟/第 16 名（text/ch22 4156 附近）一致。
- Q6 narrative break/comedy interlude/Phlegethon/Game on（text/ch22 6074 附近）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch22 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch22 片段全命中
