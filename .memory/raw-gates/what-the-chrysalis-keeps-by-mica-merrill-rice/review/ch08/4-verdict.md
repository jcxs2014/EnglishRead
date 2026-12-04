# ch08 判定表

| 断言 | 证据（text 区间/行） | 结论 | 档位 |
|---|---|---|---|
| Marcus 今早找她却忘了事 | text/ch08 前段 | 一致 | 通过 |
| Claiborne 不问来路 | text/ch08:1294 | 一致 | 通过 |
| Tony 这周没来 | text/ch08 中段 | 一致 | 通过 |
| 好车女人打听「打拳的女人」 | text/ch08:1863 | 一致 | 通过 |
| 她问是不是警察 | text/ch08:1999 | 一致 | 通过 |
| Brody 开 Ford Focus 到门口 | text/ch08:3042 | 一致 | 通过 |
| 「永远不知道她是谁」 | text/ch08 后段 | 一致 | 通过 |
| 场景发生在「傍晚」 | text/ch08 全章 | 无任何时间词 | 阻断（已删「傍晚」） |

R4 逐块：5/5 块对应；施事三问无反转（找她者 Marcus、被问者她、盯 Brody 的是 Marcus）。
取证命令：`/usr/bin/grep -nE "evening|dusk|sunset|night|dark" text/ch08_chapter_8.txt` → 无输出，退出码 1。
素读清单 8/8 锚点命中。

## 已核实为正确
- `text/ch08` 「no one asks how you got here」是镇上的规矩，md 未写成 Marcus 的个人主张。
- 「the woman that fights」是打听者的说法，md 未提前指认其为 Sasha/Tatum。
