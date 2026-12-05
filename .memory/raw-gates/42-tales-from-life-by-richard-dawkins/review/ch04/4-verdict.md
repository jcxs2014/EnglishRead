# ch04 The Tale of Darwin’s Pigeons · R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」，每块过施事三问（谁做的 / 谁的 / 谁说的），数字/专名回 `text/ch04_3_the_tale_of_darwin_s_pigeons.txt` 取证。

| 块 | 引语要点 | 中文理解 | 关键词 | 为什么 | 施事三问 | 裁定 |
|---|---|---|---|---|---|---|
| 1 | Haeckel 借达尔文鸽子回应 Virchow；“现代病理学之父”要求 experiment 作证据 | 对：论战开场 | 均在引语内 | “先把反对意见抬到台面”判断准确 | 施事=Haeckel 回应；Virchow 提出要求；Dawkins 叙述 | 正确 |
| 2 | Virchow 抬高实验是对的，但正落进 Haeckel 圈套；唯一可能的实验证明是人工选择 | 对：转折 | 均在引语内 | “对手要求变成自己论据”判断准确 | 施事=Virchow 抬高 / Haeckel 识破；`played into hands` 方向未倒 | 正确 |
| 3 | 家鸽、turbits、cropper、fantail、owls、tumblers…同出岩鸽 | 对：多对一 | 均在引语内 | “品种名越密，同出一源越有分量”判断准确；说话人为 Haeckel（1879）引达尔文，未误挂 | 施事=Darwin 证明；Haeckel 转述；品种名为被列举者 | 正确 |
| 4 | 130 年玉米实验；1896 年 CG Hopkins 在伊利诺伊大学农业中心启动；Zea mays | 对：可查记录 | 均在引语内 | “从定义变成可查记录”判断准确 | 施事=Hopkins 启动；successive cohorts 延续；研究者测玉米 | 正确 |
| 5 | 人类当选择者时力量无疑；Darwin/Wallace 洞见是不需要人；自然选择=鸽友技艺的无意识等价物 | 对：去掉选择者 | 均在引语内 | “机制保留、选择者被去掉”判断准确 | 施事=Nature itself；Darwin/Wallace 为洞见提出者；pigeon-breeder 为喻体 | 正确 |

## 汇总

- **阻断 0**。
- **提示 4（不修）**：倒挂岩鸽插图、玉米四品系测量细节、孔雀 train 与扇尾鸽之别、Virchow 不信教，均为选择性精读的取舍；依据见 `3-diff.md`。
- **假红 0**。

## 已核实为正确

- 5/5 块引语逐字命中 `text/ch04_3_the_tale_of_darwin_s_pigeons.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 410/410）；块 1 的 `…` 省句经 `verify_fragments_indep.py` 取证 MISS 0。
- 5/5 块四对语义对位；施事三问无倒置、无错挂；Haeckel 1879 引文未被误当成 Dawkins 自己的论断。
- 概览字符数 5,976 与 `wc -m` 一致；论证结构 6 条证据全部可回原文；可质疑处 3 条均有原文依据（`the unconscious, unplanned equivalent`、`a more convincing experimental demonstration`、`seem to have been largely motivated`）。
- 词汇三档 17 条例句逐条 `grep -c` 命中本章 text。
- 章末“性选择两类”转场与 ch05 主题相接，未把下一章内容写成本章结论。
