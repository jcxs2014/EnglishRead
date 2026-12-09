# ch23（Chapter 21）判定表

覆盖声明：全章 R1→R4（9 块）。R1 复用生产期素读；md 于 R1 之后重读。

| 断言 | 证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 原句 1：Dervla 一夜未睡、反复回想 | ch23:4 | 视角正确 | 通过 |
| 原句 2：Mackey 说 Rory 要与 Moira 分手 | ch23:20 | 是转述，非事实 | 通过 |
| 原句 3：她又怀疑 Mackey 撒谎 | ch23:30 | 是多疑的内心 | 通过 |
| 原句 4：Catherine 看兄弟、说警方想必怀疑 | ch23:40 | 关系已改为中性表述 | 提示（已修） |
| 原句 5：Wren Boy 抢劫、Paul 全力追查 | ch23:50 | 说话人是 Dervla | 通过 |
| 原句 6：求姑姑再留几周 | ch23:60 | 受事/请求正确 | 通过 |
| 原句 7：路过 Rory 家、幻想被接纳 | ch23:75 | 幻想被标为幻想 | 通过 |
| 原句 8：Brendan 嘲笑 Moira 不可能杀人 | ch23:85 | 说话人由上下文定为 Brendan | 通过 |
| 原句 9：宣布怀孕、孩子是 Rory 的 | ch23:95 | 是她的宣告，非已证事实 | 通过 |

## 机器层
- `chapter.sh --json` rc=0；引语查无 0。
- `structure.py order` 0 缺陷。

## 已核实为正确
- 「Catherine 是 Lorcan 的姐妹、Dervla 的姑姑”：原文 `Aunt Catherine` 与 `her brother` 并现，md 用“姑姑/兄弟”，未编年龄。
- 「foul play 未定」：原文 `They don’t know yet if foul play was involved`，md 没有写成警方结论。
- 「Dervla 说 Paul 一直在查”是她的话，md 归给 Dervla。
