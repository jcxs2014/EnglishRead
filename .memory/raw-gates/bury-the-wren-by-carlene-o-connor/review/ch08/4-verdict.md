# ch08（Chapter 6）判定表

覆盖声明：全章 R1→R4（9 块）。R1 复用生产期素读；md 于 R1 之后重读。

| 断言 | 证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 原句 1：King 焦躁、石屋风景 | ch08:4 | 狗的反应是现场观察 | 通过 |
| 原句 2：皮卡在、人不在 | ch08:20 | 施事/证据方向正确 | 通过 |
| 原句 3：Sheila 宣布彻底分手 | ch08:49 | 说话人是 Sheila | 通过 |
| 原句 4：Dervla 缠着 Paul、拿 Rory 挑动他 | ch08:60 | 是 Sheila 的说法 | 通过 |
| 原句 5：陶瓷青蛙下的钥匙、旧玩笑 | ch08:120–133 | 钥匙是她找到的；Paul 的回答确在原文 | 通过 |
| 原句 6：地毯歪斜、Paul 一向有条理 | ch08:140 | 观察者是 Dimpna | 通过 |
| 原句 7：Paul 躺在床脚天窗下 | ch08:151 | 位置逐字对应 | 通过 |
| 原句 8：无呼吸、冰冷发蓝、尸僵 | ch08:151 | 受事是 Paul | 通过 |
| 原句 9：第三只鹪鹩 | ch08:166 | 计数正确 | 通过 |

## 机器层
- `chapter.sh --json` rc=0；引语查无 0。
- `structure.py order` 0 缺陷。

## 已核实为正确
- 「不到二十四小时、与 Rory 相同」：原文 `he had most likely died less than twenty-four hours ago. It had been the same with Rory Bell.`（ch08:166）。
- 「拖尸体的推测」：原文 `If someone had been dragging Paul’s body from this room to his bedroom, it was exactly how the rug would look.`（ch08:166）——不是审查加戏。
- 「人都是懒的」：原文 `Humans are lazy.`（Paul 的回答，ch08:133）。
