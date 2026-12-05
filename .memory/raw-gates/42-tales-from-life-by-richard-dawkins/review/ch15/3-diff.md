# ch15 The Sea Anemone’s Tale · R3 漏/编/错对账

- 语料：`text/ch15_14_the_sea_anemone_s_tale.txt`（2,860 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：5 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 海葵是固着的“水螅型”，水母是漂浮的“水母型”；海葵没有水母型阶段 | `text/ch15_14_the_sea_anemone_s_tale.txt:2558` 起 | 提示（取舍）：`论证脉络` 已以“水螅型与下一则的水母型”概括，正文块 5 止于毒性比较 | 不修 |
| L2 | 触手刺丝囊钩住手指时只是“发黏”，无痛；部分人会对海葵毒液过敏 | 同文件 `:1689` 段 | 提示（取舍）：属安全细节，块 5 只取“多数不伤人/箱水母危险” | 不修 |
| L3 | 刺丝囊发射时叉尖仍系在刺细胞上、长线盘绕 | 同文件块 3 引语 | 已入块（`tethered`/`long line coiled up`） | — |

## 二、编（原文没有、精读加了）

- 未发现。口兼肛门、glorified bag、cnidocyte/nematocyst、小型甲壳类、箱水母防护服均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “口兼肛门、唯一开口”与 `it also serves as the anus` / `the only opening` 一致。
  - “爆炸式内外翻转”与 `explosively turns inside out` 一致，未写成“射出鱼叉”。
  - 箱水母例子被 `可质疑处 1` 标为极端案例，未扩成“所有水母都危险”。

## 四、跨章/跨块核对

- 章号：书内 Chapter 14 ↔ md `ch15`，H1 `# 14. The Sea Anemone’s Tale`，偏移 +0。
- 跨章引用：块 1 `The Sand Dollar’s Tale` → ch14，篇名正确；章末指向 ch16 水母 Tale，未错标章号。
- 数字：数千刺细胞、单开口、无毒液比例数字（原文未给比例），未虚构数字。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch15 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
