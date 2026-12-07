# ch29 R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」；每块过施事三问（谁做的 / 谁的 / 谁说的）；引语逐字对 `text/ch29_chapter_29.txt`。

| 块 | 引语要点 | 中文理解 | 关键词 | 施事三问 | 裁定 |
|---|---|---|---|---|---|
| 1 | The ruts and divots kept me holding on tight as Calloway kept the Taho… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 2 | But I had heard about the red dirt. And the boulder was at the foot of… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 3 | The dirt was stirred up, as if it had been dug recently.… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 4 | There was nothing inside the hole. It wasn’t six feet deep, but maybe … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 5 | I looked down toward the old shack where George and Johnny Clark had l… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 6 | I think it’s always been like this.” Calloway looked at me. “Hazel, wh… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 7 | It took some courage to speak the words. I didn’t like the thoughts I … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 8 | Finally, I said, “Or mine did.… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |

## 汇总

- **阻断 0**。
- **提示 0**。
- **假红 0**。

## 已核实为正确

- 8/8 块引语逐字命中 `text/ch29_chapter_29.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 347/347）。
- 每块四对语义抽核；施事三问未发现倒置或错挂。
- 导航/一句话总结的事实断言与 R1 素读一致。
- 词汇三档例句逐条 `grep -c` 命中本章 text（`check_vocab.py` FAIL 0 / WARN 0）。
- 章号与 H1 `# 29. Chapter 29` 对账通过（`bookform --all` 38/38）。

## T3 修复记录

- 本章已修 3 处，逐条改前→改后见 `3-diff.md` 与 `2026-12-07-复核与修复指令.md`；修复后 `chapter.sh` rc=0。

