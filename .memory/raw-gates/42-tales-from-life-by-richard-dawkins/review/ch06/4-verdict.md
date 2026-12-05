# ch06 The Lizard’s Tale · R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」，每块过施事三问（谁做的 / 谁的 / 谁说的），数字/专名回 `text/ch06_5_the_lizard_s_tale.txt` 取证。

| 块 | 引语要点 | 中文理解 | 关键词 | 为什么 | 施事三问 | 裁定 |
|---|---|---|---|---|---|---|
| 1 | 本章主题=步态演化；先离题讲 ch05 的两种思路 | 对：路线交代 | 均在引语内 | “作者自报离题、搭对照框架”判断准确 | 说话人=Dawkins；`The Antelope’s Tale` 指 ch05 | 正确 |
| 2 | 功能主义者（含作者）重拟态细节；结构主义者（Thompson 为首）重物理定律 | 对：两派对照 | 均在引语内 | “各给一个可辨认形象、留调和余地”判断准确 | humbly count myself=Dawkins；Thompson foremost 为结构主义代表 | 正确 |
| 3 | Goodwin 把形态比作浴缸漩涡；只有顺/逆时针两稳定态，无中间态 | 对：离散形态空间 | 均在引语内 | “用日常现象把抽象约束具体化”判断准确 | 施事=Goodwin 比喻；whirlpool 为喻体 | 正确 |
| 4 | Goodwin 结构主义 vs Maynard Smith 功能主义；翅膀最优仍是矩形 | 对：约束内最优 | 均在引语内 | “承认优化、把优化关进约束”判断准确；`…` 省去信天翁/鹰矩形细节，末句结论仍在引语内 | 施事=Maynard Smith 思想实验；两人为同事 | 正确 |
| 5 | 蜥蜴/蛇的有腿祖先把 purchase 外包给脚；脊柱侧向波决定左右交替 | 对：旧波留痕 | 均在引语内 | “旧方案退到脊柱弯曲”判断准确 | 主语 lizards/ancestors；feet 承接 purchase | 正确 |
| 6 | 哺乳动物改垂直站姿；canter/gallop 由此而生 | 对：改造非发明 | 均在引语内 | “modified 把继承关系说清”判断准确 | 施事=Mammals；lizard gait 为被改造对象 | 正确 |
| 7 | 海豚/鲸回水，脊柱已承诺上下屈伸；尾巴上下摆而非左右 | 对：路径锁定 | 均在引语内 | “you might think→But 让承诺落在转折”判断准确 | 施事=whales/dolphins 的演化；spine 为锁定项 | 正确 |
| 8 | 袋鼠转四足 gallop 须穿过更差中间态；结构主义与功能主义调和 | 对：调和落点 | 均在引语内 | “不是不想换，而是换不过去”判断准确 | 施事=kangaroos（假设）；reconciliation 为作者提法 | 正确 |

## 汇总

- **阻断 0**。
- **提示 5**：`论证结构` 表“鹰是短方矩形”与原文 `shorter, broader` 不符（已改“短宽”）；科莫多巨蜥、蚁狮、跳兔、恐鸟细节未入块（取舍，不修）。
- **假红 0**。

## 已核实为正确

- 8/8 块引语逐字命中 `text/ch06_5_the_lizard_s_tale.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 410/410）；块 2、4、6 的 `…` 省句经 `verify_fragments_indep.py` 取证 MISS 0。
- 8/8 块四对语义对位；施事三问无倒置、无错挂。
- 概览字符数 13,639 与 `wc -m` 一致；论证结构 6 条证据全部可回原文（`functional sense`、`angle of repose`、black marlin/swordfish、moa 各 1 处）；可质疑处 3 条均有原文依据。
- 词汇三档 20 条例句逐条 `grep -c` 命中本章 text。
- 回指 ch05 的章号正确，未把上一章内容写成本章论证。
