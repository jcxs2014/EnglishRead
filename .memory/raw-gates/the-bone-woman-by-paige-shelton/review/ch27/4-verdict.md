# ch27 R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」；每块过施事三问（谁做的 / 谁的 / 谁说的）；引语逐字对 `text/ch27_chapter_27.txt`。

| 块 | 引语要点 | 中文理解 | 关键词 | 施事三问 | 裁定 |
|---|---|---|---|---|---|
| 1 | Calloway, Verro, and Jenna were there. Tension seemed to fill the air,… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 2 | Jenna rolled the whiteboard next to the desk and transcribed our inter… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 3 | At first, I thought they owned the place, but I couldn’t find any reco… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 4 | There are two dentists up in Sahuarita. All of us around here see one … | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 5 | The bones belonged to people, once with flesh, bones, and a soul. Wilm… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 6 | The shape was unmistakable. Whoever put it together had been patient a… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 7 | I’d looked it up. The kind of piercing that Johnny Clark had below his… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 8 | The tail bones can resemble phalanges, kind of, but they were more rob… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |
| 9 | He knew it would all be so much more difficult to ignore when he was d… | 对：与引语同指 | 均在引语内 | 无倒置：施事与原文一致 | 正确 |

## 汇总

- **阻断 0**。
- **提示 0**。
- **假红 0**。

## 已核实为正确

- 9/9 块引语逐字命中 `text/ch27_chapter_27.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 347/347）。
- 每块四对语义抽核；施事三问未发现倒置或错挂。
- 导航/一句话总结的事实断言与 R1 素读一致。
- 词汇三档例句逐条 `grep -c` 命中本章 text（`check_vocab.py` FAIL 0 / WARN 0）。
- 章号与 H1 `# 27. Chapter 27` 对账通过（`bookform --all` 38/38）。
