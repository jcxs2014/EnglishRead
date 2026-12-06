# 任务表 · Beyond Hell... Beyond Mordor (L R Wollacott)
- 体裁 novels 长篇 · 出版方只分了 5 个 Part（外加 Introduction），正文内无章号、无章题，结构信号是 `* * *` 场景分隔（实测 42 节）
- 分章：按场景节分章（先例：`the-butcher-of-the-forest`），相邻小场景合并到 1,100–3,400 词 ⇒ 25 章；切点逐字对账（拼接 == 整本，340,842 字符全等）
- 语料：`text/` 25 件；`verify_corpus.py --expect 25` PASS（来源：目录页 6 篇 + `* * *` 实测）
- 批次节奏：长篇约 1 章/批；每章 rc=0 立即提交，再开下一章；每批 gate.sh
- H1：`# NN. <英文小标题>`（本书无章题，标题按本章情节自拟；章节导航第一行注明所属 Part）

| 批 | 章 | 所属 | 标题 | 状态 | commit |
|---|---|---|---|---|---|
| 1 | ch01 | Introduction | Introduction | ✅ 9 块 rc=0 | d354c369c |
| 2 | ch02 | Part One: Storm | The Naked Legion | ✅ 4 块 rc=0 | a80ca0e93 |
| 3 | ch03 | Part One: Storm | The Palisade | ✅ 6 块 rc=0 | 323dbe7ad |
| 4 | ch04 | Part One: Storm | The Parley | ✅ 6 块 rc=0 | f6af09082 |
| 5 | ch05 | Part One: Storm | The Council Hut | ✅ 8 块 rc=0 | 72fa1dbce |
| 6 | ch06 | Part Two: Friendship | The Dwarves | ✅ 4 块 rc=0 | 9dcfd79d1 |
| 7 | ch07 | Part Two: Friendship | Learning Skii | ✅ 10 块 rc=0 | 431afd378 |
| 8 | ch08 | Part Two: Friendship | The Tunnel | ✅ 7 块 rc=0 | d29dc4283 |
| 9 | ch09 | Part Two: Friendship | The Defenders | ✅ 8 块 rc=0 | eef6d938f |
| 10 | ch10 | Part Two: Friendship | Igluk | ✅ 5 块 rc=0 | aad0289c6 |
| 11 | ch11 | Part Three: Bridge | The Bridge | ✅ 7 块 rc=0 | ee5e4f8da |
| 12 | ch12 | Part Three: Bridge | Denizens of Hell | ✅ 8 块 rc=0 | 23a6a92bf |
| 13 | ch13 | Part Three: Bridge | The Crossing | ✅ 6 块 rc=0 | 4b94994fa |
| 14 | ch14 | Part Three: Bridge | The Horde | ✅ 7 块 rc=0 | 33ccf158a |
| 15 | ch15 | Part Three: Bridge | The Relief | ✅ 4 块 rc=0 | 5b87d5dd5 |
| 16 | ch16 | Part Four: King's Fort | King's Fort | ✅ 8 块 rc=0 | 352d4e279 |
| 17 | ch17 | Part Four: King's Fort | Atronius | ✅ 8 块 rc=0 | 968b128da |
| 18 | ch18 | Part Four: King's Fort | The King of Dwarmania | ✅ 7 块 rc=0 | 6e644aaed |
| 19 | ch19 | Part Four: King's Fort | The Long Debate | ✅ 8 块 rc=0 | ada048272 |
| 20 | ch20 | Part Five: Traitors | Traitors | ✅ 6 块 rc=0 | c52ce1783 |
| 21 | ch21 | Part Five: Traitors | The Image | ✅ 7 块 rc=0 | 35da2f64b |
| 22 | ch22 | Part Five: Traitors | Remus | ✅ 8 块 rc=0 | 062d61af8 |
| 23 | ch23 | Part Five: Traitors | The Charge | ✅ 6 块 rc=0 | eb985db29 |
| 24 | ch24 | Part Five: Traitors | Medusa | ✅ 8 块 rc=0 | 1a6a8061e |
| 25 | ch25 | Part Five: Traitors | The Master Plan | ✅ 5 块 rc=0 | 809c08b0e |
| — | — | 总览三篇 | 00_概述 / 00_金句精选 / 00_情感节点 | ✅ overview 53 命中/0 查无/25 章全覆盖 | — |
| — | — | T1 自检 | t1-verdict.md / t1-candidates.txt / 台账一行 | | |

## T3 全量深审（2026-12-06）
- 25/25 章 R1→R4；13 阻断全修（块序 ch01/05/11、钥匙块、绑缚块、铁匠块、Flumpi 传念块、复原桥块、ch16 碰鼻归属、ch19 方向、ch20 婚姻因果、ch25 放逐/临死）。
- 产物：review/chNN/ 四件套 + 2026-12-06-复核与修复指令.md；台账一行（深·同会话）。
