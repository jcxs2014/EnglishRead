# ch01 · T3 判定表

- 章：Regolamento della George Ariot School（`ch01 school rules.md`）
- R1：独立子代理只读 `text/`，8 条；主会话复验锚点 8/8 命中。
- R2：`2-machine.json` — verdict=ok；2 块、2 片段、查无 0；形态/空引号/关键词/中文密度 0 阻断。
- 覆盖：全章 2 块逐块 R4＋R5；无未审块。

## R4 逐块对应

| 块 | 源文行 | 中文对应引语 | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 17/19 | ✓ 禁恋＋21:00 后禁在外/楼内走动，门锁到 6:00 | ✓ 校方（无人称）禁止学生；楼门被锁 | 通过 |
| 2 | 27/29 | ✓ 搜寝不得投诉＋2026 因近期失踪禁入森林 | ✓ 校方授权；每层负责人每周搜；校方发书面许可 | 通过 |

## R5 判定表

| 断言 | 证据 | 结论 | 档位 |
|---|---|---|---|
| 「2026 年因近期失踪禁入森林」 | text/ch01_regolamento_della_george_ariot_school.txt:29 `Regola aggiuntiva per l’anno 2026: a seguito di una scomparsa recente…` | 成立 | 通过 |
| 「每层负责人每周搜寝」 | :27 `Una volta a settimana, il referente di ogni piano dovrà perquisire…` | 成立 | 通过 |
| 「21:00 后既不能在外也不能在楼内走动」 | :19 `vietato rimanere all’esterno della struttura o circolare all’interno dell’edificio dopo le 21:00` | 成立 | 已核实为正确 |
| 9 条校规中 5 条未入块（校服、未授权组织、禁回家、按楼层罚则、通行限制） | :13/:15/:21/:23/:25 | 背景条款、非转折；取舍理由见 `3-diff.md` | 提示 |

## 分组计数

- **逐字**：2/2 块、2 片段、MISS 0。
- **对应**：阻断 0，提示 1（未入块的背景规则，记档不修）。
- **形态**：H1、导航 5 项、子项 4 项全过；2 块（280 词，规则允许 2 块，硬限 2–15）。
- **断言**：阻断 0，提示 0，假红 0。

## 已核实为正确（防误修）

1. `:19` `circolare all’interno dell’edificio dopo le 21:00` 支持「21:00 后不能留在楼内走动」的译法。
2. `:29` `a seguito di una scomparsa recente` 是「近期一起失踪」，没有写成谋杀或死亡。
3. `:27` `referente di ogni piano` 是「每层负责人」，不是校长。
