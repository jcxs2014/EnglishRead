# T2 断言全扫结论 · surely-christmas-by-camilla-evergreen

触发：T1 阻断 4 条（≥3 自动进 T2）。扫描口径：`assertion_scan.py` 六类候选 **407 行全读**（①相对章号 21 · ②绝对断言 114 · ③年龄数字 118 · ⑥场景方位 9 · ⑤方向施受 18 · ④亲属身份 113），逐行对照 text/ 原文；修复后重跑候选并复核差异行。

## 新查出（全修）

| # | 位置 | 改前 | 改后 | 原文依据 |
|---|---|---|---|---|
| 1 | ch20·块2 分析 | 「六个『可能』」 | 「五个『可能』」 | ch20 原文 5 个 could：wreck / plane / fire / lightning / bear |
| 2 | ch13·导航 | 「她在门口与 August 尖叫相拥」 | 「她在停车场与 August 尖叫相拥」 | ch13「packed parking lot…leaps from the truck…middle of the road」 |
| 3 | ch16·导航 | 「父亲以『你怀孕了吧』开场」 | 「父亲质问『你怀孕了吧』」 | ch16 父亲首句是「Devina…come to your senses」，怀孕句在数轮之后 |
| 4 | ch19·导航 | 「换来她一句『今晚很暖心』」 | 「换来她一句『今天很暖心』」 | ch19 原文「Today was…comforting.」 |
| 5 | ch14·人物弧线 | 「Wynnter 挨骂不还口」 | 「尽量不与母亲对骂」 | ch14 他当面答「No」并解释道歉信，并非不还口 |

## 核过无错（要点）

- 数字链：24 岁（ch03/ch08/ch09）· 十年七个月十三天（ch03/ch05）· 十年九个月零二天（ch18）· 十年九个月十三天（ch22）· 十年九个月二十天（ch23）· 十天（ch21）· 三周（ch11）· 两周/第六天（ch08）· 二十分钟（ch17）——逐条与各章 text 对上。
- 亲属与关系：August 是 Wynnter 的妹妹（ch03「my stinky brother」）· Alister 是 August 的丈夫（ch02/ch05）· Granee（Leeann）是两人的祖母（ch12）· Forrest 是 Damion 的朋友（ch06）· Fawn 是 Mirabelle 的朋友（ch06）· Mr. & Mrs. Winslow 是 Wynnter 的父母（ch09/ch16）· Mrs. Rosier（Marissa）是 December 的母亲（ch14/ch19）· December 全名 Devina Jewel Rosier（ch23）。
- 施受与场景：ch14 母亲「我女儿不会嫁给你儿子」· ch16 请柬按在父亲胸口 · ch20 手机被父亲打飞后碾碎 · ch23 父亲牵她走红毯并交付给 Wynnter——均与本方/受方一致。
- 修复后：受影响章 `chapter.sh` 全 rc=0；整书 `gate.sh` EXIT=0。

## 覆盖与说明

- 候选 407/407 行全读，非抽样；差异行（T1/T2 修复处）逐条回读。
- 未做：T3 深审（异会话 R1 盲读 + 四件套），待用户发起。
- 台账：与本文件同日追加两行（T1 自检 / T2 断言全扫），审查方均填 `自检`。
