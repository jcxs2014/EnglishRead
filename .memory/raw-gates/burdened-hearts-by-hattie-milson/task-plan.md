# 任务表 · burdened-hearts-by-hattie-milson

> 《Burdened Hearts: A Marriage in Crisis Romance》Hattie Milson（版权页 "Copyright © 2026 by Hattie Milson"，独立出版）。体裁 `novels`（言情 / 婚姻危机 / 双 POV 交替 / 分离后二次机会）。全书 **25 章 + Epilogue = 26 件正文**。零子代理主会话直写。

## 0. 已完成（开工前置）

- [x] 语料层：`text/` ch01–ch26（**文件号 = 书内章号，零偏移**）
      - 提取自 `library/Burdened Hearts A Marriage in Crisis Romance (Hattie Milson)….epub`
      - **装置件处置**：提取首件 `ch01_about.txt` = 封底宣传页（"Thirteen years of marriage…" + "Note: This book does not contain cheating."），**非正文，已移到 `text/../.stage-text/` 不参与精读**；titlepage / Title Page / Copyright / Contents / Content Warning / Also by 均无标签自动跳过
      - **重排**：原 ch02–ch27 = 第 1–25 章 + Epilogue → 零偏移改名 ch01–ch26（ch26 = Epilogue）
      - `verify_corpus.py --expect 26 --expect-source 目录页25章+Epilogue --anchors ch01=Jenna;ch02=Oliver --shared Jenna,Oliver` **PASS（FAIL 0 / WARN 0）**
- [x] 契约：`bookform.py --contract`（novels / 导航 5 项「一句话概括·情感弧线位置·Tropes 兑现/反转·人物弧线·叙事手法」/ 4 子项 / 块数 2–15 / 词表三档表）
- [x] 任务规划：本表；批次节奏 = 长篇约 1 章/次

## 1. 章节清单（26 件，文件号 = 书内章号，零偏移）

> 原文章题形态：`Chapter N` + 换行 POV 名（`Jenna` / `Oliver`），Epilogue 无编号 ⇒ H1 用 `# NN. Chapter N`（POV 写进文件名与导航），末章 `# 26. Epilogue`。md 文件名 `ch<NN> <keyplot>.md`，写完该章时定名回填。

| # | 原文章题 | 词数 | md 文件名 | commit | 状态 |
|---|---|---|---|---|---|
| 01 | Chapter 1 · Jenna | 1559 | ch01 the salmon and the six minute dinner.md | 6db89b6b3 | rc=0 ✅ |
| 02 | Chapter 2 · Oliver | 1593 | ch02 twelve minutes and the empty driveway.md | fc852f21f | rc=0 ✅ |
| 03 | Chapter 3 · Jenna | 2324 | ch03 motel twenty four and the ten hour road.md | 5749bef87 | rc=0 ✅ |
| 04 | Chapter 4 · Oliver | 1144 | ch04 logistics and the stairs.md | 71c90d490 | rc=0 ✅ |
| 05 | Chapter 5 · Jenna | 3767 | ch05 porch refusal and thailand.md | 08a3c61fb | rc=0 ✅ |
| 06 | Chapter 6 · Oliver | 1544 | ch06 the backyard and the bare left hand.md | 658992dbc | rc=0 ✅ |
| 07 | Chapter 7 · Jenna | 2082 | ch07 the barbecue and the ring.md | b0e628304 | rc=0 ✅ |
| 08 | Chapter 8 · Oliver | 2120 | ch08 the jacket and ethans steps.md | 912bc7047 | rc=0 ✅ |
| 09 | Chapter 9 · Jenna | 1650 | ch09 lunch with leo and the vietnam offer.md | 6a28e9a45 | rc=0 ✅ |
| 10 | Chapter 10 · Oliver | 2021 | ch10 the airport and the seven years.md | 0ca04e2a0 | rc=0 ✅ |
| 11 | Chapter 11 · Jenna | 1779 | ch11 the apartment and the bookstore.md | 202f55bc4 | rc=0 ✅ |
| 12 | Chapter 12 · Oliver | 2897 | ch12 the accidental dinner at delucas.md | 8f14820c3 | rc=0 ✅ |
| 13 | Chapter 13 · Jenna | 1644 | ch13 the call to mom and simon.md | e45375015 | rc=0 ✅ |
| 14 | Chapter 14 · Oliver | 2136 | ch14 the offer and the storm.md | pending | rc=0 ✅ |
| 15 | Chapter 15 · Jenna | 2421 | | | |
| 16 | Chapter 16 · Oliver | 2540 | ch16 one step at a time.md | d1dfc791e | rc=0 ✅ |
| 17 | Chapter 17 · Jenna | 2080 | ch17 the test and veronicas party.md | a3523dcfb | rc=0 ✅ |
| 18 | Chapter 18 · Oliver | 1923 | ch18 the diner and the second kneeling.md | ca73806e6 | rc=0 ✅ |
| 19 | Chapter 19 · Jenna | 1752 | ch19 the thai dinner and the first date.md | 93907a188 | rc=0 ✅ |
| 20 | Chapter 20 · Oliver | 1908 | ch20 two weeks and the motion.md | 9cafe9c48 | rc=0 ✅ |
| 21 | Chapter 21 · Jenna | 2785 | ch21 the white house and the lasagna.md | 5b3c7a9e0 | rc=0 ✅ |
| 22 | Chapter 22 · Oliver | 1898 | ch22 the best morning.md | dcefe1376 | rc=0 ✅ |
| 23 | Chapter 23 · Jenna | 2139 | ch23 the family dinner and the porch.md | see commit | rc=0 ✅ |
| 24 | Chapter 24 · Oliver | 1576 | | | |
| 25 | Chapter 25 · Jenna | 2073 | | | |
| 26 | Epilogue | 1218 | ch26 epilogue the sunscreen saturday.md | af0d45b4e | rc=0 ✅ |

## 2. 完工清单

- [x] 26 章 md + 总览三篇（00_概述 / 00_金句精选 / 00_情感节点）
- [x] `bash scripts/gate.sh` EXIT=0（2026-12-09，引文 327/327 + 总览 65/65）
- [x] T1 自检三件产物（t1-verdict.md / t1-candidates.txt / 台账一行，审查方填 `自检`）
- [ ] 协作板 + 工作日志（post_collab.py）
