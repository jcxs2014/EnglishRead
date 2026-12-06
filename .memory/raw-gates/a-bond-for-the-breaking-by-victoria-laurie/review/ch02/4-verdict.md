# ch02 判定表（R5）

覆盖：R1 12 条事实 / 8 条关系 / 9 个数字；R2 `chapter.sh --json` 10 块，verdict `ok`；R3 见 `3-diff.md`；R4 10/10 块逐块核。语料：`text/ch02_chapter_2.txt`。

| 断言 | 证据（章:行/区间） | 结论 | 档位 |
|---|---|---|---|
| Gib 凌晨三点半回到 Dovey 家 | ch02:12–48 `Gib arrived around three-thirty a.m.` | md 只写“凌晨归来” | 提示 |
| Elric 要 Dovey 当晚以女伴身份出席 HQ 接待会 | ch02:1008–1059 `Elric wants me to attend a reception tonight at HQ.` | 一致 | 正确 |
| Elric 要 Gib 到场是“show of allegiance”，不是真想见他 | ch02:2715–2772 | 一致 | 正确 |
| 拒绝出席会成为 Elric 杀他的又一个理由 | ch02:2849–2876 `one more reason to kill you` | md 未收，属威胁细节 | 提示 |
| Gib 当天监视 Di Pietro 仓库十八小时，无收获 | ch02:5270–5332 | md 正文未展开，导航提及支线 | 提示 |
| Ursula 无名指套着取不下的金环金币戒指 | ch02:13515–13562 `I can’t get it off` | 一致 | 正确 |
| 她戴上戒指的瞬间，另一枚消失并套住 Dex | ch02:17305–17345 `The second I did, the other disappeared.` | 一致 | 正确 |
| Dex 留言感谢戒指，说戴在他手上很好看 | ch02:19337–19406 | 一致 | 正确 |
| Ursula 数百年前用 Adolpho 的戒指毒杀 Pharo，耗尽保命法器 | ch02:14693–14751 | 一致 | 正确 |
| 块 6：音乐来自“咖啡机” | ch02:214–217（French press） | 物件错 | 阻断→已改 |
| 块 8：“连 Elric 也保不住她” | ch02:283 `wouldn’t spare her` | 方向错（应为不会饶过） | 阻断→已改 |
| 块 7：“指节周围的红肿” | `around the bauble` | 措辞偏差 | 提示→已改 |
| R4 施事：Dovey 判断、Ursula 戴戒指、Dex 留言、Adolpho 打造戒指 | 各块引语 + 原文 | 主语/受事一致 | 正确 |

## 已核实为正确

- 10 个引语块逐块核对，引语 ↔ 中文 ↔ 关键词 ↔ 为什么均围绕同一句；块 1–5、9–10 无错位。
- 施事三问：戒指是 Falcon 送的、Ursula 戴上的、第二枚套住 Dex；毒杀 Pharo 的是 Ursula，戒指是 Adolpho 打造；留言者是 Dex。方向均与原文 `by/to/from` 一致。
- 数字：3:30 / 18 小时 / 7:30 / 7 分钟 / 1883 / 75 年 / 6 个月，均逐字回原文。
- 机器层：逐字 10/10、关键词 0 红、中文密度合格、块数 10 在本书分布内。
- 修后 `chapter.sh` rc=0。结论：阻断 2（已改），提示 3。
