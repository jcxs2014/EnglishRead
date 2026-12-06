# ch05 判定（R4）

覆盖声明：R1 素读 8 条（子代理盲读 text）→ R2 chapter.sh --json rc=0 → R3 对账 → R4 逐块 8/8。

| 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|
| 罗马代表为 Tatrius、Hadrian、Cappa；Helvetii 缺席 | text/ch05:7 | 成立 | — |
| Boii 被缴械，Obelix 向 Wotan 唱诵 | text/ch05:10 | 成立（md 未收） | 提示 |
| Khazumar 交斧，称斩首一百、没时间再磨 | text/ch05:19 | 成立 | — |
| Fortress Sight 十年前的失守与 Tok-Unis | text/ch05:100 | 成立（md 概括） | 提示 |
| 兽人来自 Mort-Orcis，Innok-Gor 在中央平原 | text/ch05:115 | 成立（md 未收） | 提示 |
| Hadea 有「门/钥匙」的传说 | text/ch05:145 | 成立 | — |
| 信使报兽人与哥布林在南方登陆 | text/ch05:205 | 成立 | — |
| Cappa 当众骂 Tatrius，Tatrius 拔匕被拦 | text/ch05:229 | 成立 | — |

块序：信使块（原 8）与 Cappa 爆发块（原 7）已按原文互换；structure.py order 本书 0 缺陷。

## 已核实为正确
- 「两千里格」不是「两千里」：text/ch05:145「two thousand leagues」，T3 已修单位。
- 「Very good timing」是 Khazumar 的自嘲，不是叙述者称赞敌人：text/ch05:205，md 归属正确。
