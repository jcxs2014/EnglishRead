# T1 自检 · taking-sides-by-rebecca-jenshak

抽样章号（先定后读）：ch01, ch05, ch09, ch13, ch17, ch21, ch25, ch29, ch33, ch39（39 章 → 1/4≈10；首末必含，其余等距）。理由：覆盖双 POV 起点、关系确立、身份揭穿、朋友审判、中段日常、教练线、怀孕转折、求婚与收束。

## 已修缺陷

1. 位置：`00_概述.md` 第二段
   改前：第一次约会在 MVP……Victor 突然出现，用「你配不上我妹妹」的姿态羞辱 Conrad，Whitney 当场带他离开，也第一次对哥哥发火。
   改后：第一次约会在 MVP，Conrad 紧张到几乎不说话，Whitney 以为他讨厌自己；邻桌男人因她的手机铃声发难，Conrad 却站出来护她，她仍失望离场，发誓不再和冰球运动员约会。
   原文依据：`text/ch05_chapter_4.txt:690-790`（邻桌男人发难、Conrad 起身、她离场）；Victor 的警告在约会前的电话里（:475-484），不在餐厅。

2. 位置：`00_概述.md` 第二段
   改前：Conrad 则在慈善赛上为她和 Victor 动手。
   改后：Conrad 则在对 Houston 的比赛里为她和 Victor 动手，两人各领五分钟大罚。
   原文依据：`text/ch11_chapter_10.txt:80-130`（Travis 挑衅、Victor 出拳、Conrad 还击、双方 5 分钟大罚）。

3. 位置：`00_情感节点.md` 节点一
   改前：Victor 把 Conrad 撞倒。
   改后：Victor 一记高杆打中 Conrad 的眉骨。
   原文依据：`text/ch01_prologue.txt:15-18`（four-minute double minor for high-sticking me in the face；左眉蝴蝶贴布）。

4. 位置：`ch01 prologue.md` 一句话总结
   改前：被 Victor 的垃圾话和暗肘拖出节奏。
   改后：被 Victor 的垃圾话和球杆暗算拖出节奏。
   原文依据：`text/ch01_prologue.txt:78`（clips me on the chin with the butt end of his stick）；无肘击。

5. 位置：`00_概述.md` 人物速查 / 人物弧光
   改前：搬进母亲留给她的老房子。
   改后：搬进母亲留给她和哥哥、哥哥让给她的老房子。
   原文依据：`text/ch12_chapter_11.txt`（母亲把房子留给两人，Victor 明确表示想让给她）。

6. 位置：`00_概述.md` Conrad 弧光
   改前：第一次在 MVP 外约她。
   改后：第一次在夏令营约她。
   原文依据：`text/ch04_chapter_3.txt:9`（camp 结束前问 Do you want to go out with me sometime?）；MVP 是第一次约会地点。

7. 位置：`00_概述.md` 第二段
   改前：他修她母亲留下的房子。
   改后：他陪她挑母亲留下的油漆色卡、一点点完成那些改造。
   原文依据：`text/ch12_chapter_11.txt:644-700`（Sloane 贴墙纸；Conrad 只给颜色意见）。

8. 位置：`00_金句精选.md` ㉙ 上下文
   改前：Whitney 自贬。
   改后：Whitney 说「只是我」，想让他放松。
   原文依据：`text/ch37_chapter_36.txt`（“Hey.”…“It’s just me.” → “Don’t you get it? You aren’t just anything.”）。

9. 位置：`ch05 chapter 4.md` 原句 7 读者提示
   改前：回收第二章的初见；同一个短语第二次出现。
   改后：该短语首次出现，却写得像旧感受。
   原文依据：`grep -rn "knock-the-wind" text/` 仅 ch05 一处，前章无此短语。

## 人判记录

- 总览三篇全篇人判：`00_概述.md` 六类逐条回 text（见上 1/2/5/6/7）；`00_情感节点.md` 10 节点 21 条引语逐条核说话人与事件（见 3，另核节点 2/3/4/5/7/9/10 均与原文一致）；`00_金句精选.md` 30 条说话人逐一核 POV/标签（②Kara、③Whitney、④Conrad、⑩Landon、⑭父亲、㉓Landon 等），㉙ 上下文已修（见 8）。
- assertion_scan：`review/t1-candidates.txt` 共 433 行（①11 / ②110 / ③? / ⑥? / ④⑤各抽 20 行）；①②③⑥ 全读，④⑤ 抽读 20 行。
- 抽样章复用素读清单：ch01/ch05/ch09/ch13/ch17/ch21/ch25/ch29/ch33/ch39 的 `production/chNN-suread.json` 锚点全命中；每章抽 2–3 条事实回源（ch05 约会现场、ch11 斗殴、ch18 比分 6–0、ch38 球衣 7 号、ch39 预产期 7/29 等）。

结论：查出 4 条阻断（1/2/3/4）+ 5 条收紧；≥3 ⇒ 自动进 T2 断言全扫（见 `t2-verdict.md`）。T1 为同会话自检，非异会话审查。
