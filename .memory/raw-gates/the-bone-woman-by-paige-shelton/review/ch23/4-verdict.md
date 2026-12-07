# ch23 R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」；每块过施事三问（谁做的 / 谁的 / 谁说的）；引语逐字对 `text/ch23_chapter_23.txt`。

| 块 | 引语要点 | 中文理解 | 关键词 | 施事三问 | 裁定 |
|---|---|---|---|---|---|
| 1 | Something inside me knew important information. I hadn’t been able to … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 2 | Inside were four items. A red scarf, a barbeque fork, a gold pendant e… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 3 | Shit,” I uttered, knowing that these items were undoubtedly tied to th… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 4 | She has mental health issues, but the nurse didn’t feel like I had the… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 5 | I thought it might be, and I’m sorry to be the one to break the news t… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 6 | Johnny Clark and his father, George, seem to have fallen off the map. … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 7 | Oh no, wait. I think Johnny had dinner with Wilmot and me one evening.… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 8 | I led the way downstairs. Calloway had grabbed the box and carried it … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 9 | Slowly, as if he was making sure it was all right, he put the hand tha… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 10 | As I watched him make his way up to the counter and order the pie, my … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 11 | His fingers didn’t feel the tiny golden pendant or the chain. He dug a… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 12 | He bit down on the inside of his mouth, just to the point before his m… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |

## 汇总

- **阻断 0**。
- **提示 0**。
- **假红 0**。

## 已核实为正确

- 12/12 块引语逐字命中 `text/ch23_chapter_23.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 347/347）。
- 每块四对语义抽核；施事三问未发现倒置或错挂。
- 导航/一句话总结的事实断言与 R1 素读一致。
- 词汇三档例句逐条 `grep -c` 命中本章 text（`check_vocab.py` FAIL 0 / WARN 0）。
- 章号与 H1 `# 23. Chapter 23` 对账通过（`bookform --all` 38/38）。

## T3 修复记录

- 本章已修 1 处，逐条改前→改后见 `3-diff.md` 与 `2026-12-07-复核与修复指令.md`；修复后 `chapter.sh` rc=0。

