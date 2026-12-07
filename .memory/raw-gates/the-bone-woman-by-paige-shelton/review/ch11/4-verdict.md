# ch11 R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」；每块过施事三问（谁做的 / 谁的 / 谁说的）；引语逐字对 `text/ch11_chapter_11.txt`。

| 块 | 引语要点 | 中文理解 | 关键词 | 施事三问 | 裁定 |
|---|---|---|---|---|---|
| 1 | I BAGGED THE BOOT  for later contemplation and left the gun and hat at… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 2 | The cup of the valley held a field of giant satellite dishes, illumina… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 3 | That’s where I get a little lost with this stuff. I mean, it’s fascina… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 4 | I felt my breath hitch a little. Of course, I knew what he was talking… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 5 | I stared at him for a long moment, wondering at what point the shift h… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 6 | It was late enough now. He could stay in the shadows as he made his wa… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 7 | He was good with tools. He was good with any knife. If this old lady t… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |

## 汇总

- **阻断 0**。
- **提示 0**。
- **假红 0**。

## 已核实为正确

- 7/7 块引语逐字命中 `text/ch11_chapter_11.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 347/347）。
- 每块四对语义抽核；施事三问未发现倒置或错挂。
- 导航/一句话总结的事实断言与 R1 素读一致。
- 词汇三档例句逐条 `grep -c` 命中本章 text（`check_vocab.py` FAIL 0 / WARN 0）。
- 章号与 H1 `# 11. Chapter 11` 对账通过（`bookform --all` 38/38）。
