# 任务表 · Dark Reading Matter（Jasper Fforde, 2026）

- 书目录：`notes/books/mystery-thriller/dark-reading-matter-by-jasper-fforde/`
- 体裁：mystery-thriller（5 项导航：一句话概括 / 情感弧线位置 / 线索结构 / 人物弧线 / 叙事手法；4 子项：中文理解 / 关键词 / 为什么这样写 / 读者视角提示）
- 语料：`text/ch01..ch44`（44 个文本篇目；extract_chapters.py --min-len 200）
  - 来源：目录页 nav.xhtml 列出 42 条文本篇目，spine 中目录未列但正文可读的 f036 Playlist 与 f042 "God I love you" 2 条 → 44；`verify_corpus.py --expect 44` PASS
  - 跳过 14 页非正文：封面 / Front piece / Also by / 书名 / 版权 / 献词 / 半书名 / 致谢 / 5 张图片页
  - 本书书内编号有意跳号、重号（Chapter 13 拆成 9 段排在 Chapter 21 之后；18–21 各出现两次；缺 24–27）；**文件章号按 epub spine 顺序 ch01–ch44**，H1 照录篇题
- 批次节奏：长篇按 1 章/批（子代理每批 ≤3 章并行，每章独立子代理）；每章 `chapter.sh` rc=0 后 pathspec 提交
- 总览三篇：最后一章后写（00_概述 / 00_金句精选 / 00_情感节点）
- 完工：gate.sh EXIT=0 + structure.py order 0 缺陷 + T1 自检三件产物

| 文件号 | 书内篇题 | 块数 | 状态 | commit |
|---|---|---|---|---|
| ch01 | Important note from the author | 4 | ✅ rc=0 | 57ebd36c8 |
| ch02 | Novel kick | 2 | ✅ rc=0 | see git log |
| ch03 | Chapter 1: I'm Back | 12 | ✅ rc=0 | see git log |
| ch04 | Chapter 2: Breakfast & Narrator | 15 | ✅ rc=0 | see git log |
| ch05 | Chapter 3: Day Player | 12 | ✅ rc=0 | see git log |
| ch06 | Chapter 4: Jenny | 14 | ✅ rc=0 | see git log |
| ch07 | Chapter 5: Friday on Remand | 14 | ✅ rc=0 | see git log |
| ch08 | Chapter 6: Library | 14 | ✅ rc=0 | see git log |
| ch09 | Chapter 7: Spike | 14 | ✅ rc=0 | see git log |
| ch10 | Chapter 8: Norman Johnson | 10 | ✅ rc=0 | see git log |
| ch11 | Previously, on Dark Reading Matter | 2 | ✅ rc=0 | see git log |
| ch12 | Chapter 8: Norman Johnson (2) | 7 | ✅ rc=0 | see git log |
| ch13 | Chapter 9: The Wingco | 10 | ✅ rc=0 | see git log |
| ch14 | Chapter 10: Ashes | 12 | ✅ rc=0 | see git log |
| ch15 | Chapter 11: Wantage Bound | 14 | ✅ rc=0 | see git log |
| ch16 | Chapter 12: Shakesmania | 12 | ✅ rc=0 | see git log |
| ch17 | Chapter 14: Substation Hotel | 11 | ✅ rc=0 | see git log |
| ch18 | Chapter 15: Married Before | 8 | ✅ rc=0 | see git log |
| ch19 | Chapter 16: Roger Thatt | 8 | ✅ rc=0 | see git log |
| ch20 | Chapter 17: Arctic Roll | 11 | ✅ rc=0 | see git log |
| ch21 | Chapter 18: Lola Resurget | 9 | ✅ rc=0 | see git log |
| ch22 | Chapter 19: Model Village | 6 | ✅ rc=0 | see git log |
| ch23 | Chapter 20: Philaticide | 10 | ✅ rc=0 | see git log |
| ch24 | Chapter 21: End of Watch | 12 | ✅ rc=0 | see git log |
| ch25 | Email | 4 | ✅ rc=0 | see git log |
| ch26 | Sunday 16th February 2025 | 15 | ✅ rc=0 | see git log |
| ch27 | Chapter 18: Goliath Resurget | 10 | ✅ rc=0 | see git log |
| ch28 | Chapter 19: The CEO | 11 | ✅ rc=0 | see git log |
| ch29 | Dark Reading Matter Playlist | 2 | ✅ rc=0 | see git log |
| ch30 | God I love you | 6 | ✅ rc=0 | see git log |
| ch31 | Chapter 20: Thornfield Hall | 11 | ✅ rc=0 | see git log |
| ch32 | Chapter 21: Being Landen | 10 | ✅ rc=0 | see git log |
| ch33 | Chapter 13: The Church at Capel-y-ffin | 7 | ✅ rc=0 | see git log |
| ch34 | Chapter 13: Mount Pleasant | 8 | ✅ rc=0 | see git log |
| ch35 | Chapter 13: Reservoir near the Church of St. Stephen | 2 | ✅ rc=0 | see git log |
| ch36 | Chapter 13: Milton | 6 | ✅ rc=0 | see git log |
| ch37 | Chapter 13: Cross Lewis Number | 9 | ✅ rc=0 | see git log |
| ch38 | Chapter 13: 14th May 1931 | 7 | ✅ rc=0 | see git log |
| ch39 | Chapter 13: A Penguin | 11 | ✅ rc=0 | see git log |
| ch40 | Chapter 13: Thatt Man Out | 4 | ✅ rc=0 | see git log |
| ch41 | Chapter 13: Game Over | 9 | ✅ rc=0 | see git log |
| ch42 | Chapter 22: Wantage Has Fallen | 11 | ✅ rc=0 | see git log |
| ch43 | Chapter 23: Gods from the Machine | 8 | ✅ rc=0 | see git log |
| ch44 | Chapter 28: Gone Girl | 15 | ✅ rc=0 | see git log |
| 00_ 三篇 | — | 3 | ✅ 完稿 | see git log |
| T1 自检 | — | 10 抽样 | ✅ 完稿 | see review/ |
