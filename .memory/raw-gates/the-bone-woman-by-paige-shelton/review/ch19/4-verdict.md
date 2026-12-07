# ch19 R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」；每块过施事三问（谁做的 / 谁的 / 谁说的）；引语逐字对 `text/ch19_chapter_19.txt`。

| 块 | 引语要点 | 中文理解 | 关键词 | 施事三问 | 裁定 |
|---|---|---|---|---|---|
| 1 | I WASN’T INVITED TO  talk to Susan. I made it clear to Calloway that i… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 2 | There was no better take on this: I’d been abandoned by my father. Was… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 3 | As I was in the closet, my eyes angled toward the back corner. I neede… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 4 | They looked like interesting enough books, but I could not understand … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 5 | I swallowed the surprise tears and grabbed the item on top of the box.… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 6 | He’d opened a small package on the table and pulled out a dress. I was… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 7 | My father hadn’t been a great parent. He hadn’t had a lot of time to g… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 8 | Sure. Someone found a tooth underneath what was thought to be First Pe… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 9 | Once we got the skeleton out, I could further determine that the man h… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 10 | I didn’t need a few miles under my belt, but the night air smelled ple… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 11 | It’s a javelina,” I said. Wild, piglike creatures with even bigger tee… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 12 | Let’s go back to your place.” I paused. “Do not waste any time wonderi… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |

## 汇总

- **阻断 0**。
- **提示 0**。
- **假红 0**。

## 已核实为正确

- 12/12 块引语逐字命中 `text/ch19_chapter_19.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 347/347）。
- 每块四对语义抽核；施事三问未发现倒置或错挂。
- 导航/一句话总结的事实断言与 R1 素读一致。
- 词汇三档例句逐条 `grep -c` 命中本章 text（`check_vocab.py` FAIL 0 / WARN 0）。
- 章号与 H1 `# 19. Chapter 19` 对账通过（`bookform --all` 38/38）。
