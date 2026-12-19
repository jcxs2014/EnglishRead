# ch29 R3 对账 / R4 逐块

- 语料：`text/ch29_chap29.txt`（925 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- 无。R1 的 23 首曲目全部在 2 块中完整列出（导航/总结亦标明共二十三首）。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [阻断·已修] 导航、Q1 提示、Q2 为什么这样写、一句话总结四处称「Pump Up the Jam」曾在 ch04 被 Mycroft 当作科学灵感来源 / 在书中被提过。取证：`/usr/bin/grep -rn "Pump Up the Jam" <book>/text` 仅命中 `ch29_chap29.txt`；ch04 无此曲。已改写为不依赖该虚假跨章引用的说法（混搭对照 / 下一块还会出现该曲）。

## R4 逐块（2 块）

- Q1：引语列出副题与前半曲目；中文理解、关键词反复核 12 首曲目/艺人顺序与拼写（Puccini→De-Phazz→Gilbert O’Sullivan→Grace Jones→Harry Nilsson→Enigma→The Winstons→Dean Friedman→Daphne Willis and Lònis→Vivaldi→Louis Armstrong→Chicago）一致。
- Q2：引语列出后半曲目；中文理解逐首核对（Matt Monro 起，至 Mark Ronson and Raye "Suzanne"）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch29 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch29 片段全命中
