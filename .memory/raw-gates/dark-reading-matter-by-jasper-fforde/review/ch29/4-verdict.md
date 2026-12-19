# ch29 判定表

- R1：8 条素读（`1-suread.json`，锚点 8/8 命中）
- R2：`chapter.sh --json` verdict=ok，2 块，引语 2/2 可核实
- R3/R4：全章 2 块逐块人判；覆盖声明：全章，无跳过

| 断言 | 证据（章:行/区间） | 结论 | 档位 |
|---|---|---|---|
| 「Pump Up the Jam 与 ch04 Mycroft 呼应」 | `grep` text 仅 ch29；ch04 无此曲 | 虚假跨章引用，已删改 | 阻断（已修） |
| 副题 AKA: The 4th Wall Remix | text/ch29:34–88 | 与原文一致 | 已核实为正确 |
| 23 首曲目顺序与艺人 | text/ch29 全篇 | 与原文一致 | 已核实为正确 |
| 末曲 Suzanne（Mark Ronson and Raye） | text/ch29 末段 | 与原文一致 | 已核实为正确 |

## 已核实为正确
- `Dark Reading Matter Playlist / AKA: The 4th Wall Remix`：text/ch29 开头。
- 取证命令：`/usr/bin/grep -rn "Pump Up the Jam" notes/books/mystery-thriller/dark-reading-matter-by-jasper-fforde/text` → 仅 `ch29_chap29.txt:55`；退出码 0。
- `“Suzanne” - Mark Ronson and Raye`：text/ch29 末尾。

## 结论
阻断 1（已修）。覆盖 ch29 全章 2/2 块。
