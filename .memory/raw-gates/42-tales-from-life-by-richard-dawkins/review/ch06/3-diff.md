# ch06 The Lizard’s Tale · R3 漏/编/错对账

- 语料：`text/ch06_5_the_lizard_s_tale.txt`（13,639 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：8 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 科莫多巨蜥能嗅到五英里外的血腥味，也能轻易跑赢人（除非那人是博尔特） | `text/ch06_5_the_lizard_s_tale.txt:500` 附近 | 提示（取舍）：章首的“龙”式引子，未承载步态论证；`概览` 只保留“海克尔图中的蜥蜴” | 不修 |
| L2 | 蚁狮在沙中挖锥形坑、按沙的休止角稳定，是物理吸引子 | 同文件 `angle of repose` 段 | 提示（取舍）：`论证结构` 表与 `论证脉络` 已列，未单独设块 | 不修 |
| L3 | 非洲跳兔既非有袋类也非兔类，而是啮齿动物，常被误认作小袋鼠 | 同文件 `springhares` 段 | 提示（取舍）：袋鼠跳跃的旁例，趣闻性质 | 不修 |
| L4 | 恐鸟前肢缩到“字面意义上的无”，被毛利入侵者灭绝 | 同文件 `moa` 段 | 提示（取舍）：`论证结构` 表已概括“恐鸟前肢缩到没有” | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。Goodwin 漩涡、Maynard Smith 矩形翅膀、萨塞克斯同事、40 mph 鸵鸟、black marlin/swordfish、`“Commitment” really is a thing in evolution` 均逐字可回原文。

## 三、错（原文有、精读说错）

| # | 精读原文 | 原文 | 判定 | 处置 |
|---|---|---|---|---|
| E1 | `论证结构` 表：“鹰是**短方**矩形” | `shorter, broader wings are best for a thermal-soaring eagle` | **提示**：原文是“更短、更宽”，不是“方” | 已改“鹰是短宽矩形”（见修复指令 ch06-1） |

## 四、跨章/跨块核对

- 章号：书内 Chapter 5 ↔ md `ch06`，H1 `# 05. The Lizard’s Tale`，偏移 +0。
- 前后指认：块 1 明确回指 `The Antelope’s Tale`（ch05），章号正确；块 8 的 `the reconciliation I mentioned` 指本章前文的两种思路，非跨章。
- 数字：40 mph、五英里、8 只蜥蜴、三种步态均在本章原文；`40 mph` 在 R1 与 `论证结构` 一致。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch06 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
