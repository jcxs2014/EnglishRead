# The Chaperones (Amy Meyerson) · 任务表

- 体裁：mystery-thriller（推理 / 悬疑长篇，多 POV：Sofía / Charles / Mona / Stella / Emmy 交替，That night  interlude 与编号 Chapter 交错）
- 结构：epub Contents（c60.xhtml）bullet 实测叙事节 68 件（`That night, 2:03 a.m.` 至末节 Sofía）；Book Club Questions / Acknowledgments / About the Author / Extended Descriptions（Map 说明）为非叙事尾料，已移出 `text/`（epub 仍在 `library/`）
- 语料：`verify_corpus.py --expect 68 --expect-source "epub Contents c60.xhtml bullet实测"` PASS（FAIL 0 / WARN 1：ch05 疑似页码 bleed，选句/例句避开粘连点；anchors ch01=Sofía,Javi 等双向 OK，共享人物已豁免）
- H1：`# NN. <节标题>`（照 text 首行标题，如 `# 01. That night, 2:03 a.m.`）；导航 5 项 / 精读 4 子项（中文理解 / 关键词 / 为什么这样写 / 读者视角提示，mystery profile）
- 批次节奏：长篇约 1 章/次起草（30-writing §6）；每章 `chapter.sh` rc=0 后立刻 pathspec commit；每批 commit 前 `gate.sh`；执行规则 §3 首章试产，ch01 验收后再批量
- 块数：新书 2–15 块硬限，按 chapter.sh 篇幅建议区间（约每 1,000 词 2–4 块）；引语 1–3 句 / 30–70 词，>100 词按句界拆
- 词汇：每章 `## 本章词汇` 三档表，词条走 `vocab_candidates.py` 只做减法，例句逐字取自本章 `text/`

| 章 | 词数 | 节标题（text/ 首题） | 状态 | commit |
|---|---|---|---|---|
| ch01 | 1328 | That night, 2:03 a.m. | 试产完工（4 块，chapter.sh rc=0） | a70034472 |
| ch02 | 1351 | Chapter One: Friday Morning, 7:00 a.m., nineteen hours earlier | 完工（4 块，chapter.sh rc=0） | 47df70940 |
| ch03 | 1811 | Sofía, the single mom | 完工（6 块，chapter.sh rc=0） | 3f352418b |
| ch04 | 3475 | Charles, the stay-at-home dad | 完工（6 块，chapter.sh rc=0） | ea1ca30c0 |
| ch05 | 3321 | Mona, the PTA mom | 待写 | |
| ch06 | 3108 | Emmy, the park ranger | 待写 | |
| ch07 | 638 | That night, 2:17 a.m. | 待写 | |
| ch08 | 1814 | Chapter Two: Friday morning, 11:18 a.m., fourteen and three-quarters hours earlier | 待写 | |
| ch09 | 812 | That night, 2:21 a.m. | 待写 | |
| ch10 | 2393 | Chapter Three: Friday Morning, 11:48 a.m., fourteen hours earlier | 待写 | |
| ch11 | 2545 | Charles, the stay-at-home dad | 待写 | |
| ch12 | 2268 | Mona, the PTA mom | 待写 | |
| ch13 | 2494 | Stella, the art teacher | 待写 | |
| ch14 | 1900 | Emmy, the park ranger | 待写 | |
| ch15 | 1225 | That night, 2:41 a.m. | 待写 | |
| ch16 | 621 | Chapter Four: Friday afternoon, 2:02 p.m., twelve hours earlier | 待写 | |
| ch17 | 2853 | Charles, the stay-at-home dad | 待写 | |
| ch18 | 1635 | Stella, the art teacher | 待写 | |
| ch19 | 2140 | Sofía, the single mom | 待写 | |
| ch20 | 1457 | Emmy, the park ranger | 待写 | |
| ch21 | 1712 | That night, 3:14 a.m. | 待写 | |
| ch22 | 1809 | Chapter Five: Friday afternoon, 2:54 p.m., eleven hours earlier | 待写 | |
| ch23 | 1993 | Mona, the PTA mom | 待写 | |
| ch24 | 1623 | Emmy, the park ranger | 待写 | |
| ch25 | 830 | That night, 3:57 a.m. | 待写 | |
| ch26 | 2723 | Chapter Six: Friday afternoon, 3:47 p.m., ten hours earlier | 待写 | |
| ch27 | 210 | That night, 4:08 a.m. | 待写 | |
| ch28 | 978 | Chapter Seven: Friday afternoon, 4:17 p.m., nine and three-quarters hours earlier | 待写 | |
| ch29 | 1327 | Charles, the stay-at-home dad | 待写 | |
| ch30 | 1295 | Sofía, the single mom | 待写 | |
| ch31 | 227 | That night, 4:10 a.m. | 待写 | |
| ch32 | 1560 | Chapter Eight: Friday afternoon, 5:15 p.m., eight and three-quarters hours earlier | 待写 | |
| ch33 | 1704 | Sofía, the single mom | 待写 | |
| ch34 | 1538 | Emmy, the park ranger | 待写 | |
| ch35 | 1137 | Stella, the art teacher | 待写 | |
| ch36 | 904 | Mona, the PTA mom | 待写 | |
| ch37 | 571 | That night, 4:12 a.m. | 待写 | |
| ch38 | 2179 | Chapter Nine: Friday evening, 8:30 p.m., five and a half hours earlier | 待写 | |
| ch39 | 1307 | Stella, the art teacher | 待写 | |
| ch40 | 770 | Emmy, the park ranger | 待写 | |
| ch41 | 612 | Mona, the PTA mom | 待写 | |
| ch42 | 1388 | Charles, the stay-at-home dad | 待写 | |
| ch43 | 284 | That night, 4:16 a.m. | 待写 | |
| ch44 | 185 | Chapter Ten: Saturday morning, 1:15 a.m., forty-five minutes earlier | 待写 | |
| ch45 | 942 | Mona, the PTA mom | 待写 | |
| ch46 | 918 | Stella, the art teacher | 待写 | |
| ch47 | 199 | Charles, the stay-at-home dad | 待写 | |
| ch48 | 1167 | That night, 4:21 a.m. | 待写 | |
| ch49 | 1842 | Chapter Eleven: Saturday morning, 1:30 a.m., thirty minutes earlier | 待写 | |
| ch50 | 855 | Stella, the art teacher | 待写 | |
| ch51 | 522 | That night, 4:36 a.m. | 待写 | |
| ch52 | 1050 | Chapter Twelve: Saturday morning, 1:39 a.m., twenty-one minutes earlier | 待写 | |
| ch53 | 919 | Stella, the art teacher | 待写 | |
| ch54 | 382 | That night, 4:40 a.m. | 待写 | |
| ch55 | 351 | Chapter Thirteen: Saturday morning, 1:47 a.m., thirteen minutes earlier | 待写 | |
| ch56 | 1190 | Stella, the art teacher | 待写 | |
| ch57 | 554 | Chapter Fourteen: Saturday morning, 4:44 a.m., two and three-quarters hours later | 待写 | |
| ch58 | 1344 | Sofía, the single mom | 待写 | |
| ch59 | 1528 | Mona, the PTA mom | 待写 | |
| ch60 | 246 | Emmy, the park ranger | 待写 | |
| ch61 | 552 | Mona, the PTA mom | 待写 | |
| ch62 | 139 | Emmy, the park ranger | 待写 | |
| ch63 | 1604 | Chapter Fifteen: Saturday morning, 5:17 a.m., three and a quarter hours later | 待写 | |
| ch64 | 1345 | Mona, the PTA mom | 待写 | |
| ch65 | 2395 | Charles, the stay-at-home dad | 待写 | |
| ch66 | 1689 | Chapter Sixteen: Saturday afternoon, 2:00 p.m., twelve hours later | 待写 | |
| ch67 | 777 | Emmy, the park ranger | 待写 | |
| ch68 | 1635 | Sofía, the single mom | 待写 | |
