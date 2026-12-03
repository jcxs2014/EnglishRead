# T1 自检结论 · surely-christmas-by-camilla-evergreen

抽样章：**ch00 / ch04 / ch09 / ch14 / ch19 / ch23**（24 章按 1/4 取 6 章；首章 ch00 与末章 ch23 必含，其余等距；抽样章号在阅读前先定，未事后挑选）。
依据：`创建卡.md` §6.1；总览三篇全篇人判；`assertion_scan.py` 六类候选 407 行全读（①21/②114/③118/⑥9/⑤18/④113）；抽样章复用 production/chNN-suread.json（6/6 锚点全命中，rc=0）。

## 阻断（全修）

| # | 位置 | 改前 | 改后 | 原文依据 |
|---|---|---|---|---|
| 1 | 00_概述·主题一 | ch09#5「You are not excess anything」挂在「我不能替你选」下 | 论断改为「你不是任何多余的东西」 | ch09 原文该句只谈「不是负担」，不涉选择权 |
| 2 | 00_概述·主题三 | ch17#6（Wynnter 说「our life…best thing I've built」）挂在「December 改写自己的人生」下 | 改引 ch17#7（December 的 it feels right） | ch17 text：「For the first time in my life, it feels right.」 |
| 3 | ch23 epilogue.md·块4 分析 | 「evergreen 双关：…她的姓 Evergreen？不——」（自造设问＋残留） | 改为「evergreen 是双关：既是冬日常青的树，也指向她名字所属的季节」 | ch23 text 只有 evergreen/season/name，无姓氏双关 |
| 4 | 00_情感节点·节点⑧ | 「他打飞 Wynnter 的手机，手机被车碾碎」（重复短语） | 「他把 Wynnter 的手机打飞到车道上，被车碾碎」 | ch20「knocking the device into the road」 |

## 提示（已收紧）

| # | 位置 | 改前 | 改后 | 依据 |
|---|---|---|---|---|
| 5 | ch20·块2 分析 | 「六个『可能』」 | 「五个『可能』」 | ch20 原文只有 5 个 could（wreck/plane/fire/lightning/bear） |
| 6 | ch13·块5 提示 | 英文「drops everything and obeys」跨章引 ch07 | 改为中文「放下一切、服从对方」 | sweep ⑩ 判跨章（实为 ch07） |
| 7 | ch16·块4 分析 | 英文「I'd build you a castle」跨章引 ch11 | 改为中文「给你造一座城堡」 | sweep ⑩ 判跨章（实为 ch11） |
| 8 | ch09·块6 分析 | 「pledged my heart first」缩写 | 「pledged my heart to you first」 | ch09 原文逐字 |
| 9 | ch13·词汇 | 「take one's breath away」自造短语 | 释义改为中文「夺走呼吸」 | 原文为「taking my breath away」 |
| 10 | ch18·块4 分析 | 「第一次、唯一一次、平时稳定」 | 「第一次、那天、平时稳定」 | 原文只称 first time，未称唯一 |
| 11 | ch08·块5 分析 | 「母亲…第一次显得温柔」 | 「显得难得的温柔」 | ch01 母亲已抱过她，非首次温柔 |
| 12 | ch14·人物弧线/一句话 | 「第一次在母亲面前不退让」「第一次没有低头」 | 删「第一次」 | ch09 电话中已当面拒绝过 |
| 13 | ch20·读者提示 | 「母亲第一次无条件地给出信任」 | 「第一次明确说出信任」 | ch18 母亲已道歉，条件性更准 |
| 14 | ch08·人物弧线 | 「第一次对母亲撒谎」 | 「也对母亲撒了那句『我知道』」 | 原文只说 tears…really not，未称首次 |
| 15 | 00_概述·梗概三 | 「母亲在楼上教她」 | 「母亲替她梳妆时教她」 | ch05 场景在梳妆台，无楼层信息 |
| 16 | ch13/ch16/ch19·导航 | 「在门口相拥」「以『你怀孕了吧』开场」「今晚很暖心」 | 「在停车场相拥」「质问『你怀孕了吧』」「今天很暖心」 | ch13 在 parking lot；ch16 该句非首句；ch19 原文 Today |

## 已读候选与覆盖

- `assertion_scan.py` 六类 407 行**全读**（非抽样：①21 ②114 ③118 ⑥9 ⑤18 ④113）。
- 总览三篇全篇人判：概述 151 行、金句 25 条、情感节点 10 节点；引语 76/76 均自由 `gen_overview.py` 从已过门禁的引语池生成，零手打英文。
- 抽样 6 章：逐块回 text/ 邻域核对引语与断言；数字类重点核 24 岁/十年七个月十三天/十年九个月零二天/十年九个月十三天/十年九个月二十天/十天/三周/二十分钟，全部与各章原文一致。
- 修复后：全部受影响章 `chapter.sh` rc=0；整书 `gate.sh` EXIT=0。
- 结论：T1 查出阻断 4 条（全修）；因 ≥3 条阻断，自动进 T2 断言全扫（见 t2-verdict.md / 台账下一行）。
- 如实说明：**T1 为同会话自检**，不是异会话验收；T3 深审未做（待用户发起）。
