# ch35（Chapter 33）判定表

覆盖声明：全章 R1→R4（7 块）。R1 复用生产期素读；md 于 R1 之后重读。

| 断言 | 证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 原句 1：女儿自杀威胁，所以收钱 | ch35:4 | 是 Lorcan 的辩解 | 通过 |
| 原句 2：圣诞夜与 Catherine 看灯 | ch35:20 | 不在场证明的说法 | 通过 |
| 原句 3：问标本制作 | ch35:30 | 问话人是 Cormac | 通过（已按 3 句微调） |
| 原句 4：一个月前的 Listowel 标本师 | ch35:40 | 是转述，非确认 | 通过 |
| 原句 5：药过期被扔 | ch35:50 | 前后矛盾如实呈现 | 通过 |
| 原句 6：否认 Dervla 怀孕 | ch35:60 | 是他的反应 | 通过 |
| 原句 7：郊狼撕碎棚屋标本 | ch35:70 | 是 Catherine 的说法 | 通过 |

## 机器层
- `chapter.sh --json` rc=0；引语查无 0（原句 6 用同段省略号，分段独立取证）。
- `structure.py order` 0 缺陷。

## 已核实为正确
- 「十年前的旧药」：Catherine 后文说 `That medication was from ten years ago`，与 Lorcan 的“事故后”说法相反；md 保留两种说法。
- 「Killarney”在原文：Catherine 说去 Killarney 看灯；md 写进导航。
- 「Lorcan 否认怀孕”不等于事实；md 只说他的反应。
