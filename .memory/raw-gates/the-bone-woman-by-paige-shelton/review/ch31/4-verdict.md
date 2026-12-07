# ch31 R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」；每块过施事三问（谁做的 / 谁的 / 谁说的）；引语逐字对 `text/ch31_chapter_31.txt`。

| 块 | 引语要点 | 中文理解 | 关键词 | 施事三问 | 裁定 |
|---|---|---|---|---|---|
| 1 | THE NIGHT WITH Sonny had been a perfect distraction, but as I stood ne… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 2 | Had someone on the other side of the wall kept Jack away? Had someone … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 3 | I gave one humorless laugh as I realized that I might not only be a pa… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 4 | Who would it be? The man who’d attacked me? If so, where had he been t… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 5 | I didn’t get far before I realized this was a bad idea, but as I scann… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 6 | As I turned to make my way back down the ladder, my eyes landed on som… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 7 | I had slowed down some, particularly when it came to my work. But as I… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 8 | I wasn’t even all that surprised when I went over, landing awkwardly o… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 9 | My humerus, at about the greater tubercle, I was sure. And not only di… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |

## 汇总

- **阻断 0**。
- **提示 0**。
- **假红 0**。

## 已核实为正确

- 9/9 块引语逐字命中 `text/ch31_chapter_31.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 347/347）。
- 每块四对语义抽核；施事三问未发现倒置或错挂。
- 导航/一句话总结的事实断言与 R1 素读一致。
- 词汇三档例句逐条 `grep -c` 命中本章 text（`check_vocab.py` FAIL 0 / WARN 0）。
- 章号与 H1 `# 31. Chapter 31` 对账通过（`bookform --all` 38/38）。

## T3 修复记录

- 本章已修 1 处，逐条改前→改后见 `3-diff.md` 与 `2026-12-07-复核与修复指令.md`；修复后 `chapter.sh` rc=0。

