# Body Shop (K.A. Knight) · 任务表

- 体裁：novels（言情 / 暗黑情感长篇，多 POV：Stevie / Keir（Grimm）/ Alistair 第一人称交替）
- 结构：epub 51 章 + Epilogue；`text/` 52 件（ch01–ch52）；前置页与 Other Books 已剔
- 语料：`verify_corpus PASS`（expect 52；anchors 每章=Stevie；FAIL 0 / WARN 0）；已剥每章首行 epub 锚点 id（`c5J` 类）
- H1：`# NN. Chapter N`（ch52 用 `# 52. Epilogue`）；导航 5 项 / 精读 4 子项（novels profile）
- 批次节奏：1 章/次起草；每章 `chapter.sh` rc=0 后立刻 pathspec commit；每批前 `gate.sh`
- 块数：按 chapter.sh 建议区间（约每 1,000 词 2–4 块），硬限 2–15；引语 1–3 句 / 30–70 词

| 章 | 文件名 | 词数 | 内容 | 状态 | commit |
|---|---|---|---|---|---|
| ch01 | ch01 the body shop.md | 1406 | 餐厅摊牌/入行五年/大单出发 | 完工 | a04cada01 |
| ch02 | ch02 the cleaners arrive.md | 1741 | 宅邸清理现场/局长来电/记住名字 | 完工 | ad86f0f82 |
| ch03 | ch03 shockblade.md | 1547 | 前台调情/派清理衣物/夜战刀场 | 完工 | ad86f0f82 |
| ch04 | ch04 mr vale.md | 1885 | 俱乐部杀 Andre/点名清理/Mr. Vale | 完工 | ad86f0f82 |
| ch05 | ch05 following her.md | 883 | Alistair 夜跟/送果/拨头发 | 完工 | d9d03f338 |
| ch06 | ch06 the back bay.md | 3191 | Vale 点名赴约/海盗装/黑话拒绝 | 完工 | d9d03f338 |
| ch07 | ch07 alistair.md | 2745 | 游乐场约会/秋千接住我/街边黑车 | 完工 | d9d03f338 |
| ch08 | ch08 the photo.md | 1646 | 照片吃醋/会议/开枪护人 | 完工 | d5cd908eb |
| ch09 | ch09 the hotline.md | 2302 | 花园双尸/一锤/一万二到账 | 完工 | d5cd908eb |
| ch10 | ch10 every speed limit.md | 2312 | Alistair 赶到/三人一室/公园对峙 | 完工 | d5cd908eb |
| ch11 | ch11 find this rug.md | 1820 | 地毯/24h 保护/餐厅告白 | 完工 | 5b9949352 |
| ch12 | ch12 twenty guests a night.md | 2787 | 二十人餐厅/喝酒游戏/舔酒 | 完工 | 5b9949352 |
| ch13 | ch13 cameras.md | 737 | 装摄像头/她看镜头/陷阱 | 完工 | 5b9949352 |
| ch14 | ch14 the room spins.md | 1712 | 宿醉/锁屏照片/雇佣兵钱 | 完工 | ad37436ab |
| ch15 | ch15 two quiet days.md | 2191 | 仓库十尸/反吓凶手/被跟踪 | 完工 | ad37436ab |
| ch16 | ch16 stevie disappeared.md | 2515 | 赌约/追踪器/俱乐部 | 完工 | ad37436ab |
| ch17 | ch17 a bad idea.md | 2551 | 宅中晚餐/反扣喉/别让他走 | 完工 | 30f721f79 |
| ch18 | ch18 the only one who knows.md | 2945 | 一夜/照片里的脸/路边呕吐 | 完工 | 30f721f79 |
| ch19 | ch19 waiting in the dark.md | 1935 | 蒙面闯公寓/绑住她/我知道你的味道 | 完工 | 30f721f79 |
| ch20 | ch20 a good liar.md | 1434 | 请假/备货/串供 | 完工 | d98ea56dd |
| ch21 | ch21 should i be scared.md | 2058 | 仓库尸体/搬进他家/该害怕吗 | 完工 | d98ea56dd |
| ch22 | ch22 an understanding.md | 2476 | 挣脱束缚/默契/她回来 | 完工 | d98ea56dd |
| ch23 | ch23 take everything.md | 1704 | 黄鸡闹剧/自购暗杀/拿走一切 | 完工 | f269a55d3 |
| ch24 | ch24 the power she has.md | 2804 | 闯宅/审讯用刑/她带血回望 | 完工 | c7dd84f9c |
| ch25 | ch25 her past.md | 1412 | 假身份/死者的名字/她为什么危险 | 完工 | 07291536b |
| ch26 | ch26 head on.md | 2303 | 焚化炉间/Not when it comes to you/上门 | 完工 | 07291536b |
| ch27 | ch27 the truth is out.md | 962 | 餐桌枪/悬赏自下/小无政府主义者 | 完工 | 213ff8054 |
| ch28 | ch28 jasper.md | 885 | Olivia Sutton/未婚妻/套筒砸脸 | 完工 | 213ff8054 |
| ch29 | ch29 the dining table.md | 1639 | 三人同桌/拔刀/暂时休战 | 完工 | 213ff8054 |
| ch30 | ch30 haunted.md | 2069 | Jasper 幻影/因为我爱她/被缠住 | 完工 | 213ff8054 |
| ch31 | — | 1626 | | 待写 | |
| ch32 | — | 3032 | | 待写 | |
| ch33 | — | 2220 | | 待写 | |
| ch34 | — | 3254 | | 待写 | |
| ch35 | — | 2043 | | 待写 | |
| ch36 | — | 2558 | | 待写 | |
| ch37 | — | 2679 | | 待写 | |
| ch38 | — | 1632 | | 待写 | |
| ch39 | — | 2728 | | 待写 | |
| ch40 | — | 3198 | | 待写 | |
| ch41 | — | 1104 | | 待写 | |
| ch42 | — | 1783 | | 待写 | |
| ch43 | — | 660 | | 待写 | |
| ch44 | — | 2176 | | 待写 | |
| ch45 | — | 1111 | | 待写 | |
| ch46 | — | 1514 | | 待写 | |
| ch47 | — | 2022 | | 待写 | |
| ch48 | — | 2539 | | 待写 | |
| ch49 | — | 1866 | | 待写 | |
| ch50 | — | 2628 | | 待写 | |
| ch51 | — | 1720 | | 待写 | |
| ch52 | — | 1368 | Epilogue | 待写 | |
| 总览 | 00_概述 / 00_金句精选 / 00_情感节点 | — | | 待写 | |
| T1 | t1-verdict.md / t1-candidates.txt / 台账一行 | — | | 待写 | |
