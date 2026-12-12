# ch01 判定表（R5）

- 覆盖：R1（7 条）→ R2（chapter.sh --json rc=0）→ R3 → R4（4/4 块）
- 逐字：4 块，片段 4，查无 0
- 形态：H1 `01. Chapter 1`；导航 5 项；4 块（本书 ch01 基准章）

## 阻断 / 提示

| # | 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|---|
| 1 | 「屠夫叫她 beautiful，说明她在这里是熟客」 | `ch01:13` "Coming right up, beautiful."；原文无「熟客」 | 推断越界，已删「熟客」 | 提示（已修） |
| 2 | 「牛肝和猪血……她买的分量都很小」 | `ch01:12` 鸡胸两磅；`ch01:24` 牛肝四分之一磅 | 以偏概全，已改为只写牛肝/猪血 | 提示（已修） |
| 3 | 「『恰到好处』在全章出现两次」 | `ch01:18` "just the right amount" / "tasteful hint" | 措辞不同，已改为「语义」 | 提示（已修） |
| 4 | block 1–4 的中文理解、关键词、为什么这样写 | 逐块对照 `ch01:12–36` | 引语、施事、物品、说话人均对应 | 已核实为正确 |

## R4 逐块施事三问

| 块 | 谁做的 | 谁的/谁说的 | 结论 |
|---|---|---|---|
| 1 | 玛莎点单；屠夫擦手、回答 | 「马上好，美人」是屠夫说 | 正确 |
| 2 | 玛莎穿着、走路 | 描述对象是玛莎 | 正确 |
| 3 | 玛莎加要牛肝、问猪血 | 「You got it」是屠夫说 | 正确 |
| 4 | 屠夫问血肠；玛莎答老配方 | 「An old family recipe」是玛莎说 | 正确 |

## 已核实为正确

- `text/ch01:18` "happily married 39-year-old in Brentwood on this August Sunday"：年龄、婚龄状态、地点、月份与 md 一致。
- `text/ch01:33` "We might have some frozen in the back. What are you making? Blood sausage?"：血肠的提问者是屠夫，不是玛莎。
- `text/ch01:36` "An old family recipe."：这句话是玛莎对屠夫说的，md 归因正确。
- `text/ch01:12` "two pounds of bone-in skin-on chicken breast"：md 写「两磅带骨带皮鸡胸」准确。
