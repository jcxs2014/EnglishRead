# ch07 判定表（R5）

- 覆盖：R1（8 条）→ R2（chapter.sh --json rc=0，8 块）→ R3 → R4（8/8 块）
- 逐字：8 块，片段 8，查无 0
- 形态：H1 `07. Chapter 7`；导航 5 项；8 块

## 阻断 / 提示

| # | 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|---|
| 1 | 原 md 把「Union Station 初见 the dolls」的转折截掉，只写到「独角兽不可能」 | `ch07:53` "It was her first night in the city, leaving Union Station... unicorns were real..." | 引语截短，丢掉本章最重要的身份转折；已补 block 4 | **阻断（已修）** |
| 2 | 「上一章『monument』」用相对章号 | `ch05:86` "monument to her womanhood" | 已改为 `ch05` | 提示（已修） |
| 3 | Enid 麦片、家庭晚餐、Roger 被骂 groomer 未进块 | `ch07:18/41/62/80` | 家庭/背景细节，不影响事件链 | 提示（不修） |
| 4 | block 1–8 的中文理解、关键词、为什么这样写 | 逐块对照 `ch07:14–206` | 引语、说话人、动作归属均对应 | 已核实为正确 |

## R4 逐块施事三问

| 块 | 谁做的 | 谁的/谁说的 | 结论 |
|---|---|---|---|
| 1 | 玛莎喝咖啡、吐掉；怀疑 Leon | 咖啡是 Leon 煮的 | 正确 |
| 2 | 玛莎维持主妇生活 | 「the deal」是她的自我叙述 | 正确 |
| 3 | 小玛莎梦想成为女人 | 愿望/羞耻都属于她 | 正确 |
| 4（新） | 玛莎在 Union Station 看见 the dolls | 她的愿望被现实点亮 | 正确 |
| 5 | 玛莎要求 Roger 假 IVF | 请求是玛莎提的 | 正确 |
| 6 | Roger 说「他爱的是纸板剪影」 | 话是 Roger 说 | 正确 |
| 7 | 玛莎说「他再也不会把我当女人」 | 话是玛莎说 | 正确 |
| 8 | 罗杰尝牛排说好吃；诊断 dysgeusia | 诊断是 Roger 给的 | 正确 |

## 已核实为正确

- `text/ch07:53` "the dolls, trans women"：Union Station 见到的是跨性别女性，不是泛称「变装者」。
- `text/ch07:80` "I’m a groomer"：这句话是 Roger 的母亲说的，不是 Roger 自嘲。
- `text/ch07:158` "He loves a cardboard cutout of you."：说话人是 Roger。
- `text/ch07:197` "Dysgeusia. That’s what it’s called."：诊断由 Roger 提出，md 归因正确。
