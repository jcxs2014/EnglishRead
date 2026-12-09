# ch14（Chapter 12）判定表

覆盖声明：全章 R1→R4（8 块）。R1 复用生产期素读；md 于 R1 之后重读。

| 断言 | 证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 原句 1：Sheila 门口邀她散步、她觉被伏击 | ch14:4 | 施事/感受归属正确 | 通过 |
| 原句 2：十天没说话加重悲伤 | ch14:20 | 数字属实 | 通过 |
| 原句 3：她俩都会是头号嫌疑人 | ch14:40 | 是 Sheila 的话 | 提示（已修引文） |
| 原句 4：马头人跑得快、雪中像慢动作 | ch14:60 | 追赶者是 Dimpna | 通过 |
| 原句 5：马头摘下是 Donnecha | ch14:70 | 身份正确 | 提示（已删无据断言） |
| 原句 6：马头丢在街心、拉车人跑了 | ch14:75 | 是 Donnecha 捡到的 | 通过 |
| 原句 7：酒吧与彩灯熄灭、停电 | ch14:268 | 时间点正确 | 通过 |
| 原句 8：Donnecha 为何致哀 | ch14:349 | 问话人是 Sheila | 通过 |

## 机器层
- `chapter.sh --json` rc=0；引语查无 0。
- `structure.py order` 0 缺陷。

## 已核实为正确
- 「她正盯着手机」：原文紧接 `as she glanced at my phone. Barely any bars. Just as she was staring at it`（ch14:268），`it` 指手机。
- Donnecha 的确对 Sheila 说过 `I’m really sorry for your loss`（ch14:262），结尾的质疑由此而来，不是错指。
- 「十天没联系」：原文 `Ten days of not speaking`，非审查添加。
