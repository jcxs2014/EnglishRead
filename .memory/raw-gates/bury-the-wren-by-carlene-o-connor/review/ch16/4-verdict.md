# ch16（Chapter 14）判定表

覆盖声明：全章 R1→R4（5 块）。R1 复用生产期素读；md 于 R1 之后重读。

| 断言 | 证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 原句 1：雪夜独行、希望 Rory 还活着 | ch16:4 | 视角是 Dervla | 通过 |
| 原句 2：父亲只催她工作、说她不合适海上生活 | ch16:20 | 引语来自父亲，评价是她的 | 通过 |
| 原句 3：Mackey 在雪里画花写 SORRY | ch16:112 | 施事是 Mackey | 通过 |
| 原句 4：Rory 说要和 Moira 彻底分手 | ch16:136 前 | 是 Mackey 转述，非事实 | 通过 |
| 原句 5：警员、铲雪车、父亲动关系 | ch16:128–131 | 施事方向正确（父亲派警员） | 通过 |

## 机器层
- `chapter.sh --json` rc=0；引语查无 0。
- `structure.py order` 0 缺陷。

## 已核实为正确
- 「她要求 Mackey 把 Moira 的事告诉警探、Mackey 觉得不妥」：原文 `“You have to tell the detective what you told me about Moira.”` / `“I don’t think that’s a good idea.”`（ch16:132–136）。
- 「父亲动用铲雪车」：原文 `We can drive. We have assistance.` 与 `Her father had connections`（ch16:128–131），不是审查加戏。
- 「Mackey 的涂鸦曾逗乐 Rory」：原文 `They had kept Rory endlessly entertained.`，非杜撰。
