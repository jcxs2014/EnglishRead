# ch26 The Sponge’s Tale · R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」，每块过施事三问；数字/专名回 `text/ch26_25_the_sponge_s_tale.txt` 取证。

| 块 | 引语要点 | 中文理解 | 关键词 | 为什么 | 施事三问 | 裁定 |
|---|---|---|---|---|---|---|
| 1 | 柯尔律治听科学讲座扩充比喻；海绵比喻近陈词滥调（揩油/求知/打湿海绵） | 对：语言开场 | 均在引语内 | “两处都是语言问题”判断准确 | 说话人=Dawkins；Coleridge 为轶事人物 | 正确 |
| 2 | “软海绵”来自 spongin（与胶原相关），弹性骨架常由钙/硅骨针加固 | 对：拆“软”的印象 | 均在引语内 | “三步拆开后不再软”判断准确 | 主语 spongin/spicules；矿物为加固者 | 正确 |
| 3 | Sycurus primitivus 2–7 cm，体壁剖开，中空、顶部 osculum、像花瓶 | 对：简单样本 | 均在引语内 | “洗澡玩笑把日常尺度与标本并置”判断准确 | 主语 sponge；Haeckel 为绘图/命名者 | 正确 |
| 4 | 基部固着；无肠/脑/神经/器官；体壁遍布 ostia，故名 Porifera | 对：四个“没有” | 均在引语内 | “没有器官与结构复杂同时成立”判断准确 | 主语 sponges；Porifera 为门名 | 正确 |
| 5 | 内壁细胞有鞭毛，酷似领鞭虫，连漏斗都有；称 choanocytes | 对：同源揭示 | 均在引语内 | “亲缘与功能双重证据”判断准确 | 主语 choanocytes；choanoflagellates 为参照 | 正确 |
| 6 | 大海绵加厚体壁、增加领细胞腔；腔室经管道连 ostia 与中央腔 | 对：简单结构复杂化 | 均在引语内 | “需要—办法—结果三步”判断准确 | 主语 body wall/cavities；tubes 为连接 | 正确 |
| 7 | 海克尔命名；属名多次改、今皆不用；种名 primitive 顽固保留；它什么意思 | 对：转向词义 | 均在引语内 | “名字惰性比分类修正更持久”判断准确 | 施事=Haeckel 命名/改属名；specific name 保留 | 正确 |
| 8 | 从不说 lower/higher/evolutionary scale；Old Oak Tree 清理概念；Ctenophore 再谈；primitive 应被怀疑 | 对：立场宣言 | 均在引语内 | “科学可供比喻，但这个比喻误导”判断准确 | 说话人=Dawkins；Coleridge 首尾回扣 | 正确 |

## 汇总

- **阻断 0**。
- **提示 1（不修）**：Euplectella 图版位置细节；另 `可质疑处 1` 已保留“非所有海绵细胞都是领细胞”的限定。
- **假红 0**。

## 已核实为正确

- 8/8 块引语逐字命中 `text/ch26_25_the_sponge_s_tale.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 410/410）。
- 8/8 块四对语义对位；施事三问无倒置、无错挂。
- 概览字符数 5,190 与 `wc -m` 一致；论证结构 8 条证据全部可回原文（colonies of choanoflagellates、not all sponge cells、Sycetta、doggedly 各命中）；可质疑处 3 条均有原文依据。
- 词汇三档 13 条例句逐条 `grep -c` 命中本章 text。
- 跨章引用 `The Old Oak Tree’s Tale` → ch27、`The Ctenophore’s Tale` → ch28、`The Choanoflagellate’s Tale` → ch19，篇名与顺序正确。
