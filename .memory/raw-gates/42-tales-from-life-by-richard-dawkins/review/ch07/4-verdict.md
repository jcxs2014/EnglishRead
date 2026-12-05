# ch07 The Foram’s Tale · R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」，每块过施事三问（谁做的 / 谁的 / 谁说的），数字/专名回 `text/ch07_6_the_foram_s_tale.txt` 取证。

| 块 | 引语要点 | 中文理解 | 关键词 | 为什么 | 施事三问 | 裁定 |
|---|---|---|---|---|---|---|
| 1 | 受海克尔图启发去牛津博物馆看标本，拿到一袋 Dog’s Bay 沙 | 对：四个动作一条线 | 均在引语内 | “不先定义、把地名问题交给读者”判断准确 | 施事=I（Dawkins）；馆员递沙；Haeckel 为图作者 | 正确 |
| 2 | Praeger 引文：沙白、非石英而是壳、124 种和变种 | 对：颜色→成分→种数 | 均在引语内 | “借引文介绍地点、注意力从白到多”判断准确 | 说话人=Praeger（Dawkins 转引）；Foraminifera 为壳主 | 正确 |
| 3 | Dog’s Bay=Foraminifera City；2024 年 7 月采沙、装罐、显微镜 | 对：从地名到亲手处理 | 均在引语内 | “wild/windy 写野外、jam-jarred 拉回手工”判断准确；`…` 省去 Praeger 原话，不影响本块 | 施事=I 采沙/装罐；显微镜“奖赏”为拟人 | 正确 |
| 4 | 行为造壳乍看惊人；《The Spider’s Tale》论证并不更神奇，只是看来如此 | 对：把惊叹移到观察者 | 均在引语内 | “全章论证枢纽”判断准确；跨篇引用篇名正确（ch30） | 说话人=Dawkins；Spider’s Tale 为作者自己的论证 | 正确 |
| 5 | 现生至少 6,000 种、化石约 40,000 种；寒武纪以来；数量多→识别地层 | 对：规模与用途 | 均在引语内 | “两个数字把规模说清”判断准确 | 主语 forams；`are thought to be` 为谨慎报道 | 正确 |
| 6 | Ticinella primula→早 Albian 111–106 Mya；T. praeticinensis 晚十万年→中 Albian | 对：可操作判据 | 均在引语内 | “同属两个种、时间差显示精度”判断准确 | 施事=钻井者判层；化石种为指示者 | 正确 |

## 汇总

- **阻断 0**。
- **提示 4（不修）**：Praeger 完整引文、wild/windy 天气、十二阶名单、Globotruncana reicheli 间断期，均为选择性精读的取舍；依据见 `3-diff.md`。
- **假红 0**。

## 已核实为正确

- 6/6 块引语逐字命中 `text/ch07_6_the_foram_s_tale.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 410/410）；块 3 的 `…` 省句经 `verify_fragments_indep.py` 取证 MISS 0。
- 6/6 块四对语义对位；施事三问无倒置、无错挂。
- 概览字符数 7,417 与 `wc -m` 一致；`章节定位` 的 `Indexing evolution` 独立行在原文命中 1 次；论证结构 6 条证据全部可回原文；可质疑处 3 条均有原文依据。
- 词汇三档 17 条例句逐条 `grep -c` 命中本章 text。
- 跨章引用 `The Spider’s Tale` 映射 ch30（书内 Chapter 29），篇名正确、未误标章号。
