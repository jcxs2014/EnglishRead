# ch04 判定表（R5）

覆盖：R1 8 条事实 / 10 条关系 / 10 个数字；R2 `chapter.sh --json` 12 块，verdict `ok`；`structure.py order` 报块序 1 处（已修）；R3 见 `3-diff.md`；R4 12/12 块逐块核。语料：`text/ch04_chapter_4.txt`。

| 断言 | 证据（章:行/区间） | 结论 | 档位 |
|---|---|---|---|
| Falcon 卡片指向 Veda；Ursula 以为要去澳大利亚杀她 | ch04:125–171 | md 未收误会 | 提示 |
| Veda 本周在 Elric 宫廷，Radcliff 已解除效忠协议 | ch04:463–503 | 一致 | 正确 |
| Veda 战后力量部分恢复，能把门徒 spellbind 成 merlin | ch04:块 2 引语 | 一致 | 正确 |
| Elric 清晨上门，要 Dovey 扮演 doting companion，并要 Gib 出席 | ch04:1406–1466 | 一致 | 正确 |
| Dovey 说若可选择，她不会复合，因她与 Gib 在一起 | ch04:2282–2352 | 一致 | 正确 |
| Ursula 拒绝暗杀：Veda 不是敌人，她两百年前已不当刺客 | ch04:3892–3957 | 一致 | 正确 |
| Dovey 逼 Ursula 立誓“I’ll fight”，承诺咒生效 | ch04:5369–5424 | 一致 | 正确 |
| Falcon 骗 Ursula 收下戒指，要她配致命毒药，戒指已下毒 | ch04:18231–18281 | md 正文未复述，ch03 已写 | 提示 |
| Dex 抹黄油取戒失败；三人单独处理 | ch04:27388–27455 | “三人”一致，黄油未收 | 提示 |
| 块 8：Boris 是“卖家” | ch04:306–316（Boris 是 Finn 的成年 bearena） | 角色错 | 阻断→已改 |
| 块序：原句 9 在原文早于原句 8 | ch04:316 vs 382 | 倒置 | 阻断→已对调 |
| 块 10：Dex 靠近 Ursula 可能害死她/激活毒素 | 块 10 引语 | 施事/受事一致 | 正确 |

## 已核实为正确

- 12 个引语块逐块核对；块 1–7、9–12 的引语 ↔ 中文 ↔ 关键词 ↔ 为什么均围绕同一句。
- 施事三问：戒指是 Falcon 送的、Ursula 戴上、Dex 手上是另一枚；毒是 Falcon 下的；Boris 是 Finn 的 bearena（已纠正）；承诺咒的施事是 Dovey、受事是 Ursula。
- 数字：two centuries / thirty-eight / four merlins / 3 cm / level fifteen / level six / ten to twenty / a week / five hundred years / two-possibly three lives，均逐字回原文。
- 修后 `chapter.sh` rc=0、`structure.py order` 该章不再报错。结论：阻断 2（已改），提示 3。
