# ch22 R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」；每块过施事三问（谁做的 / 谁的 / 谁说的）；引语逐字对 `text/ch22_chapter_22.txt`。

| 块 | 引语要点 | 中文理解 | 关键词 | 施事三问 | 裁定 |
|---|---|---|---|---|---|
| 1 | THE NEXT FORTY-EIGHT hours would be crucial for Jerry, but the medical… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 2 | I should have called Calloway or told Verro or Jenna right off, but so… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 3 | Based upon the artistic embellishments on the coffins, I had to decons… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 4 | I was convinced he was guilty, so I could not allow him to go free. I … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 5 | I loved what I did, but I truly believed that more needed to be done, … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 6 | I was completely exhausted, but I had a box to open.… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |

## 汇总

- **阻断 0**。
- **提示 0**。
- **假红 0**。

## 已核实为正确

- 6/6 块引语逐字命中 `text/ch22_chapter_22.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 347/347）。
- 每块四对语义抽核；施事三问未发现倒置或错挂。
- 导航/一句话总结的事实断言与 R1 素读一致。
- 词汇三档例句逐条 `grep -c` 命中本章 text（`check_vocab.py` FAIL 0 / WARN 0）。
- 章号与 H1 `# 22. Chapter 22` 对账通过（`bookform --all` 38/38）。
