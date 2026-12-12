# ch04 判定表（R5）

- 覆盖：R1（7 条）→ R2（chapter.sh --json rc=0，7 块）→ R3 → R4（7/7 块）
- 逐字：7 块，片段 7，查无 0
- 形态：H1 `04. Chapter 4`；导航 5 项；块数 7（补两块后略高于中位，ch04 为信息密集章）
- 块序：`structure.py order` 原报「原句 5 在原文里位于原句 4 之前」，已交换并复跑归零。

## 阻断 / 提示

| # | 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|---|
| 1 | 原 md 无「完全流产」说辞块 | `ch04:92` "Tell Leon it was a complete miscarriage. The bleeding has completely stopped..." | 关键剧情机制缺失，已补 block 5 | **阻断（已修）** |
| 2 | 原 md 无雌激素换标签块 | `ch04:104` "She starts peeling off the Estratab label... Leon doesn’t see estrogen in his medicine cabinet, but levocetirizine" | 长期骗局的关键道具缺失，已补 block 6 | **阻断（已修）** |
| 3 | 块序倒置：ballroom 段排在 miscarriage 之后 | `ch04:77` "From their ballroom foremothers..."；`ch04:92` miscarriage | 已交换 block 4/5，`order` 复跑通过 | **阻断（已修）** |
| 4 | 诊室衣着、5'6"/手术、罗杰收留史未展开 | `ch04:11/83/86` | 背景细节，不影响事件链 | 提示（不修） |
| 5 | block 1–7 的中文理解、关键词、为什么这样写 | 逐块对照 `ch04:17–114` | 引语、说话人、身份信息均对应 | 已核实为正确 |

## R4 逐块施事三问

| 块 | 谁做的 | 谁的/谁说的 | 结论 |
|---|---|---|---|
| 1 | 玛莎向罗杰炫耀；罗杰关门要酒 | 「I need a drink」是罗杰说 | 正确 |
| 2 | 玛莎报配方；罗杰追问 Leon 反应 | 「He was crying」是玛莎说 | 正确 |
| 3 | 玛莎说「他会赶走我」；罗杰反驳「他爱你」 | 两句话归属正确 | 正确 |
| 4 | 叙述者解释 ballroom 的 carry；玛莎是 stealth | 「Martha is a trans woman」是叙述判断 | 正确 |
| 5（新） | 罗杰让步，教她说辞 | 说辞是罗杰给玛莎的 | 正确 |
| 6（新） | 玛莎撕标签；罗杰拒绝重贴；她放进包里 | 换标签的是玛莎，不是罗杰 | 正确 |
| 7 | 玛莎说「最后一段路」；捏罗杰手臂 | 「mother」指玛莎是罗杰的母亲 | 正确 |

## 已核实为正确

- `text/ch04:83` "She took him in after his parents kicked him out and helped him through college and med school. She’s his mother; he, her first-born."：罗杰是她养大的，md 的「mother」关系成立。
- `text/ch04:86` "Only 5 6”, she hit some sort of transsexual lottery."：身高/嗓音/手术背景真实存在，只是未进块。
- `text/ch04:92` "Or whenever you decide that is."：时间表由玛莎决定，md 的「保留改期余地」成立。
- `text/ch04:104` "He hasn’t done anything entirely unethical yet"：罗杰拒绝重贴标签，md 归因正确。
