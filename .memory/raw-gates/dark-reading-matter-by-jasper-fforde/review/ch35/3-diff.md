# ch35 R3 对账 / R4 逐块

- 语料：`text/ch35_chapter_13_reservoir_near_the_church_of_st_stephen.txt`（329 字符）
- R1 素读：`1-suread.json` 6 条事实，锚点 6/6（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- 无。R1 的 6 条（标题、不知道命名、他也不知道、当时/现在不重要、存在最重要、TN-3 出处）由 2 块与导航覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。

## R4 逐块（2 块）

- Q1：引语（I had no idea... neither did he）↔ 中文理解/关键词/为什么/提示均对应；`neither did he` 中的「他」未具名，md 未硬安身份。
- Q2：引语（It didn’t matter then, nor now. Its existence is all that was relevant. —TN-3...）↔ 中文理解准确；出处标注与原文一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch35 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch35 片段全命中
