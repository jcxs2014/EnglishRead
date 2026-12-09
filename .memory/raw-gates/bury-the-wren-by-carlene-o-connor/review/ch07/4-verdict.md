# ch07（Chapter 5）判定表

覆盖声明：全章 R1→R4（5 块）。R1 复用生产期素读；md 于 R1 之后重读。

| 断言 | 证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 原句 1：Lorcan 在酒吧后厅讲鹪鹩故事 | ch07:4 | 说话人与场景正确 | 通过 |
| 原句 2：首次不因轮椅被围观、父母想分散孩子注意 | ch07:20 | 主语是 Lorcan；受事是孩子们 | 通过 |
| 原句 3：鹪鹩藏鹰翼、飞最高称王 | ch07:40 | 童话施事清楚（鹪鹩 vs 鹰） | 通过 |
| 原句 4：Dervla 说鹪鹩是叛徒 | ch07:55 | 说话人是 Dervla，不是旁白 | 通过 |
| 原句 5：烟幕、警告、“她知道了” | ch07:70 | 是 Lorcan 的判断，不是事实断言 | 通过 |

## 机器层
- `chapter.sh --json` rc=0；引语查无 0。
- `structure.py order` 0 缺陷。

## 已核实为正确
- 「Dervla 一天比一天放肆」：原文 `She was growing cheekier by the day.`（ch07），是叙述者对她的评价。
- 「这是出事以来第一次」：原文 `For the first time since his accident`，不是审查杜撰。
- 「她知道了」：只是 Lorcan 的结论，md 未把它写成事实。
