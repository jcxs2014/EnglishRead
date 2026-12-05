# ch26 The Sponge’s Tale · R3 漏/编/错对账

- 语料：`text/ch26_25_the_sponge_s_tale.txt`（5,190 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：8 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 玻璃海绵 Euplectella（维纳斯花篮）在 Haeckel 图右下角不显眼处 | `text/ch26_25_the_sponge_s_tale.txt:3800` 附近 | 提示（取舍）：图版位置细节，未承载“primitive 可疑”主论点 | 不修 |
| L2 | 海绵“可视为领鞭虫的群体”附带承认“并非所有海绵细胞都是领细胞” | 同文件可质疑处 1 引文 | 已入 `可质疑处 1`，正文块 5 只取细胞同源 | 不修 |
| L3 | 典型浴用海绵有成千上万个领细胞腔 | 同文件 `:3225` 附近 | 已入 `论证结构` 表与块 6（thousands of these choanocyte chambers 的论证结构句） | — |

## 二、编（原文没有、精读加了）

- 未发现。spongin/collagen、spicules、2–7 cm、ostia/osculum、Porifera、Sycetta/Sycettaga、primitive、Coleridge 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “没有肠/脑/神经/器官”与四个 `no` 排比一致。
  - “体壁加厚、腔室相连扩大滤食面积”与 `thickening the wall` / `miniature cavities` 一致。
  - “属名全废、种名 primitive 保留”与 `none of his generic names are now current` 一致。

## 四、跨章/跨块核对

- 章号：书内 Chapter 25 ↔ md `ch26`，H1 `# 25. The Sponge’s Tale`，偏移 +0。
- 跨章引用：块 8 `The Old Oak Tree’s Tale` → ch27、`The Ctenophore’s Tale` → ch28，篇名与顺序正确；块 5 `The Choanoflagellate’s Tale` → ch19，篇名正确。
- 数字：2–7 cm、thousands 均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch26 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
