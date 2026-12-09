# ch24（Chapter 22）判定表

覆盖声明：全章 R1→R4（9 块）。R1 复用生产期素读；md 于 R1 之后重读。

| 断言 | 证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 原句 1：不愿被仅剩的儿子敷衍 | ch24:4 | 主语是 Nessa | 通过 |
| 原句 2：反复回想那通电话、一小时前 | ch24:20 | 时间尺度正确 | 通过 |
| 原句 3：偷听到“拦住他” | ch24:30 | 说话人是 Aydan | 通过 |
| 原句 4：拦住谁、跟谁说话 | ch24:35 | 是 Nessa 内心 | 通过 |
| 原句 5：短信还是电话的谎言 | ch24:45 | 两种说法分属 Aydan/她 | 通过 |
| 原句 6：Brendan 急着解释 Dervla 来意 | ch24:55 | 说话人和对象正确 | 通过 |
| 原句 7：Dervla 转述 Paul 死讯 | ch24:65 | 信息转述者正确 | 通过 |
| 原句 8：逼问电话内容、Aydan 僵住 | ch24:75 | 施事/受事正确 | 通过 |
| 原句 9：Aydan 说“我说的是 Rory” | ch24:85 | 是他说的，非旁白 | 通过 |

## 机器层
- `chapter.sh --json` rc=0；引语查无 0。
- `structure.py order` 0 缺陷。

## 已核实为正确
- 「仅剩的儿子」：原文 `the only son she had left`，Rory 已死，上下文指 Brendan；md 点名不误。
- 「电话不是短信」：是 Nessa 的记忆对照，非叙述者确认；md 写成她的怀疑。
- 「我说的是 Rory」：原文 `“Rory,” he said. “I was talking about Rory.”`，md 逐意保留。
