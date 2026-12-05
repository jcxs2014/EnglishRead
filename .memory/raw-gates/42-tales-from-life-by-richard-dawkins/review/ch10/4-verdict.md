# ch10 The Worm’s Tale · R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」，每块过施事三问（谁做的 / 谁的 / 谁说的），数字/专名回 `text/ch10_9_the_worm_s_tale.txt` 取证。

| 块 | 引语要点 | 中文理解 | 关键词 | 为什么 | 施事三问 | 裁定 |
|---|---|---|---|---|---|---|
| 1 | “worm”极不精确；林奈建 vermes 收一切细长无脊柱之物 | 对：先拆词 | 均在引语内 | “worm 是方便说法、非亲缘群”判断准确 | 施事=Linnaeus 建 vermes；Dawkins 叙述 | 正确 |
| 2 | 误导我们与海克尔的是分节；趋同的是分节而非担轮幼虫；环节动物非节肢动物近亲 | 对：翻案 | 均在引语内 | “把自己写进受骗者名单”判断准确 | 施事=segmentation 趋同；we/Haeckel 被误导 | 正确 |
| 3 | 蜈蚣/蛇/环节动物=模块化如火车；蛇骨分节完美 | 对：火车类比 | 均在引语内 | “用列车讲 body plan”判断准确 | 主语 segmented animal；train 为喻体 | 正确 |
| 4 | 每节自带排泄器官/肌肉/血管；蚯蚓五对假心；多毛类成对刚毛 | 对：模块清单 | 均在引语内 | “模块从比喻变成可数器官”判断准确 | 主语 every segment；earthworm/polychaete 为例 | 正确 |
| 5 | Eunice/Palola viridis 分布于萨摩亚/汤加/斐济；1854 年 Gill 牧师信 | 对：钉在海域+转场 | 均在引语内 | “换见证人、作者退到幕后”判断准确 | 施事=Gill 写信；Dawkins 转交话头 | 正确 |
| 6 | Palolo Worm 多指 Eunice viridis；可脱落 epitoke 与前段 atoke 等长；装满精子或卵 | 对：解剖收窄 | 均在引语内 | “名字→结构→繁殖层层收窄”判断准确 | 主语 the worm；epitoke 装配子 | 正确 |
| 7 | 1989 年造“Evolution of Evolvability”；谱系变得更会演化，区别于个体更会生存 | 对：层级切换 | 均在引语内 | “变好的单位从个体变谱系”判断准确 | 施事=Dawkins 造词；lineages 为变好单位 | 正确 |
| 8 | 可演化性是纲/门等大类群的属性；clade 由 Huxley 1957 年造，希腊语“枝” | 对：术语归位 | 均在引语内 | “把可演化性安放在分类群上”判断准确 | 施事=Huxley 造 clade；clade 为属性载体 | 正确 |
| 9 | 海星胚胎学把突变镜像到五腕；若一腕等四腕逐一赶上会慢很多 | 对：时间账 | 均在引语内 | “约束让一次变化五处同时生效”判断准确 | 主语 starfish embryology；mutation 为被镜像者 | 正确 |
| 10 | 走向胚胎学的更高层次选择：偏爱省时约束；clade 更会演化、个体更会生存 | 对：全章收束 | 均在引语内 | “机制+范围压进一句”判断准确 | 施事=选择偏爱 constraints；clades/individuals 分层 | 正确 |

## 汇总

- **阻断 0**。
- **提示 4（不修）**：5 米纽虫、Brenner/C. elegans、达尔文抓甲虫、Gill 完整信文，均为选择性精读的取舍；依据见 `3-diff.md`。
- **假红 0**。

## 已核实为正确

- 10/10 块引语逐字命中 `text/ch10_9_the_worm_s_tale.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 410/410）；块 5 的 `…` 省句经 `verify_fragments_indep.py` 取证 MISS 0。
- 10/10 块四对语义对位；施事三问无倒置、无错挂；`Evolution of Evolvability`（Dawkins, 1989）与 `clade`（Huxley, 1957）归属正确。
- 概览字符数 19,918 与 `wc -m` 一致；论证结构 6 条证据全部可回原文（prior assumption、palate-cleanser、group selection 各 1 处）；可质疑处 3 条均有原文依据。
- 词汇三档 26 条例句逐条 `grep -c` 命中本章 text。
- 块 7 的 `1989.My` 粘连为原文形态，非 md 误植；回指后续 Tale 未错标章号。
