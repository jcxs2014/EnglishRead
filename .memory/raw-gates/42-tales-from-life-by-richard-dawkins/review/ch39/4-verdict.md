# ch39 The Copepod’s Tale · R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」，每块过施事三问；数字/专名回 `text/ch39_38_the_copepod_s_tale.txt` 取证。

| 块 | 引语要点 | 中文理解 | 关键词 | 为什么 | 施事三问 | 裁定 |
|---|---|---|---|---|---|---|
| 1 | 海克尔桡足图版成为整部 Art Forms in Nature 的象征；羽毛突起/须状触角似为缓慢漂流而生 | 对：审美转功能 | 均在引语内 | “以图带论、审美与功能交接”判断准确 | 主语 picture/creatures；Haeckel 为图作者 | 正确 |
| 2 | 约一半桡足类寄生；Robert May“所有物种都是昆虫”；作者补“所有个体都是桡足类” | 对：用玩笑讲数量 | 均在引语内 | “改写名言、夸张有分寸”判断准确 | 引语说话人=May；Dawkins 改写 | 正确 |
| 3 | 全球估计 >10^21（thousand billion billion）；海洋食物链第二环节；能量由光子/光合作用驱动 | 对：数字+能量流程 | 均在引语内 | “数字不是噱头、是生态位置的结果”判断准确 | 主语 copepods/photons；photosynthesis 为捕获者 | 正确 |
| 4 | 种群生态学家说食物链环节“为了被吃”；作者说视角错；自然选择偏爱不被吃掉的个体 | 对：反目的论 | 均在引语内 | “因果倒回来：不是为被吃而是尽量不被吃”判断准确 | 主语 natural selection；copepods 为受益者 | 正确 |

## 汇总

- **阻断 0**。
- **提示 3（不修）**：plankton 词源/淡水海水分布、绿叶与海洋光合作用分摊、食物链终到鲸，均为取舍；依据见 `3-diff.md`。
- **假红 0**。

## 已核实为正确

- 4/4 块引语逐字命中 `text/ch39_38_the_copepod_s_tale.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 410/410）。
- 4/4 块四对语义对位；施事三问无倒置、无错挂；“自然选择偏爱不被吃者”方向未倒。
- 概览字符数 2,289 与 `wc -m` 一致；论证结构 5 条证据全部可回原文（thousand billion billion、Pop ecologists、would not have been far wrong、Art Forms in Nature 各命中）；可质疑处 3 条均有原文依据。
- 词汇三档 13 条例句逐条 `grep -c` 命中本章 text。
- `Art Forms in Nature` 为图集名，未误当本书章节。
