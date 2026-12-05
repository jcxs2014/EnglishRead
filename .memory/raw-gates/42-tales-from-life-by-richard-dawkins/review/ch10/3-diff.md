# ch10 The Worm’s Tale · R3 漏/编/错对账

- 语料：`text/ch10_9_the_worm_s_tale.txt`（19,918 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：10 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 作者学生时代与同学在苏格兰海岸找到 5 米长的 Lineus longissimus（纽虫） | `text/ch10_9_the_worm_s_tale.txt:817` 附近 | 提示（取舍）：章首个人轶事，未承载“worm 词义不精确/分节模块”的论证 | 不修 |
| L2 | Sydney Brenner 选秀丽隐杆线虫 C. elegans 作神经系统遗传学实验动物 | 同文件 `:1451` 附近 | 提示（取舍）：线虫作为“虫”的现代研究代表，属背景 | 不修 |
| L3 | 达尔文抓甲虫：两手各一只，看见第三种，把一只塞进嘴里腾手 | 同文件 `:19566` 附近 | 提示（取舍）：`论证脉络` 已点名“达尔文抓甲虫的故事”，未设块；属章末轶事 | 不修 |
| L4 | 1854 年 Gill 牧师信的完整见证词（独木舟、篮子捞取、节日） | 同文件 Palolo 段 | 提示（取舍）：块 5 只引到“hand over to the letter”，块 6 补解剖；完整信文未录 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。5 米、1854、1989、1957、五对“假心”、蛇骨上百节、epitoke/atoke 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - `What misled us, and Haeckel before us` 的受骗方向正确：环节动物与节肢动物的分节是趋同，不是近亲。
  - `Evolution of Evolvability` 的提出者与年份（Dawkins, 1989）、`clade` 的提出者与年份（Julian Huxley, 1957）均正确。
  - 块 7 引语 `1989.My` 无空格，经查原文即如此（epub 提取粘连），非 md 误植。

## 四、跨章/跨块核对

- 章号：书内 Chapter 9 ↔ md `ch10`，H1 `# 09. The Worm’s Tale`，偏移 +0。
- 前后指认：`The Worm’s Tale` 与 `The Spider’s Tale` 的互文在 ch30；本章只提“后面两则 Tale”，未错标章号。
- 数字：5 米、1854、1989、1957、五对、上百节均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch10 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
