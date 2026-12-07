# ch36 R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」；每块过施事三问（谁做的 / 谁的 / 谁说的）；引语逐字对 `text/ch36_chapter_36.txt`。

| 块 | 引语要点 | 中文理解 | 关键词 | 施事三问 | 裁定 |
|---|---|---|---|---|---|
| 1 | I POINTED. “IT’S ONE  femur, twelve tibias, ten fibulas, lots of foot … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 2 | Sonny had been amazing, there for me at every turn. I was healing quic… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 3 | Then Sonny made sure I was comfortable in my own bed. He’d proceeded t… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 4 | A note dated 1977 also came with the bones.” I picked up the yellow pi… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 5 | Considering all the clues, I think that the church was used as a makes… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 6 | Sonny set the femur back into the box. He pushed up his glasses and pe… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 7 | But maybe giving them this moment is good. We don’t know who they foug… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 8 | There could be no argument that we’d become close very quickly, and me… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 9 | Though some might live in fear of people leaving them after their fath… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 10 | I put the bones away and tapped the top of the box. It wasn’t much, bu… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |

## 汇总

- **阻断 0**。
- **提示 0**。
- **假红 0**。

## 已核实为正确

- 10/10 块引语逐字命中 `text/ch36_chapter_36.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 347/347）。
- 每块四对语义抽核；施事三问未发现倒置或错挂。
- 导航/一句话总结的事实断言与 R1 素读一致。
- 词汇三档例句逐条 `grep -c` 命中本章 text（`check_vocab.py` FAIL 0 / WARN 0）。
- 章号与 H1 `# 36. Chapter 36` 对账通过（`bookform --all` 38/38）。

## T3 修复记录

- 本章已修 1 处，逐条改前→改后见 `3-diff.md` 与 `2026-12-07-复核与修复指令.md`；修复后 `chapter.sh` rc=0。

