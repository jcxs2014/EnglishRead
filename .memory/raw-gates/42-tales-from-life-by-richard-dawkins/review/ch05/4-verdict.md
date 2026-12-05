# ch05 The Antelope’s Tale · R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」，每块过施事三问（谁做的 / 谁的 / 谁说的），数字/专名回 `text/ch05_4_the_antelope_s_tale.txt` 取证。

| 块 | 引语要点 | 中文理解 | 关键词 | 为什么 | 施事三问 | 裁定 |
|---|---|---|---|---|---|---|
| 1 | 海克尔图版六羚羊+水牛/鹿/叉角羚；叉角羚俗称 antelope，与长颈鹿更近 | 对：名与类分开 | 均在引语内 | “先拆名字、再谈结构”判断准确 | 主语 pronghorn；Haeckel 为图版作者 | 正确 |
| 2 | 达尔文性选择=同性争接近异性；阴茎/子宫是性器官但非性选择产物 | 对：划边界 | 均在引语内 | “性器官≠性选择”判断准确 | 说话人=Darwin（Dawkins 转述）；器官为反例 | 正确 |
| 3 | 蜂鸟羽色（雌选）与鹿角（雄斗）都是性选择器官 | 对：两条路径 | 均在引语内 | “性选择名下两机制”判断准确 | 施事=female choice / male–male confrontation，未倒置 | 正确 |
| 4 | 若角是刺杀武器应趋同直形；角多样且螺旋→为展示 | 对：反证 | 均在引语内 | “让预期与事实的落差说话”判断准确 | 主语 horns；we 为推理者 | 正确 |
| 5 | ESS 定义；谋杀非 ESS；受控报复是 ESS | 对：策略比较 | 均在引语内 | “把道德问题改写成策略问题”判断准确 | ESS 概念未误挂到 Darwin；murder/retaliation 为策略名 | 正确 |
| 6 | Thompson 数学家/古典学者/动物学家；重物理数学而非选择压力 | 对：方法边界 | 均在引语内 | 原“他”无着，已补“达尔西·汤普森/汤普森” | 施事=Thompson 援引物理数学；说话人=Dawkins | 正确（原阻断，已修） |
| 7 | 左右+前后生长率差→螺旋角；kudu/screwhorn/bushbuck | 对：几何还原 | 均在引语内 | “同一套参数连续调节”判断准确 | 主语 antelopes/horns；三例为物种名 | 正确 |
| 8 | 鹿角每年脱落、rut 重长；像分叉树，Thompson 看作缺部分的弯曲薄片 | 对：换比喻 | 均在引语内 | “同一形状换生长描述、解释就变”判断准确 | 施事=Thompson 重新描述；antlers 为对象 | 正确 |

## 汇总

- **阻断 1**：块 6 以“他”开头、块内无人名，指代无着 → 已补 D’Arcy Thompson。
- **提示 4（不修）**：Yanomamo 击头决斗、犀牛角对数螺线机制、Lorenz/Maynard Smith 对比、白尾鹿雌鹿偏好，均为选择性精读的取舍；依据见 `3-diff.md`。
- **假红 0**。

## 已核实为正确

- 8/8 块引语逐字命中 `text/ch05_4_the_antelope_s_tale.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 410/410）；块 8 的 `…` 省句经 `verify_fragments_indep.py` 取证 MISS 0。
- 8/8 块四对语义对位；施事三问无倒置、无错挂；块 6 主语已补。
- 概览字符数 10,455 与 `wc -m` 一致；论证结构 6 条证据全部可回原文（32 年/31 年、bighorn skull、Chagnon、Lorenz/Maynard Smith 各 1 处）；可质疑处 3 条均有原文依据（`we’d expect them to assume the same optimal shape`、ESS 段、`I must admit to being puzzled`）。
- 词汇三档 14 条例句逐条 `grep -c` 命中本章 text。
- 章末鹿角“弯曲薄片”与下一章形态学主题相接，未把 ch06 内容写成本章结论。
