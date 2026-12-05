# ch00 Prologue · R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」，每块过施事三问（谁做的 / 谁的 / 谁说的），数字/专名回 `text/ch00_prologue.txt` 取证。

| 块 | 引语要点 | 中文理解 | 关键词 | 为什么 | 施事三问 | 裁定 |
|---|---|---|---|---|---|---|
| 1 | 中世纪 bestiary 三类动物混杂、文字几乎全不真实 | 对：三类无界线 | 均在引语内 | “先替读者把疑虑说完”与原文 `almost entirely untrue but that wasn’t the point` 相符 | 主语 bestiaries；作者为转述者 | 正确 |
| 2 | 旧集重点在道德/寓意；本书求真；相似处两点 | 对：先破后立 | 均在引语内 | “事实是底线、寓言是方法”判断准确 | 说话人=Dawkins；`our mediaeval forebears` 指旧集 | 正确 |
| 3 | 第一点：不止于事实，引出达尔文式而非道德的教训 | 对：两个 Not…but… | 均在引语内 | “方法论核心/切断劝善联想”有 `heavens, no!` 支撑 | 施事=Dawkins 讲教训；`a particular animal happens to teach` | 正确 |
| 4 | 第二点：走进“Here be Dragons”地带，但只用真实动物 | 对：真动物比传说怪 | 均在引语内 | “反用古地图警示语”判断准确 | 施事=Dawkins 选择/处理；神话动物为被否定项 | 正确 |
| 5 | 《祖先的故事》乔叟式朝圣、向过去行军、起点现在/终点生命起源 | 对：前作体例 | 均在引语内 | “Tales 体例其来有自”与原文 `follows the precedent` 相符 | 施事=Dawkins 与 Yan Wong；现代人为首批朝圣者 | 正确 |
| 6 | 本书线索不同：海克尔精美生物画 | 对：替换旧集两缺陷 | 均在引语内 | “判断—排除—替换”结构判断准确 | 施事=Haeckel 作画；Dawkins 为本书作者 | 正确 |

## 汇总

- **阻断 0**。
- **提示 3（不修）**：四十个会合点/40 亿年、每则 Tale 的“装置”性质、鹧鸪与母狮完整译文，均为选择性精读的取舍；依据见 `3-diff.md`。
- **假红 0**。

## 已核实为正确

- 6/6 块引语逐字命中 `text/ch00_prologue.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 410/410）。
- 6/6 块四对语义对位；施事三问无倒置、无错挂。
- 概览字符数 6,190 与 `wc -m` 一致；论证结构 6 条证据全部可回原文（59 Tales 见 `:33`，蚱蜢/袋鼹见同段）；可质疑处 3 条均有原文依据（`such gems as`、`world-class`、`or sincerely aspires to be, factual`）。
- 词汇三档 15 条例句逐条 `grep -c` 命中本章 text。
- 章号：Prologue 无编号、md 编 `ch00`，与全库“阅读顺序编号”约定一致。
