# ch06 R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」；每块过施事三问（谁做的 / 谁的 / 谁说的）；引语逐字对 `text/ch06_chapter_6.txt`。

| 块 | 引语要点 | 中文理解 | 关键词 | 施事三问 | 裁定 |
|---|---|---|---|---|---|
| 1 | I FLIPPED THE LIGHTS  on inside my lab, the space that had once been W… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 2 | This evening, as I looked around the lab, I tried to remember more, ma… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 3 | I had no idea why he’d landed in that tree just over a year ago, and I… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 4 | Seriously, what do you think is going on out there, Jack?” I asked, an… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 5 | The noises that came next melded together—snaps, rustles, and then a t… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 6 | From a better distance, he hid behind a clutch of cacti and watched as… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |

## 汇总

- **阻断 0**。
- **提示 0**。
- **假红 0**。

## 已核实为正确

- 6/6 块引语逐字命中 `text/ch06_chapter_6.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 347/347）。
- 每块四对语义抽核；施事三问未发现倒置或错挂。
- 导航/一句话总结的事实断言与 R1 素读一致。
- 词汇三档例句逐条 `grep -c` 命中本章 text（`check_vocab.py` FAIL 0 / WARN 0）。
- 章号与 H1 `# 06. Chapter 6` 对账通过（`bookform --all` 38/38）。

## T3 修复记录

- 本章已修 3 处，逐条改前→改后见 `3-diff.md` 与 `2026-12-07-复核与修复指令.md`；修复后 `chapter.sh` rc=0。

