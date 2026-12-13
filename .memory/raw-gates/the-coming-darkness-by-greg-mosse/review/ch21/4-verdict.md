# ch21 判定表（T3深审）

覆盖：R1→R2→R3→R4逐块6/6。取证：grep -F "Mourad is go." text/ch21_21.txt，命中104行，退出码0。

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| B6称「Mourad is go四词」 | text/ch21_21.txt:104 "Mourad is go."（三词） vs md B6理解「只有Mourad is go四词」 | 计数错误 | 阻断 |
| 导航Sabie出身年表 | text:20-23 "thirty-seven...born...new century...By the time Gaddafi fell in 2011, Sabie’s family had already emigrated" | 导航37岁/2011前移居一致 | 已核实为正确 |
| B3运输机未确认状态 | 引语 "The transport plane was still on the ground. ‘Not yet.’" | 理解一致 | 已核实为正确 |
| B5 Mariam轻微卷入不夸大 | 引语 "noticing Mariam Jordane’s slight involvement" | 理解保留slight限定 | 已核实为正确 |

四组数：逐字6/6｜对应6/6（块内语义）｜形态5项齐｜断言阻断1（计数）、提示0。

## 已核实为正确
- B1难民身份与学历台阶：text:23 "ultimately granted refugee status, it was only when Sabie went to university that things really improved... fast-tracked into early graduation" 两节点区分正确。
- 导航Jabal Hamzah年表（1979废弃/2032被否决）— text:26逐字一致。
