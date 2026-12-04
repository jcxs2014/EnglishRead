# T3 深审报告 · threshing-day-by-rebecca-yarros

日期：2026-12-04 ｜ 档位：深（用户点名，跳过档位选择）｜ 审查方：异会话（按用户指定；R1 由 3 批 ×≤3 章盲读子代理隔离完成，只给 text 路径 + R1 四条要求，未给审查表；R2 之后全部判断留主会话）

## 1. 机器层（全量）

| 探针 | 结果 |
|---|---|
| `gate.sh` | EXIT=0，正门结论 0 条阻断型；20 lane 无红 |
| `quotes.py verbatim --full` | 194/194 引文可核实（100%）；16/16 文件干净；跨章 0 / 拼接 0 / 查无 0 |
| `verify_fragments_indep.py` | 146 引语 / 169 片段；MISS 0；拼接未标省略号 0；缺参照章 0 |
| `overview.py quotes` | 48/48（100%）；跨缝隙拼接 0 |
| `overview.py full` | A 整串 48 命中 / 0 拼接 / 0 查无；B 章节标签 48 对 / 0 不符；覆盖 14/14 章 |
| `structure.py order` | 14 md / 146 块；块序缺陷 0；不可判定 0 |
| `corruption_scan.py` | FAIL 0（U+FFFD / 双句号）；报告 0 |
| 词汇例句回本查 | 154 条例句逐条 `grep -F` 本章 `text/`，0 条不回本 |
| `analysis.py inline` | 逐字 304；跨章 1（假红，见指令 §四）；🟠 5 条为词形/短语级，人工核后均为本意 |

## 2. 人判覆盖（14/14 章，逐章点名）

R1 素读 → R3 对账 → R4 逐块，**一章不省**：

`ch01` `ch02` `ch03` `ch04` `ch05` `ch06` `ch07` `ch08` `ch09` `ch10` `ch11` `ch12` `ch13` `ch14`

- 每章四件套齐：`review/chNN/1-suread.json`（6–8 条「谁做了什么」+ 原文字符区间，锚点全部命中）、`2-machine.json`（`chapter.sh --json`，rc=0）、`3-diff.md`（漏/编/错）、`4-verdict.md`（断言/证据/结论/档位 + 「已核实为正确」）。
- R4 逐块：146/146 块均核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」，并逐块问施事三问（谁做的 / 谁的 / 谁说的）；跨章引用核章号；「第一次/唯一/数字」逐条回原文。
- 未审章：**0 章**。

## 3. 阻断与提示分档

### 阻断 7 条（全修）

| # | 章 | 问题 | 证据 | 处置 |
|---|---|---|---|---|
| 1 | ch01 | 缺「教授须投影当年愿结契的龙」职责 | `text/ch01:36` | 补原句 3 |
| 2 | ch02 | 「黑珠手链后面还会出现」无原文 | bracelet 仅见 `ch02:147/150/156` | 删「后面还会出现」 |
| 3 | ch05 | `Not me!` 误读为「拒绝帮助」 | `ch05:144` 下一句是 `Kill them! They’re the separatist dogs!` | 改为「向龙划清界限」 |
| 4 | ch07 | 缺 Xaden「no one asks…be me」 | `ch07:84` | 补原句 2 |
| 5 | ch09 | 缺龙声「Come find me」 | `ch09:59` | 补原句 4 |
| 6 | ch11 | Aotrom 年龄「两处口径不一」误读 | `ch11:15-24` 记 21；`ch11:4993` 的 twenty 指 Ridoc | 改写年龄说明 |
| 7 | ch14 | 缺「Did you kill him? / No.」 | `ch14:134` | 补原句 5 |

### 提示 11 条（全修）

ch01 命名归因；ch02 引语补 `I win!`；ch06 `emphasizing the Ss`；ch07 引语补 Cuir 前一句；ch08「三个物件」→「这间门厅」；ch09「姐姐」→「双胞胎姐妹」；ch10 `one of the best times`；ch10 词汇例句截短；ch12 `penknife` 译名；ch13 信件施事（Bodhi 托 Garrick）。

### 不修（选段取舍，提示级）

11 章共 38 处「R1 有、md 未入块」的背景/操作段落，逐章理由见 `review/chNN/3-diff.md`；均为非转折信息，受单章选段配额约束，保留现状。**不是漏读**：R1 全部条目均已与 md 对账。

### 假红 1 条

`analysis.py inline` 的 `ch07 「keep one」→ 实为 ch11`：词条 `keep one’s word` 被截成 `keep one`，命中 ch11 的 `keep one eye`；例句在 `text/ch07:54`，成立，不修 md。

## 4. 修复状态

- 7 条阻断、11 条提示全部当场修复；改后逐章 `chapter.sh` rc=0，终态 `gate.sh` EXIT=0。
- 新增块 4 处（ch01 / ch07 / ch09 / ch14），块总数 142 → 146；`structure.py order` 0 缺陷。
- 逐条「改前 → 改后」见 `2026-12-04-复核与修复指令.md`。
- T1 自检（抽 5/14，7 阻断）与 T2（319 行全读，0 新增阻断）为本轮前序；本报告只覆盖 T3 新增/加强项。
