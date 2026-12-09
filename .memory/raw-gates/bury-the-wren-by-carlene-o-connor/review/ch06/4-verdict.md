# ch06（Chapter 4）判定表

覆盖声明：全章 R1→R4（8 块）。R1 复用生产期素读；md 于 R1 之后重读。

| 断言 | 证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 原句 1：Lennon 站在混乱中、首次负责谋杀案 | ch06:4 | 主语是他；中文点名有同段依据 | 提示 |
| 原句 2：手推车男尸、Wren Boy 装、绿脸彩 | ch06:7 | 死者与装束正确 | 通过 |
| 原句 3：绳子、睁着的眼 | ch06:14 | 受事是死者，不是 Cormac | 通过 |
| 原句 4：Lorcan 指认 Rory 或同伙、无证据 | ch06:90 | 施事是 Lorcan，受事是 Rory | 通过 |
| 原句 5：Dervla 十六岁、Lorcan 告强奸 | ch06:100 | 年龄与关系正确 | 通过 |
| 原句 6：Cormac 翻垃圾桶找马头 | ch06:150 | 说话人是 Cormac | 通过 |
| 原句 7：King 有绳无人 | ch06:214 | Dimpna 是发现者 | 通过 |
| 原句 8：命案、马头游街、两只死鹪鹩 | ch06:250 | 三件事逐一对应 | 通过 |

## 机器层
- `chapter.sh --json` rc=0；引语查无 0；子项齐备。
- `structure.py order` 0 缺陷。

## 已核实为正确
- 「Garda Barry Lennon」：块引语虽从 `He stood` 起，上一句同段明写 `Garda Barry Lennon`（ch06:4），不是凭空安人。
- 「Dervla 第一时间认尸」：原文 `a young woman who rushed the scene seemed to think it’s Rory Bell` + `“Dervla Sweeney,” he supplied.`（ch06:1760–3566 区间），认尸是“似乎认为”，不是正式确认。
- 「Barb 从没见过 King 被牵绳」：原文 `But I’ve never seen that dog on a leash.`（ch06:226），是 Barb 说的。
