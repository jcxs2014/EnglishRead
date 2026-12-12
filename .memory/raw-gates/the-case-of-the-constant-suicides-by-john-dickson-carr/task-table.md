# 任务表 · The Case of the Constant Suicides（John Dickson Carr, 1941）

- 书目录：`notes/books/mystery-thriller/the-case-of-the-constant-suicides-by-john-dickson-carr/`
- 体裁：mystery-thriller（5 项导航：一句话概括 / 情感弧线位置 / 线索结构 / 人物弧线 / 叙事手法；4 子项）
- 语料：`text/ch01..ch20`（20 章，已剔除 Introduction / Discussion Questions / 出版社书单 / 版权页），`verify_corpus.py` PASS
- 批次节奏：长篇按 1 章/批，每章 `chapter.sh` rc=0 后 pathspec 提交
- 总览三篇：最后一章后写（00_概述 / 00_金句精选 / 00_情感节点）
- 完工：gate.sh EXIT=0 + structure.py order 0 缺陷 + T1 自检三件产物

| 章 | 块数 | 状态 | commit |
|---|---|---|---|
| ch01 | 10 | ✅ rc=0 | 954cd5bc0 |
| ch02 | 10 | ✅ rc=0 | 4117ff788 |
| ch03 | 10 | ✅ rc=0 | 见 git log |
| ch04 | 10 | ✅ rc=0 | 见 git log |
| ch05 | 10 | ✅ rc=0 | 见 git log |
| ch06 | 10 | ✅ rc=0 | 见 git log |
| ch07 | 10 | ✅ rc=0 | 见 git log |
| ch08 | 10 | ✅ rc=0 | 见 git log |
| ch09 | 10 | ✅ rc=0 | 见 git log |
| ch10 | 10 | ✅ rc=0 | 见 git log |
| ch11 | 10 | ✅ rc=0 | 见 git log |
| ch12 | 10 | ✅ rc=0 | 见 git log |
| ch13 | 10 | ✅ rc=0 | 见 git log |
| ch14 | 10 | ✅ rc=0 | 见 git log |
| ch15 | 10 | ✅ rc=0 | 见 git log |
| ch16 | 10 | ✅ rc=0 | 见 git log |
| ch17 | 10 | ✅ rc=0 | 见 git log |
| ch18 | 10 | ✅ rc=0 | 见 git log |
| ch19 | 10 | ✅ rc=0 | 见 git log |
| ch20 | 10 | ✅ rc=0 | 见 git log |
| 00_ 三篇 | — | ✅ 完成（概述 8 段 / 金句 30 / 节点 9） | 1dd5e1e28 |
| T1 自检 | — | ✅ 完成（抽 5 章，阻断 5 全修，T2 338 行全读） | — |
| T3 深审 | — | ✅ 20/20 章 R1→R4（阻断 10 + 提示 30 全改；异会话） | 见 git log |
