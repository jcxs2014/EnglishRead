# T1 自检 · ballad-of-a-renegade-by-leah-larke（2026-12-05）

抽样章：ch01, ch05, ch09, ch13, ch17, ch21, ch25, ch29, ch33, ch38
理由：38 章按 1/4 取 10 章，首末必含、其余等距（1,5,9,13,17,21,25,29,33,38）；章号在动笔前写定。

## 机器层（先跑）
- `bash scripts/gate.sh` → **EXIT=0**（文本层 0 阻断；38 md / 38 text 偏移 +0）
- `chapter.sh` 抽查 5 章全 rc=0
- 总览三篇：overview quotes 48/48、labels 20/20、full 整串 0 查无 / 0 拼接 / 0 标签不符

## 抽读发现（阻断，已全修）

| # | 位置 | 改前 | 改后 | 原文依据 |
|---|---|---|---|---|
| 1 | 00_概述.md:16 | 「十年前：Wyndfyre 学院」 | 「十四年前到十年前：Wyndfyre 学院与毕业」 | ch06 标题「Fourteen Years Ago」；ch10「at twenty-nine」+ 入学十四岁 |
| 2 | 00_概述.md:18 | 「战争结束后的夏天」Windstorm | 「战争期间的夏天」 | ch37「hoping to reach a truce before the unrest turned to blood—well, more blood」；ch38「During the war, Fabien was convicted」 |
| 3 | ch01 lost.md:43 | 「全书政治背景的唯一直接交代」 | 「最早的一次直接交代」 | ch02 同样交代了战争结束/投降 |
| 4 | ch04 the poster.md:57 | 「她四年没碰水晶」 | 「把水晶藏得那么深——不是不想用，是不能用」 | 原文只说藏匿，未说她从未使用 |
| 5 | 00_金句精选.md:120 | 「从『真的爱』到『不能爱』，只用了五年」 | 「只隔了几个月」 | ch18 阁楼与 ch23 分手同属毕业学年 |

## 机器层外的抽读结论
- 10 章素读清单（production/chNN-suread.json）锚点全命中，抽 3 条回原文（ch05「I know your secret, Nyssa」/ ch13「I don't want to be you, Kasian」/ ch33「You didn't freeze」）逐字无误。
- 10 章导航层的数字/亲属/施事断言逐条回 text 核：ch01「五人哨卡」、ch05「收留数日」、ch09「五人小团体」、ch13「三颗水晶」、ch17「十一年前」、ch21「三年」、ch25「十七→十二」、ch29「八岁表妹」、ch33「三条命」、ch38「二十年劳改」——全部有原文支撑。
- 提示型（未改）：总览未覆盖 10 章（ch02/04/06/07/11/17/21/25/28/31 未被任何总览引语提到）——金句按 30 条上限取舍，非缺陷。

## 候选行
`assertion_scan.py` 输出 763 行（`review/t1-candidates.txt`）：①74 / ②195 / ③369 / ④75 / ⑤35 / ⑥1。
人读：①②③④⑥ 全量扫读命中行；⑤ 抽 20 行。命中里的「下一章/第一章」多为合法的跨章引导，未逐条改。

## T2（≥3 条阻断自动进）
已执行：对 ①②③④⑥ 五类命中行逐条回 text 核对，新增阻断 0；上表 5 条全修，改后重跑 chapter.sh 全 rc=0。

T3 深审未做（待用户发起）。**本报告为同会话自检，不是「审查通过」。**
