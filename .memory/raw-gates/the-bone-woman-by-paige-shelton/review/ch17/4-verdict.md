# ch17 R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」；每块过施事三问（谁做的 / 谁的 / 谁说的）；引语逐字对 `text/ch17_chapter_17.txt`。

| 块 | 引语要点 | 中文理解 | 关键词 | 施事三问 | 裁定 |
|---|---|---|---|---|---|
| 1 | THE SUN WAS low on the horizon by the time I left Graham’s setup. On t… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 2 | I knew they’d lived in the mountains, off the land, in a cabin Wilmot’… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 3 | Before the diner had become a stronghold, other restaurants fed locals… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 4 | I’d once told Calloway that Chris was a waste of a badge. I do feel li… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 5 | I nodded. Had I said anything to Verro or Jenna that might compromise … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 6 | If I’ve learned anything at all, it’s to listen to my intuition, and m… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 7 | Okay, okay,” Jeff said. “Let me start from the beginning. So, I had ta… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 8 | Shoot, I’m the one who got everyone together for the class. I didn’t l… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 9 | It was only about the sixth or maybe seventh class or so. I was runnin… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 10 | There was a lot of blood, everywhere. My eyes went from person to pers… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 11 | I never saw him do it, but I figured it was Silas who brought the thin… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 12 | Claire and I were in Tucson a few years back. We came upon a homeless … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 13 | Jeff looked at me again. “I saw her not long ago. She’s still around. … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 14 | How big was this black hole in my memory? I didn’t remember Aunt Susan… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 15 | Yeah. Silas said something like he hated us all and would kill us befo… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |

## 汇总

- **阻断 0**。
- **提示 0**。
- **假红 0**。

## 已核实为正确

- 15/15 块引语逐字命中 `text/ch17_chapter_17.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 347/347）。
- 每块四对语义抽核；施事三问未发现倒置或错挂。
- 导航/一句话总结的事实断言与 R1 素读一致。
- 词汇三档例句逐条 `grep -c` 命中本章 text（`check_vocab.py` FAIL 0 / WARN 0）。
- 章号与 H1 `# 17. Chapter 17` 对账通过（`bookform --all` 38/38）。
