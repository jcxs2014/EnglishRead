# ch19 The Choanoflagellate’s Tale · R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」，每块过施事三问；数字/专名回 `text/ch19_18_the_choanoflagellate_s_tale.txt` 取证。

| 块 | 引语要点 | 中文理解 | 关键词 | 为什么 | 施事三问 | 裁定 |
|---|---|---|---|---|---|---|
| 1 | 领鞭虫细胞=长鞭从漏斗伸出；choane 漏斗/flagellum 鞭；部分自由游泳、部分群体固着 | 对：词根+形态 | 均在引语内 | “名称有画面、后文术语不悬空”判断准确 | 主语 choanoflagellate；Haeckel 为绘图者 | 正确 |
| 2 | 鞭毛内 11 微管：2 中央、9 外围双联体；9+2 普遍→继承自远祖；精子尾部同 | 对：结构→推论 | 均在引语内 | “可数结构→不可见推论→熟悉例交叉验证”判断准确 | 主语 microtubules/sperm；ancestor 为推论对象 | 正确 |
| 3 | 纤毛=微型鞭毛；遍布动物/原生生物；纤毛虫；看 Stentor | 对：概念连接+图版 | 均在引语内 | “以图带论”判断准确 | 主语 cilia/ciliates；Stentor 为图例 | 正确 |
| 4 | cilium=睫毛；supercilium=眉毛；挑眉最 supercilious | 对：词源玩笑 | 均在引语内 | “把纤毛放回身体与表情”判断准确 | 说话人=Dawkins；词源链 cilium→supercilium→supercilious | 正确 |

## 汇总

- **阻断 0**。
- **提示 3**：取食机制未展开、纤毛/鞭毛差异未展开（`可质疑处 2` 已提醒）、supercilium 旁白；另 **提示 1** 已修（“2+9”→“9+2”）。
- **假红 0**。

## 已核实为正确

- 4/4 块引语逐字命中 `text/ch19_18_the_choanoflagellate_s_tale.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 410/410）。
- 4/4 块四对语义对位；施事三问无倒置、无错挂；9+2 结构数字（11/2/9）未错。
- 概览字符数 1,976 与 `wc -m` 一致；论证结构 5 条证据全部可回原文；可质疑处 3 条均有原文依据（`certainly`、`miniature flagella`、supercilium 段）。
- 词汇三档 13 条例句逐条 `grep -c` 命中本章 text（`propellor` 为原文拼写）。
- 工具章定位正确，未把后文章节内容提前写成本章结论。
