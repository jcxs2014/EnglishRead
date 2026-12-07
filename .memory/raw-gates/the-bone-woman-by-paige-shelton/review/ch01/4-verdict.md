# ch01 R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」；每块过施事三问（谁做的 / 谁的 / 谁说的）；引语逐字对 `text/ch01_chapter_1.txt`。

| 块 | 引语要点 | 中文理解 | 关键词 | 施事三问 | 裁定 |
|---|---|---|---|---|---|
| 1 | I knew how to sift through the desert’s ingredients, how to find thing… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 2 | That day, someone had brought in a mountain lion. Later, after he’d ch… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 3 | Almost thirty years had passed since that day—it was so long ago that … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 4 | Used to the occasional middle of the night interruption, either someon… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 5 | The bones had been posed, using wire, sticks, pieces of wood, and prob… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 6 | Okay, well, I can say with reasonable surety that the limbs were disar… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 7 | There was something else in Calloway’s tone now. I studied the skeleto… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 8 | My pulse was beating in my ears. “It’s been posed to look like a coyot… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 9 | Stuck in between the first and second fingers that had been curled und… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 10 | Yeah,” she sheriff said. “Wilmot carried one of those bones around wit… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 11 | His story was part of how I had been given my nickname. My fascination… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 12 | Your father, Hazel … there were rumors, things he did. Different sorts… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 13 | My knee-jerk answer was “No,” but as the moments ticked by and the sun… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 14 | His eyes propelled open, and he gasped. His sleep had been bloated wit… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 15 | But no matter what, he was going to finish what had been set in motion… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |

## 汇总

- **阻断 0**。
- **提示 0**。
- **假红 0**。

## 已核实为正确

- 15/15 块引语逐字命中 `text/ch01_chapter_1.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 347/347）。
- 每块四对语义抽核；施事三问未发现倒置或错挂。
- 导航/一句话总结的事实断言与 R1 素读一致。
- 词汇三档例句逐条 `grep -c` 命中本章 text（`check_vocab.py` FAIL 0 / WARN 0）。
- 章号与 H1 `# 01. Chapter 1` 对账通过（`bookform --all` 38/38）。

## T3 修复记录

- 本章已修 2 处，逐条改前→改后见 `3-diff.md` 与 `2026-12-07-复核与修复指令.md`；修复后 `chapter.sh` rc=0。

