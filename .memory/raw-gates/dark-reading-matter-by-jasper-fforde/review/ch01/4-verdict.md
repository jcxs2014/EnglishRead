# ch01 判定表

- R1：7 条素读（`1-suread.json`，锚点 7/7 命中）
- R2：`chapter.sh --json` verdict=ok，4 块，引语 4/4 可核实
- R3/R4：全章 4 块逐块人判；覆盖声明：全章，无跳过

| 断言 | 证据（章:行/区间） | 结论 | 档位 |
|---|---|---|---|
| 作者自称 Jasper Fforde、向电子书读者问好 | text/ch01:10 | 与原文一致 | 已核实为正确 |
| 原书为纸墨印刷优化，靠字体/版式/字号叙述 | text/ch01:10 | 与原文一致 | 已核实为正确 |
| 电子书只能用粗体代表打字机字体 | text/ch01:22 | 与原文一致 | 已核实为正确 |
| 落款 2026 年 9 月 | text/ch01:31 | 与原文一致 | 已核实为正确 |
| "on the next page" 指下一页 Novel kick | text/ch02:1 | 跨章指认正确 | 已核实为正确 |

## 已核实为正确
- 「2026 年 9 月」：`text/ch01_important_note_from_the_author.txt:31` `Jasper Fforde, September 2026`。
- 「on the next page → Novel kick」：`text/ch02_novel_kick.txt:1` `Novel kick`。
- 「required / read aloud / typewriter font / bold」：`text/ch01:19`、`:22` 原文均逐字出现。

## 结论
无阻断、无提示。覆盖 ch01 全章 4/4 块。
