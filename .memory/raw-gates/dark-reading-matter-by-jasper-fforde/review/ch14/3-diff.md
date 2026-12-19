# ch14 R3 对账 / R4 逐块

- 语料：`text/ch14_chapter_10_ashes.txt`（25,957 字符）
- R1 素读：`1-suread.json` 7 条事实，锚点 7/7（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 3 的 Implosive Holorimic Device 细节已在 Q4；fact 4 的 twelve-ton steam shovel 被 Heat-Ray 四秒融化、fact 5 的 Hay Prinz Great Expectations 漫画只在导航/线索结构概括；fact 7 的 Free Return/呕吐等过程未入块。主线（灰烬谷、Eckleburg、Phlegethon、Holorimic 变鸟、Gavin/DRM、Reality Phase Transition）已覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [提示·已修] Q6 中文「**一辆**从蒸汽铲后方射出的火箭推进弹」量词错；原文 `a rocket-propelled charge`（text/ch14 对应句），已改为「一枚」。

## R4 逐块（12 块）

- Q1–Q12 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q1 1939/1964 World's Fair 与 seventeen years 一致。
- Q4 IHD 武器级/永久破坏文本/mispeling vyrus 等同源列表一致。
- Q5 分工：东部边缘、signal、bazooka、tea and medals 顺序一致。
- Q7 投掷动作（松杆、两步、投进圆筒）与两只 Gallinula tenebrosa 小鸟飞出（text/ch14 对应段）一致。
- Q8 通过 stripy blazer and boater 认出 Phlegethon Hades（text/ch14）一致。
- Q9 Barnaby 的 Muses 最后通牒、eighth/seventh 数字一致。
- Q10 Gavin/mid-upper gun turret/Wrong combo/Whoops 一致。
- Q11 Reality Phase Transition（text/ch14）一致；Q12 frozen vignette / black and white / writing under me 一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch14 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch14 片段全命中
