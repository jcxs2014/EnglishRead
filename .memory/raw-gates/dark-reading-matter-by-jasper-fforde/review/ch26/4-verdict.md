# ch26 判定表

- R1：8 条素读（`1-suread.json`，锚点 8/8 命中）
- R2：`chapter.sh --json` verdict=ok，15 块，引语 15/15 可核实
- R3/R4：全章 15 块逐块人判；覆盖声明：全章，无跳过

| 断言 | 证据（章:行/区间） | 结论 | 档位 |
|---|---|---|---|
| ISBN 978-1-64129-669-4 场景未单独成块 | text/ch26 32846 附近；本书块数上限 15 | 已达上限，取舍 | 提示（不修） |
| `Without them` 指读者（Readers） | text/ch26 21036 附近 | 与原文一致 | 已核实为正确 |
| 母亲 96 年人生 / 2023 年 10 月 / 五年每周三 | text/ch26 对应段（Q7） | 与原文一致 | 已核实为正确 |
| Abrupt non-continuation / Ashley | text/ch26 Q5 引语 | 与原文一致 | 已核实为正确 |
| WordEngine3.2 / third Shades of Grey | text/ch26 Q10 引语 | 与原文一致 | 已核实为正确 |
| Hades: My name is Hades. Acheron Hades. | text/ch26 52534 附近 | 与原文一致（导航概括） | 已核实为正确 |

## 已核实为正确
- `“Readers. They’re the ones who really do all the magic.”`：text/ch26 21036 附近，Q6 `Without them` 的 antecedent。
- `READ ALOUD: YES; IT’S 978-1-64129-669-4.`：text/ch26 32846 附近（未入块，导航已述 ISBN）。
- `“My name is Hades. Acheron Hades.”`：text/ch26 52534 附近。
- `“No, this is a fictionalised rendition of your world ...”`：Q14 引语逐字。

## 结论
阻断 0、提示 1（块数上限取舍不修）。覆盖 ch26 全章 15/15 块。
