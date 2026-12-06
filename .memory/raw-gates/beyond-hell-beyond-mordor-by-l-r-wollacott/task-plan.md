# 任务表 · Beyond Hell... Beyond Mordor (L R Wollacott)
- 体裁 novels 长篇 · 出版方只分了 5 个 Part（外加 Introduction），正文内无章号、无章题，结构信号是 `* * *` 场景分隔（实测 42 节）
- 分章：按场景节分章（先例：`the-butcher-of-the-forest`），相邻小场景合并到 1,100–3,400 词 ⇒ 25 章；切点逐字对账（拼接 == 整本，340,842 字符全等）
- 语料：`text/` 25 件；`verify_corpus.py --expect 25` PASS（来源：目录页 6 篇 + `* * *` 实测）
- 批次节奏：长篇约 1 章/批；每章 rc=0 立即提交，再开下一章；每批 gate.sh
- H1：`# NN. <英文小标题>`（本书无章题，标题按本章情节自拟；章节导航第一行注明所属 Part）

| 批 | 章 | 所属 | 标题 | 状态 | commit |
|---|---|---|---|---|---|
| 1 | ch01 | Introduction | Introduction | ✅ 9 块 rc=0（块数 ⚠️ 9 > 建议 4–7） | |
| 2 | ch02 | Part One: Storm | The Naked Legion | | |
| 3 | ch03 | Part One: Storm | The Palisade | | |
| 4 | ch04 | Part One: Storm | The Parley | | |
| 5 | ch05 | Part One: Storm | The Council Hut | | |
| 6 | ch06 | Part Two: Friendship | The Dwarves | | |
| 7 | ch07 | Part Two: Friendship | Learning Skii | | |
| 8 | ch08 | Part Two: Friendship | The Hund | | |
| 9 | ch09 | Part Two: Friendship | The Tunnel | | |
| 10 | ch10 | Part Two: Friendship | Igluk | | |
| 11 | ch11 | Part Three: Bridge | The Orc Mage | | |
| 12 | ch12 | Part Three: Bridge | Denizens of Hell | | |
| 13 | ch13 | Part Three: Bridge | The Crossing | | |
| 14 | ch14 | Part Three: Bridge | The Horde | | |
| 15 | ch15 | Part Three: Bridge | The Relief | | |
| 16 | ch16 | Part Four: King's Fort | King's Fort | | |
| 17 | ch17 | Part Four: King's Fort | Atronius | | |
| 18 | ch18 | Part Four: King's Fort | The King of Dwarmania | | |
| 19 | ch19 | Part Four: King's Fort | The Long Debate | | |
| 20 | ch20 | Part Five: Traitors | Traitors | | |
| 21 | ch21 | Part Five: Traitors | The Image | | |
| 22 | ch22 | Part Five: Traitors | Remus | | |
| 23 | ch23 | Part Five: Traitors | The Charge | | |
| 24 | ch24 | Part Five: Traitors | Medusa | | |
| 25 | ch25 | Part Five: Traitors | The Master Plan | | |
| — | — | 总览三篇 | 00_概述 / 00_金句精选 / 00_情感节点 | | |
| — | — | T1 自检 | t1-verdict.md / t1-candidates.txt / 台账一行 | | |
