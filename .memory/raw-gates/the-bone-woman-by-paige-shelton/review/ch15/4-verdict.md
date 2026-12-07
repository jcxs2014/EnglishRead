# ch15 R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」；每块过施事三问（谁做的 / 谁的 / 谁说的）；引语逐字对 `text/ch15_chapter_15.txt`。

| 块 | 引语要点 | 中文理解 | 关键词 | 施事三问 | 裁定 |
|---|---|---|---|---|---|
| 1 | I’d taken shortcuts through The Wild lots of times, but I’d never atte… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 2 | When I thought about my father, the pain of his disappearance would so… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 3 | Except for a hint of blood in the back of my mind, bold and red. I did… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 4 | I had a faint picture in my mind of Danielle Harold. One memory was ma… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 5 | No, I just parked it up there by some caves, on an elevated ridge. I w… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |

## 汇总

- **阻断 0**。
- **提示 0**。
- **假红 0**。

## 已核实为正确

- 5/5 块引语逐字命中 `text/ch15_chapter_15.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 347/347）。
- 每块四对语义抽核；施事三问未发现倒置或错挂。
- 导航/一句话总结的事实断言与 R1 素读一致。
- 词汇三档例句逐条 `grep -c` 命中本章 text（`check_vocab.py` FAIL 0 / WARN 0）。
- 章号与 H1 `# 15. Chapter 15` 对账通过（`bookform --all` 38/38）。

## T3 修复记录

- 本章已修 1 处，逐条改前→改后见 `3-diff.md` 与 `2026-12-07-复核与修复指令.md`；修复后 `chapter.sh` rc=0。

