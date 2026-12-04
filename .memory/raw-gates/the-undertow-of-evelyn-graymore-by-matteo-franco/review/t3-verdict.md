# T3 深审报告 · the-undertow-of-evelyn-graymore-by-matteo-franco

> 档位：T3 全量深审（用户指定，跳过档位选择）。41 章全部走 R1→R4，一章未省。
> 审查方如实标注：**R1 由 7 批只读子代理隔离完成**（只给 `text/chNN*.txt`，不给审查表、不给 md）；
> R2–R4、定性、改稿在主会话完成——不是异会话独立复核，但 R1 与判断是分离的。
> 改稿：用户指定「边审边改」，全部改动已落盘，凭据见 `2026-12-04-复核与修复指令.md`。

## 一、机器层（全量）

| lane | 结果 |
|---|---|
| `gate.sh` | **EXIT=0**，27 道 lane，正门 0 条阻断型 |
| `quotes.py verbatim --full` | **337/337 引文可核实**；干净文件 42/42；--full 整串 0 异常 |
| `verify_fragments_indep.py` | 引语 320 条 / 片段 424 个，**MISS 0**、拼接未标省略号 0 |
| `overview.py quotes` | **66/66**（概述 18 · 金句 28 · 节点 20），3/3 篇覆盖 |
| `overview.py full` | A 整串命中 66 / 查无 0；B 章节标签对 66 / 不符 0 |
| `overview.py lint` | 阻断 0 · 提示 0 |
| `structure.py order` | 269 块，**顺序或编号缺陷 0 章**；不可判定 6 章（14.6% ≤ 20%），6 章已逐块人工核 |
| `structure.py audit` | 结构缺陷 0 · 提示 1（ch25 块数 3 vs 众数 7） |
| `structure.py keywords` | 阻断 0 · 提示 15 |
| `corruption_scan.py` | FAIL 0；报告 0 |

order 不可判定的 6 章（ch08/16/17/22/35/40）原因是同一句在原文出现两次（展平后非唯一命中），
已按「引语 → 原文区间」逐块人工核序，结论见各章 `4-verdict.md`。

## 二、人判覆盖（41/41 章，逐章点名）

ch01 Prologue · ch02 graymore fish market · ch03 the discount and the bloodied rag ·
ch04 the alley behind the shop · ch05 the accident in elliott bay · ch06 the bargain under the water ·
ch07 the name layne murrows · ch08 the boarded shop · ch09 the graymore file ·
ch10 a friday night alone · ch11 jake at the undertow · ch12 the drowning of jake mckinney ·
ch13 the limits of the curse · ch14 heart missing · ch15 the captain and the lab ·
ch16 the gray gull · ch17 the man with no darkness · ch18 the boy with no darkness ·
ch19 the drowned tree · ch20 under the public market sign · ch21 pike place with ethan ·
ch22 the gum wall confession · ch23 two impossible men · ch24 the mirror in the bathroom ·
ch25 waiting watching · ch26 the yacht invitation · ch27 the kiss on the wheel ·
ch28 what ethan saw · ch29 the yacht party · ch30 my queen · ch31 the lighthouse goodbye ·
ch32 the borrowed face · ch33 always water · ch34 willows way · ch35 before the party ·
ch36 boarding willows way · ch37 the golden eyes in the water · ch38 just another dead girl ·
ch39 his evie · ch40 the heart of preston willows · ch41 the prison he escaped

每章四件齐备：`review/chNN/1-suread.json`（5–8 条事实 + 原文字符区间，锚点全部自验命中）、
`2-machine.json`（chapter.sh --json）、`3-diff.md`（漏/编/错三单）、`4-verdict.md`（R5 表 + R4 逐块 + 已核实为正确）。
**未审章节数：0。**

## 三、阻断与提示（分档）

### 阻断 14 条（全部已修）

| # | 章 | 类型 | 摘要 |
|---|---|---|---|
| 1 | ch07 | 施事反转 | 「推出去的不是 Layne」→ 她想推开他、水却冲出 |
| 2 | ch07 | 编 | 示范对象写成「Preston 的跟班」，原文是 conjured man |
| 3 | ch10 | 归属 | 「陪猫吃意面」→ 猫吃金枪鱼、他吃意面 |
| 4 | ch15 | 范围误译 | 「半座城」→「可能还有半个市议会」 |
| 5 | ch17 | 漏块 | 她第一次对 Ethan 用歌声（新增原句 7） |
| 6 | ch30 | 漏块 | 章末换脸登船计划（新增原句 12） |
| 7 | ch31 | 漏块 | 章末两天后上游艇 + 红白红灯塔收束（新增原句 9） |
| 8 | ch09 | 块序 | 原句 6/7 倒置 |
| 9 | ch10 | 块序 | 原句 4/5 倒置 |
| 10 | ch18 | 块序 | 原句 5/6 倒置 |
| 11 | ch31 | 块序 | 原句 1/2 倒置 |
| 12 | 00_概述 | 编 | Preston「强暴叫『她不肯给』」为排比加戏 |
| 13 | 00_金句 | 数字 | 「五个短句」→ 六个 |
| 14 | 00_情感节点 | 场景 | 「树根爬满藤壶」→ 树皮/低枝 |

### 提示（不修或合并，依据见指令文件第四节）

- **短引语 87/269 块**（<25 词）：多为单句对白/重音句，句界完整；整批重切会牵动三分之一块，风险大于收益。
- **「漏」类提示 41 条**（每章 0–3）：背景、过程、非转折细节，总结或导航已概括；逐条见 `3-diff.md`。
- **ch25 块数 3**：源文约 600 词，建议 2–3 块，属合理上限。
- **keywords 提示 15 处**：块数配额类（如 ch30 12 块，本书建议 7–12、硬限 15）。
- **order 不可判定 6 章**：已人工核，非跳过。

## 四、修复状态

- 11 个 md 已改：ch07 / ch09 / ch10 / ch15 / ch17 / ch18 / ch30 / ch31 + 00_概述 / 00_金句精选 / 00_情感节点。
- 每改一章即跑 `chapter.sh`（全部 rc=0）；块序改后 `order` 归零；终态 `gate.sh` EXIT=0。
- 新增块 3 处（ch17 9→10、ch30 11→12、ch31 8→9），块序交换 4 处；md 与 text 章号偏移 +0。
- 剩余阻断：**0**。未修阻断：**0**。不修项已全部进台账（见指令第四节）。

## 五、结论

机器层全绿；人判覆盖 41/41；阻断 14 条全修；提示层已分类归档。本书可视为「T3 已审、边审边改已完成」。
T3 之后如需异会话独立复核，建议只核本报告第三节的 14 条与 `review/chNN/4-verdict.md` 的「已核实为正确」节。
