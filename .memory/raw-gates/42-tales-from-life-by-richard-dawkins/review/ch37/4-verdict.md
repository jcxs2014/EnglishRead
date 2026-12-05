# ch37 The Ammonite’s Tale · R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」，每块过施事三问；数字/专名回 `text/ch37_36_the_ammonite_s_tale.txt` 取证。

| 块 | 引语要点 | 中文理解 | 关键词 | 为什么 | 施事三问 | 裁定 |
|---|---|---|---|---|---|---|
| 1 | 菊石=灭绝头足类；白垩纪末小行星 1–10 万 kph，能量=数十亿广岛 | 对：大尺度灭绝 | 均在引语内 | “量级压住读者、灭绝近必然”判断准确 | 主语 ammonites/asteroid；能量为后果 | 正确 |
| 2 | 壳在边缘生长；最小部分=婴儿壳；下一段=青少年 | 对：壳是自传 | 均在引语内 | “一圈圈加出来”判断准确 | 主语 shell；ammonite 为生长者 | 正确 |
| 3 | 任何软体动物壳=对数螺旋；等步长、直径×常数 | 对：数学核心 | 均在引语内 | “等比扩张、可操作规则”判断准确 | 主语 spiral/diameter；constant 为乘数 | 正确 |
| 4 | 最佳拟合红螺旋叠图；倒数第二环侵占最外层；整条管都如此 | 对：模型贴合+细节 | 均在引语内 | “模型非空想、为 verm 铺垫”判断准确 | 施事=whorl 侵占；Haeckel 为图作者 | 正确 |
| 5 | Flare=管扩张率/对数斜率；菊石 flare 低→转几圈才展开 | 对：卷得紧不紧 | 均在引语内 | “低 flare 所以像螺旋”判断准确 | 主语 flare/tube；ammonites 为例 | 正确 |
| 6 | Spirula 螺环不侵占、彼此分开；像蠕虫；verm=间隙度/蠕虫度 | 对：反例定义 verm | 均在引语内 | “同为卷管、分离即像虫”判断准确 | 主语 whorls；verm 为参数 | 正确 |
| 7 | 后继螺环侧移出平面；spire=侧移率；菊石 spire=0，Turritella 高 | 对：平面 vs 塔 | 均在引语内 | “参数与实物对应”判断准确 | 主语 whorl/spire；Turritella 为示例 | 正确 |
| 8 | 拖鞋帽贝顺序雌雄同体：幼雄→老雌；不稀奇；稀奇的是堆叠 | 对：从壳形转性史 | 均在引语内 | “fornicata 暗示堆叠生活”判断准确 | 主语 limpets；males→females 方向未倒 | 正确 |
| 9 | 所有可能软体动物=立方体内的点；三轴 flare/verm/spire；大部分是数学荒地 | 对：形态空间 | 均在引语内 | “数学存在但生物学不可行”判断准确 | 主语 points/cube；badlands 为空白区 | 正确 |
| 10 | 异形菊石像立方体世界的正统公民后来造反；作者 at a loss 不知怎么谋生 | 对：模型边界 | 均在引语内 | “模型有用但世界更大”判断准确 | 说话人=Dawkins；heteromorphs 为主语 | 正确 |

## 汇总

- **阻断 0**。
- **提示 4（不修）**：1.8 m/1 cm、Raup 年份、拖鞋帽贝阴茎说法、异形菊石类群细节，均为取舍；依据见 `3-diff.md`。
- **假红 0**。

## 已核实为正确

- 10/10 块引语逐字命中 `text/ch37_36_the_ammonite_s_tale.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 410/410）；块 9 的 `…` 省句经 `verify_fragments_indep.py` 取证 MISS 0。
- 10/10 块四对语义对位；施事三问无倒置、无错挂；flare/verm/spire 三参数未互换。
- 概览字符数 11,409 与 `wc -m` 一致；论证结构 9 条证据全部可回原文（mile-high tsunami、unable to verify、billion Hiroshimas、Turritella、Grulke 各命中）；可质疑处 4 条均有原文依据。
- 词汇三档 15 条例句逐条 `grep -c` 命中本章 text。
- 无跨章章号误标；“逃出立方体”仅为作者拟人比喻，未被写成机制。
