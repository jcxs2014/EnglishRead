# ch29 The Desmid’s Tale · R3 漏/编/错对账

- 语料：`text/ch29_28_the_desmid_s_tale.txt`（13,289 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：10 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 雌雄同体不是中间态，而是两者兼有 | `text/ch29_28_the_desmid_s_tale.txt` 雌雄同体段 | 提示（取舍）：`论证结构` 表已列，正文块 8 只取亲代投资 | 不修 |
| L2 | 一雄多雌常见、一雌多雄罕见（polygyny/polyandry） | 同文件 `polygyny` 段 | 提示（取舍）：`词汇分级` 收例句，正文未展开 | 不修 |
| L3 | 女性 0% 的替代解释：女性怕陌生男性；两种解释可能互相强化 | 同文件 `:70` | 已入 `可质疑处 4` 与块 9 分析 | — |

## 二、编（原文没有、精读加了）

- 未发现。isogamy/anisogamy、PBS、x≈1.5、Chlamydomonas→Volvox、48 男 75%/69%、48 女 0%/0% 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “同配各付一半、异配卵付 100%”与 `half the cost` / `100 per cent` 一致。
  - “中等配子成功率最低、极大极小最高”与 `minimal success... middle-sized... maximum... very large and very small` 一致。
  - 可质疑处 1 引 `We don’t know what x is`（原文大写 W），可质疑处 2 的“取决于你”对应 `How you interpret... is up to you`，均为准确转述。

## 四、跨章/跨块核对

- 章号：书内 Chapter 28 ↔ md `ch29`，H1 `# 28. The Desmid’s Tale`，偏移 +0。
- 跨章引用：本章承接 ch28 的 Zygnematophyceae/鼓藻线索；块 10 “my Tales” 指全书，不指具体章。
- 数字：x≈1.5、48、75%/69%、0%/0% 均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch29 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
