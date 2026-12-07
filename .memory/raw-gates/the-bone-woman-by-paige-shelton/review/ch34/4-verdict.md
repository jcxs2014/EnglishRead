# ch34 R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」；每块过施事三问（谁做的 / 谁的 / 谁说的）；引语逐字对 `text/ch34_chapter_34.txt`。

| 块 | 引语要点 | 中文理解 | 关键词 | 施事三问 | 裁定 |
|---|---|---|---|---|---|
| 1 | I HAD NO IDEA  how much time had passed, but when I woke up, we were o… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 2 | George blinked away what I thought might turn into more tears. “Hazel,… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 3 | I … he had to be disciplined for stealing, didn’t he? I disciplined hi… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 4 | I think I’m going to keep it for a while. You need to grow up a little… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 5 | George continued. “He thought Silas would like it the best, but he did… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 6 | We buried him right over there.” Johnny nodded. “Wilmot said he’d neve… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 7 | That, and if Wilmot is alive, he needs to know the kind of pain he put… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 8 | He’d mentioned that the bats had scared him before. I counted on it ha… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 9 | With my good arm, I reached into the opposite side back pocket of my j… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 10 | I knew exactly where to look, and my eyes caught the disappearing ratt… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 11 | Everyone thinks this is called a tracheostomy, but that’s not the righ… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 12 | I didn’t argue with him, ask him why he didn’t want to come into town.… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |

## 汇总

- **阻断 0**。
- **提示 0**。
- **假红 0**。

## 已核实为正确

- 12/12 块引语逐字命中 `text/ch34_chapter_34.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 347/347）。
- 每块四对语义抽核；施事三问未发现倒置或错挂。
- 导航/一句话总结的事实断言与 R1 素读一致。
- 词汇三档例句逐条 `grep -c` 命中本章 text（`check_vocab.py` FAIL 0 / WARN 0）。
- 章号与 H1 `# 34. Chapter 34` 对账通过（`bookform --all` 38/38）。

## T3 修复记录

- 本章已修 2 处，逐条改前→改后见 `3-diff.md` 与 `2026-12-07-复核与修复指令.md`；修复后 `chapter.sh` rc=0。

