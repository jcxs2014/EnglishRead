# ch01 判定表（R5）

覆盖：R1 8 条事实 / 8 条关系 / 15 个数字；R2 `chapter.sh --json` 15 块，verdict `ok`；R3 见 `3-diff.md`；R4 15/15 块逐块核。语料：`text/ch01_chapter_1.txt`。

| 断言 | 证据（章:区间/行） | 结论 | 档位 |
|---|---|---|---|
| Dovey 半夜爬 Arlo 三楼窗户，为 Gib 求护身法器 | ch01:12–118 `Climbing in the third-story window...` | 一致 | 正确 |
| 她用复制画笔换一对金绿纽扣盖 | ch01:17550–17598 `Then he pivoted and held the trinkets out to me.` | 一致 | 正确 |
| 纽扣盖能隐身并消音 | ch01:14949–15054 `They’re used for defense...both in sight and sound.` | 一致 | 正确 |
| Elric 在她门口出现，并自己开了门 | ch01:22498–22536 `the knob twisted, and the door opened.` | 一致 | 正确 |
| Elric 要她做女伴出席 Veda 接待会 | ch01:28676–28700 `As my escort,” he added.` | 一致 | 正确 |
| Veda 带新 merlin Fitch 与 Falcon 对决 | ch01:28098–28128 `Fitch Klingmann. Newly minted.` | md 正文未点名，导航有“merlin 比赛” | 提示 |
| Dovey 拒绝复合，明说“I’m with Gib now” | ch01:29275–29311 `I’d say no, Elric. I’m with Gib now.` | 一致 | 正确 |
| Elric 命令 Barlow 必须出席 | ch01:30071–30111 `Tell Barlow his appearance is mandatory.` | 一致 | 正确 |
| 绑定咒令她不能对 Elric 说谎（问“Did I frighten you?”答“Yes”） | ch01:434–439 | 一致 | 正确 |
| R4 块 5：Dovey 炸毁 Pandora’s Promise，Gib 被溢出魔法附带绑定 | ch01:86–88 + 块 5 引语 | 主语/受事一致 | 正确 |
| R4 块 9：“have a talk with Dex”译作“尽快摊牌” | 块 9 引语 + `dissuade him` | 语气略重，未改事实 | 提示 |
| R4 块 12：“只能直认害怕”对应“Did I frighten you?” | ch01:434–439 | 一致 | 正确 |
| R4 块 15：Barlow 身份本章不解释 | ch01:30071–30111；ch09 才揭晓全名 | 一致 | 正确 |

## 已核实为正确

- 15 个引语块逐块核对：引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写，均围绕同一句；无“分析讲块外语义”的错位。
- 施事三问逐块过：爬窗/交易/开门的施事是 Dovey、Arlo、Elric；绑定咒的施事是咒语、受事是 Dovey；Barlow 命令的发出者是 Elric。
- 本章无跨章引用；数字均逐字回原文。
- 机器层：逐字 15/15、关键词 0 红、中文密度合格、块数 15 在本书分布内。
- 结论：阻断 0，提示 2（Fitch 未点名、块 9 措辞略重）。
