# ch28 · T3 判定表

- 章：`28. Epilogo 2`（`ch28 epilogue two.md`）；text `text/ch28_epilogo_2.txt`（582 行 / 4,004 词）。终稿 **15 块 / 29 片段**。
- R1 素读：`review/ch28/1-suread.json` 独立记录 **8 facts / 10 relationships / 24 numbers**。8 条分别落到导航与块 1–2、块 3、块 4、块 5、块 7 读者提示、块 8、块 13、块 14–15；Ava 的 Glasgow/侦探/体能补课、Osborn 的资助交易、父母与 Damien/Esme 的近况在导航或读者提示；详见 `3-diff.md`。旧 13 块缺广播、诅咒与事故计数、公开情侣与八年等待，四块不足 30 词，终稿已补。
- R2/R3 机器值：`bash scripts/chapter.sh "<ch28 md>" --json > review/ch28/2-machine.json` 的 `verdict` 为 **ok**；blocks 15 / segments 29 / segment_miss 0 / quote_long 0 / struct_bad 0 / empty_quote 0 / keyword_bad 0 / cjk_low 0 / template 0 / keyword_long 0 / hole 0 / block_count 0 / words 4004 / block_target [7,13]。纯文本跑 `chapter.sh` **rc=0**：15 块 / 29 片段 / 查无 0；全部引语 ≤100 词。H1、导航 5 项、4 子项、`## 本章词汇` 三档完整。
- 形态：本章 4,004 词，`block_target` 建议 7–13、硬限 2–15；终稿 15 块与本书中位 15、最高 15 相同，`block_count 0`。每块词数 **52 / 30 / 38 / 61 / 47 / 37 / 35 / 33 / 59 / 49 / 30 / 57 / 34 / 33 / 32** 全 30–70；按原句句末标点计句数 **3 / 3 / 2 / 3 / 3 / 2 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3**，全 1–3。
- 门禁：单章 `chapter.sh` rc=0；整书 `bash scripts/gate.sh "<书目录>"` **GATE_RC=0**、**0 条阻断型**，全文 `review/2026-12-19-T3-gate-ch28.txt`。`review/ch28/3-diff.md`、`4-verdict.md` 已写，`review/2026-12-19-复核与修复指令.md` 的 ch28 段已追加。

## R4 逐块对应

| 块 | 词 | 引语要点（text 行） | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 52 | 一年后恶行仍未受罚；“our story”里是我们支配；社会会判多种罪，如藏尸（:36、:42） | Nathan 第一人称自述、自嘲 | 通过 |
| 2 | 30 | 不想被误解；为 Ellie/Adam/Gavin 难过；不能说怪我们…至少不全怪（:51） | Nathan 自辩 | 通过 |
| 3 | 38 | 向 George Ariot 学生问好；Nathan Monroe 学生代表；有 Adam 线索者去 Osborn 办公室（:81） | Nathan 广播呼吁；听众学生 | 通过 |
| 4 | 61 | Adam 节后数月被宣告失踪；家人称暴雪未归；警察搜林、墓园、湖与潜水员（:90） | 家人/警方说法；Nathan 转述 | 通过 |
| 5 | 47 | 穷人 servant Gavin Murray 死被确认悲剧意外；清屋顶雪滑下栏墙；警察因 Osborn 影响迅速相信（:105） | 警方/校方口径；Nathan 转述 | 通过 |
| 6 | 37 | 学生不知道“也许我们才是诅咒”；两年两失踪、两具没找到的尸体、一宗“意外”不是好履历（:102、:111） | Nathan 由传闻转向自责与冷嘲 | 通过 |
| 7 | 35 | Bret 低声说“鬼”；“悬崖上的鬼”；Nathan 转身确认是否听错或脑补（:129、:144、:147） | Bret 低语；Nathan 疑惧（攥臂在提示） | 通过 |
| 8 | 33 | 过了能力倾向测试；从没见过的开心；“还不好说”，要过体能，运动很烂（:249、:261） | Ava 报喜又自嘲；Nathan 听 | 通过 |
| 9 | 59 | 已是稳定情侣；百分百确定感情、互相扶持；这一刻梦想八年；常掐自己（:351、:357） | Nathan 述关系与自己的等待 | 通过 |
| 10 | 49 | 没人完全走出来年圣诞；Adam/Ellie 的事冲击大；记忆不受控；仍知道当时做了对的事（:393） | Nathan 集体自述；“giusta”是自评 | 通过 |
| 11 | 30 | Ava 说有时觉得 Adam 对；问不怕真相终究出来；Nathan 不知在说服她还是自己（:417、:423） | Ava 发问；Nathan 自省 | 通过 |
| 12 | 57 | 尽量少谈，确保无人是嫌疑人；做足一切继续生活；警察来时给同一版本（:435、:438） | Nathan 述四人默契/串供 | 通过 |
| 13 | 34 | “不可能”；地板上一只封好的白信封；正面右红蝴蝶结、左槲寄生（:552、:555） | Nathan 发现；两者对话 | 通过 |
| 14 | 33 | Ava 弯腰，Nathan 更快抢到；去年圣诞发生了什么；我还在这里杀人犯（:558、:567、:570） | Nathan 抢信；信中红字未署名 | 通过 |
| 15 | 32 | 撕掉蝴蝶结与槲寄生要开信；故事没结束；有人知道去年圣诞的事（:561、:579、:582） | Nathan 拆信；红字评价与外部威胁 | 通过 |

## R5 判定

| 断言 | 原文证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 一年过去，坏事未受罚；Nathan 将自己称“社会会判罪的人”，举藏尸罪 | :36、:42；块 1＋导航 | 成立；Nathan 自述，非法律结论 | 通过 |
| 每件恶行理论上该有恶报，但本故事里是“我们”占上风 | :27、:36；导航题词段 | 成立；是叙述者的反讽 | 通过 |
| 学生代表广播：感谢到场、重要呼吁；有 Adam 失踪消息者立即去 Osborn 办公室 | :75–:81；块 3＋导航 | 成立；是公开呼吁，非承认罪行 | 通过 |
| Adam 节后数月被宣告失踪；家人称暴雪回不了家；警察搜林、墓园、湖（潜水员） | :90；块 4 | 成立；是家人/警方版本 | 通过 |
| Gavin 官方被定清雪失足意外；警察因 Osborn 影响力立即信 | :105；块 5 | 成立（官方口径）；ch26 :793/:796 另给真相 | 通过 |
| 学生把失踪归因墓园/森林生物；Nathan 以 `forse` 说“我们才是诅咒”；两年两失踪两尸未获一“意外” | :102、:111；块 6＋导航 | 成立；不是超自然事实 | 通过 |
| Bret 手攥 Nathan 手臂；低语“Ghost”“Ghost on the cliff”；Nathan 想到“99% 疯子”仍恐惧 | :123、:129、:144、:147、:156；块 7＋提示 | 成立；低语是实际发声，不证实鬼 | 通过 |
| Ava 通过 attitudinali；仍须体能测试且自嘲 `una frana nello sport`；18 岁申请、Glasgow、想当侦探；Candle 补课、1000/课 | :249、:255–:261、:264–:330；块 8＋提示 | 成立；体能尚未过；“1000 一月”是误解，随后算 20 年 | 通过 |
| Ava 与 Nathan 公开情侣；百分百感情；互相支持；Nathan 梦想这一刻八年，并非两人八年暗恋 | :351、:357；块 9＋导航 | 成立；只归 Nathan 的梦 | 通过 |
| 去年圣诞无人完全走出来；回忆不受控；仍自认“做了对的事” | :393；块 10＋导航 | 成立；是自评（`ritenevamo`） | 通过 |
| 四人把 `abbiamo fatto la cosa giusta` 当自辩；Nathan 承认不知在说服 Ava 还是自己 | :411、:423、:426；块 11＋导航 | 成立；“giusta”非旁白裁定 | 通过 |
| 四人少谈此事、互相协调口径；警察询问时给同一版本；Ava 称之为 `depistaggio alla polizia` | :435、:438、:441；块 12＋提示 | 成立；串供是叙述者自认 | 通过 |
| 图书馆门前地上有封好的白信封；正面右侧红蝴蝶结、左侧槲寄生；“Non è possibile”是 Nathan 说 | :552、:555；块 13＋提示 | 成立；前章 :199/:235/:316 红结/槲寄生回指 | 通过 |
| 快抢信；红笔白纸字迹乱怒；两句：去年圣诞发生什么/我还在这里杀人犯；无署名 | :558–:570；块 14＋提示 | 成立；作者未指明，不可写成 Ellie | 通过 |
| 撕蝴蝶结和槲寄生开信；`Questa storia non è ancora finita.`；`Qualcuno sa…il Natale scorso. Di nuovo.` | :561、:579、:582；块 15＋导航/提示 | 成立；`Di nuovo.` 在导航/提示，未丢 | 通过 |
| 章首题词是狄更斯《圣诞颂歌》Scrooge 说 Past/Present/Future 精灵；未来之影“可能驱散”，不是已发生之罪 | :12；导航＋块 1 | 成立；旧误读已改 | 通过 |
| 终稿 15 块 / 29 片段；词数 52/30/38/61/47/37/35/33/59/49/30/57/34/33/32 全 30–70；句数 3/3/2/3/3/2/3/3/3/3/3/3/3/3/3 全 1–3；`chapter.sh --json` verdict ok | `review/ch28/2-machine.json` | 成立 | 通过 |

## 已核实为正确（防误修）

1. 题词来自《圣诞颂歌》：“Le ombre delle cose che sarebbero accadute possono essere disperse”说的是可能被驱散的未来之影，不是已经做过的罪。`Non sono un esperto…` 是 Nathan 说 Ava 把法律风险告诉他，不是作者旁白。
2. `Ho sognato questo momento da otto lunghissimi anni`（:357）的主语是 Nathan；只说明他梦想这一刻八年，不是“两人暗恋八年”。`cento per cento` 是他们对自己感情的确定，不是对案情正确的确定。
3. 广播的机构是 George Ariot School；主动者是学生代表 Nathan，请有 Adam 消息的人去 Osborn 办公室。广播不是认罪，也不是学校官方发布 Adam 死亡。`Grazie a tutti` 等在导航；未虚构媒体到场。
4. Adam 下落是“被宣告失踪（scomparso）几个月后”；家人称暴雪不能回家，搜过林、墓园、湖，用了潜水员。不要写“确认死亡”或“警察已经发现尸体”。家人考虑申请死亡宣告在读者提示或导航，是考虑，不是已办。
5. Gavin 的 `tragico incidente` 是官方版本与校方影响下的结论（:105）；上一章 Adam 亲口说 Gavin 发现了计划、想阻止他，他才动手（ch26 :793、:796）。写“事故”时保留“官方/警方说”；写真相时归于 Adam 自述，不能当法官定论。
6.  Bret 的姓是 `Kandiski`（:126），不是 Kandinski；`mi batte una mano sulla spalla`（:135）是道歉后的动作，:123 是手攥住手臂。两个动作一前一后，不与 `Fantasma` 低语合成同一瞬间。Nathan 的 `99%` 是主观估计，不是统计。
7. Ava 的能力测试 `attitudinali` 已通过，体能测试 `test fisici` 未过；她十八岁才申请，之后去了 Glasgow 警队测试，最想当侦探。`Candle` 是前奥运选手、体育老师；1000 英镑是**每节课**，Ava 误以为是每月，五千是教师的月薪；她说至少还 20 年。`Sbuffa`、`sfogo` 等身体动作没有加进引语。
8. Osborn 与 Nathan 的交易是“威胁撤回 Monroe 家族资助”后，Osborn 对跨楼层恋爱睁一只眼闭一只眼；他并未允许废除楼层分别，只答应翻修一楼（:174–:192、:474）。旧 6 的引语被 15 块硬限移出，但事实仍在导航与块 9 读者提示，不是删除。
9. 信封：`busta chiusa, bianca` 在 `pavimento`，正面 `lato destro` 红蝴蝶结、`lato sinistro` 槲寄生（:555）；`Non è possibile` 是 Nathan 的惊叫（:552），不是旁白否定。纸从信封掉出是 `foglio bianco, spesso e ruvido`；红笔 `confuso, rabbioso e disordinato`。信未署名，不可写“Ellie 复活”或“Ellie 亲笔”。
10. 信上两句原文分别在 :567、:570：`So cos’è successo il Natale scorso.`／`Io sono ancora qui, assassini.`；块 14 恰三句。块 15 收 `Strappo…busta.`、`Questa storia non è ancora finita.`、`Qualcuno sa…`；`Di nuovo.` 是 :582 的独立句，放在导航与读者提示，未丢。此两句与 ch27 末尾原句相同（上一轮已核）。
11. 上一章已彻底定格的说法不成立：本章开头只说 `a distanza di un anno`，章内实际过去时间也只写到节后数月、学年末与广播；没有“两年后”。`Due scomparse in soli due anni` 是两次案件在两年内（Adam 与 Ellie），不要把句子读成故事跨越两年。
12. 旧稿“只有四位当事人知道真相”无源文支撑，终稿删去；学生只信传闻，Nathan 也不确定写信者是谁。`la maledizione, forse, siamo noi`、`I cattivi hanno vinto`（ch26 :1090）分别是 Nathan 的自嘲与上一章结尾，不是作者确认“诅咒/坏人必胜”为事实。
13. 15 块是 R1 覆盖与全书同形的取舍：本章 4,004 词、建议 7–13，硬限 2–15；本书 27 章中位 15、最高 15，`block_count` 为 0。旧 13 块改为 15 块，多出的块 3/6/9 补 R1 的广播、诅咒与事故计数、公开情侣与八年等待；旧 6 的 Osborn 交易移到读者提示，所有原引语内容均有归属，未改引语正文。
14. 五项导航、四个子项、词汇三档与一句总结均保留原形态；三档例句皆取自本章 text。`sbuffa` 等动作词只在提示，不进关键引语；加入读者提示细节后重新跑 `chapter.sh` 仍 rc=0、verdict ok。
