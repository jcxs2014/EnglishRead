# ch28 The Ctenophore’s Tale · R3 漏/编/错对账

- 语料：`text/ch28_27_the_ctenophore_s_tale.txt`（**11,118 字符**，`wc -m`）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：10 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 除 Haeckelia 外，栉水母无刺细胞；用 colloblasts 黏住猎物 | `text/ch28_27_the_ctenophore_s_tale.txt` 开篇段 | 提示（取舍）：`论证结构` 表已列，块 1 只取“像水母/独立门” | 不修 |
| L2 | 外群可任意远（如蜗牛），但太远无信息量 | 同文件块 3 | 已入块（snail 例子） | — |
| L3 | 陆生植物姐妹群 Zygnematophyceae（鼓藻） | 同文件块 10 | 已入块，指向 ch29 | — |

## 二、编（原文没有、精读加了）

- 未发现。姐妹群/外群定义、Schultz 2023、两种海绵/两种栉水母、16↔8、13↔4、C5↔J5、present but not expressed 均逐字可回原文。

## 三、错（原文有、精读说错）

| # | 精读原文 | 原文 | 判定 | 处置 |
|---|---|---|---|---|
| E1 | 概览：`字符数：14,115` | `wc -m` = **11,118**；14,115 是 ch27 的字符数 | **阻断**：可测量的元数据错误，且与上一章重复，属复制残留 | 已改 11,118（见修复指令 ch28-1） |

其余逐项核对未发现错误：
- “姐妹群=不在群内、亲缘最近”与定义一致。
- “栉水母在其余动物（含海绵）之外”与 `puts the ctenophores outside... includes the sponges` 一致。
- “两种情形都似乎不可能”与 `Both those scenarios seem improbable` 一致，未写成“逻辑不可能”。

## 四、跨章/跨块核对

- 章号：书内 Chapter 27 ↔ md `ch28`，H1 `# 27. The Ctenophore’s Tale`，偏移 +0。
- 跨章引用：块 10 指向 ch29 鼓藻，篇名/顺序正确；块 2 的猿类谱系为本章类比，非跨章引用。
- 数字：2023、14 种长臂猿、1.5–2 Mya、16/8、13/4、C5/J5 均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch28 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
