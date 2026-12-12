# ch06 判定表（R5）

- 覆盖：R1（8 条）→ R2（chapter.sh --json rc=0，8 块）→ R3 → R4（8/8 块）
- 逐字：8 块，片段 8，查无 0
- 形态：H1 `06. Chapter 6`；导航 5 项；8 块

## 阻断 / 提示

| # | 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|---|
| 1 | block 2 称「桌上其他人都正常」，但引语只写她一个人 | `ch06:72` "Tastes normal to me."（不在 block 2 引语内） | 以引语外证据下判断，已删该句 | 提示（已修） |
| 2 | 「上一章罗杰给的等一个月」用相对章号 | `ch04:92` "so a month" | 已改为 `ch04` | 提示（已修） |
| 3 | Nicole 第九个孙辈、棕榈树 1932、Leon 46 岁未进块 | `ch06:24/150/255` | 背景/对照信息，不影响事件链 | 提示（不修） |
| 4 | block 1–8 的中文理解、关键词、为什么这样写 | 逐块对照 `ch06:15–271` | 引语、说话人、动作归属均对应 | 已核实为正确 |

## R4 逐块施事三问

| 块 | 谁做的 | 谁的/谁说的 | 结论 |
|---|---|---|---|
| 1 | 玛莎看 Amy 的脸、联想到阴囊 | Amy 是 Leon 的母亲，74 岁 | 正确 |
| 2 | 玛莎吃鸡、吐进餐巾；Amy 发现 | 鸡是 Amy 做的 | 正确 |
| 3 | Amy 支开 Enid 后说「我怀孕时也厌食」；Leon 打断 | 话是 Amy 说，打断是 Leon | 正确 |
| 4 | Amy 追问冻卵；Leon 喊「Dessert」 | 冻卵谎是玛莎曾对 Leon 说的 | 正确 |
| 5 | Leon 感谢玛莎跟 Enid 谈；她亲他手掌 | 话是 Leon 说 | 正确 |
| 6 | 玛莎回忆父亲；看 Leon 陪 Enid 玩公主 | 父亲骂的是玛莎 | 正确 |
| 7 | Leon 说「你快四十」；玛莎强调三十九 | 话是 Leon 说，反驳是玛莎 | 正确 |
| 8 | Leon 打趣 Roger 加班；玛莎说还有一个月 | 话是 Leon 说，回应是玛莎 | 正确 |

## 已核实为正确

- `text/ch06:15` "Amy’s seventy-four-year-old face"：Amy 74 岁，md 正确。
- `text/ch06:138` "Martha told Leon that she had frozen eggs when she was thirty-two."：冻卵谎的年龄是 32，md 正确。
- `text/ch06:252` "Your birthday was three months ago."：Leon 的「快四十」有原文依据。
- `text/ch06:255` "Leon’s forty-six-year-old body gets to keep producing children"：Leon 46 岁，原文真实。
