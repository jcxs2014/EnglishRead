# ch14 · T3 判定表

- 章：Capitolo 12 — Natale in trappola（`ch14 christmas in a trap.md`），3,683 词，**15 块 / 23 片段**。
- R1：独立子代理仅读 `text/ch14_capitolo_12_natale_in_trappola.txt`，8 条事实；主会话按 `start:end` 锚点逐字复核 8/8 成立（`review/ch14/1-suread.json`）。
- R2：修后 `bash scripts/chapter.sh "<ch14 md>" --json > review/ch14/2-machine.json`：`verdict: ok`，15 块 / 23 片段 / 查无 0；`quote_long 0`、`struct_bad 0`、`empty_quote 0`、`keyword_bad 0`、`cjk_low 0`、`template 0`、`keyword_long 0`、`hole 0`、`block_count 0`。
- 修前：旧 12 块 / 14 片段机器全绿，但 R1 对照 **8/8 有缺**（3/4/5/7/8 完全无落地）；修后 8/8 落地。块词数 [38,40,46,31,64,44,33,37,47,49,34,31,32,50,38]；建议 7–12（15 超建议，硬限 2–15 内，提示不阻断）。
- 形态偏离一行：第 4 块 4 句 / 31 词——同段若收 3 句只有 29 词；为同时给 `pizzo nero` 与两个短引语的原场，保留 4 句，30–70 词下限优先。其余块 1–3 句。无其它偏离。

## R4 逐块对应

| 块 | 词 | 中文对应引语 | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 38 | ✓ 整夜没合眼；风或几乎听不见的吱呀就让她攥紧床上的剪刀；最后握着剪刀睡着 | Esme | 通过 |
| 2 | 40 | ✓ 房内空气沉重、烈酒味刺鼻；脚碰倒空威士忌瓶，滚去撞床头柜旁另两只空瓶 | 她闻到/踩到 | 通过 |
| 3 | 46 | ✓ Damien 坐床沿、手拿半空酒瓶；赤膊、黑平角短裤、薄汗；红眼费力对准门口的她 | 她看见 | 通过 |
| 4 | 31 | ✓ “不止 Damien”：床垫另一头是被单褶皱里的 Sophia；晒黑的皮肤只被黑色蕾丝内衣勉强裹住；Sophia 冒出半句“Ma cosa…” | 她看见/对方出声 | 通过 |
| 5 | 64 | ✓ 肺里空气成石；那画面烙在眼后：Sophia 在他床上、Damien 半裸距她几厘米；恐惧与偏执被胸口空洞吞没，坠入黑暗 | 她的身体反应 | 通过 |
| 6 | 44 | ✓ Damien 猛扑抓住她肘部；她喊“Damien!”；他太用力拽她入怀；她想钉住脚，撞上他的胸膛而失衡 | 他抓/她失衡 | 通过 |
| 7 | 33 | ✓ Damien 向后踉跄，被自己的猛劲带走并把她也拖倒；她背肩撞上走廊半掩的门；木板在两人重量下当场塌下 | 两人撞门 | 通过 |
| 8 | 37 | ✓ 两人跌进黑暗狭窄的杂物间，墙上扫帚抹布砸下；醉昏的 Damien 想抓东西止坠却只拉倒搁板 | 两人/他 | 通过 |
| 9 | 47 | ✓ 他疲惫恼火地挥手，像此刻还想赶走她的存在；“我……该死……我明明叫她走，说想独处。问题是我连站着的力气都没有。” | 他说/她听 | 通过 |
| 10 | 49 | ✓ “这世界全部的酒也让我忘不了你，亲爱的 Esme。”他停顿，眼里闪过痛楚的自觉；“我可以淹在酒里、失控、骂宇宙、忘掉名字。” | 他说 | 通过 |
| 11 | 34 | ✓ 她猛地睁眼，被他的话惊呆，才明白他说得对；不知不觉已环住他脖子，手指埋进他的头发 | 她的动作 | 通过 |
| 12 | 31 | ✓ “有一瞬间我的脑子让我相信这一切背后是 Ellie：槲寄生、蝴蝶结、磁带那件事。可我知道那不可能。” | 她的念头/自我否定 | 通过 |
| 13 | 32 | ✓ Ellie 的声音逼他们重历所有过错；一切是“过去的圣诞幽灵”安排；`Purtroppo, ora ne arriveranno altri due.` 同块中文解读逐字列出紧接的 `Quello del Natale presente e poi quello del Natale futuro`（现与未来） | 他说 | 通过 |
| 14 | 50 | ✓ 理智朝她吼：把他留下醒酒；但父亲阴影仍在、想到他睡在灰尘的地板上，全部抵抗力就碎；她叹口气、手抹脸、抱臂；“到我房间来” | 她想/她邀请 | 通过 |
| 15 | 38 | ✓ 她让 Damien 躺到床上；熄灯前听到他最后一句：“对不起……Esme。全是我父亲的错，是的……我是对你做过懦夫之王。” | 他说/她听 | 通过 |

## R5 判定表

| 断言 | 证据（text 行号） | 结论 | 档位 |
|---|---|---|---|
| 本章日期 `22 dicembre`，`Tre giorni al Natale`；离圣诞三天，不是圣诞夜 | :22、:25 | 成立 | 通过 |
| 她整夜未睡、握剪刀到入睡；`Sì, sono arrivata a dormire con un paio di forbici in mano.` 是她自己的坦白；`paranoia` 已超限 | :28；块 1 | 成立 | 通过 |
| 看到 Damien 半裸（`torso nudo, boxer neri`）坐床沿、拿 `bottiglia mezza vuota`；Sophia 在床上，`completo intimo di pizzo nero`。她是“看见”，不是他承认同床 | :100、:106；块 3–5 | 成立 | 通过 |
| Damien 的 `scatta… afferrarmi per il gomito` 是抓肘；`mi tira contro di sé` 是向他胸前拉；随后 `perdere l’equilibrio`、`sbatto… contro una porta socchiusa`、`pannello… cede`——不是他“推她下楼”或 Esme 自己摔 | :184、:187、:190、:193；块 6–8 | 成立 | 通过 |
| 所谓“叫 Sophia 走”是 Damien 的自述；原话带 `Io… cazzo…`、`Il problema è che non avevo nemmeno la forza per stare in piedi`。原文并未写他动手赶她出去 | :241–:259；块 9 | 成立 | 通过 |
| `Nemmeno tutto l’alcol di questo mondo… dimenticare di te` 与 `Posso affogare nell’alcol… mio stesso nome` 都是 Damien 的话；`breve pausa`／`dolorosa consapevolezza` 是叙述者的镜头 | :337；块 10 | 成立 | 通过 |
| 她发现“自己环住他脖子”那一下是无意识：`Senza nemmeno accorgermene`；不是她先表白或先吻 | :349–:358；块 11 | 成立 | 通过 |
| “Ellie 是幕后、槲寄生/蝴蝶结/磁带”是她 `per un attimo` 的猜测，随后 `Ma so che è impossibile`；不是旁白证实 Ellie 没死 | :403；块 12 | 成立 | 通过 |
| “过去的圣诞幽灵”是 Damien 的理论，`è ovvio, no?` 是反问；`Purtroppo, ora ne arriveranno altri due.` 紧接 `Quello del Natale presente e poi quello del Natale futuro`。两个幽灵是他列出的续集，不是书中已发生的事 | :451；块 13＋其【中文理解】 | 成立 | 通过 |
| 是 Esme 说 `Vieni nella mia stanza`，不是 Damien 要求；下一句 narrator 还说 `Non ci posso credere di averlo detto sul serio.` 她的决定发生在父亲阴影和地板画面之后 | :544–:553；块 14 | 成立 | 通过 |
| 最后的道歉是 Damien 说的：`Mi dispiace… Esme.` `tutta colpa di mio padre` 是他的归因；`il re dei vigliacchi con te` 是自称“懦夫之王”，不是“你是个懦夫” | :592；块 15 | 成立 | 通过 |
| `un anno` 指已过去一年、她的心仍痛如只过一天；`da un anno a questa parte` 指 Sophia 折磨她的这一年；两者不混成一次“去年今天” | :133、:142 | 成立 | 通过 |
| `un’ultima cosa` 是原文，中文/关键词也写 `un’ultima cosa`（已修掉曾写的 `l’ultima cosa` 阻断）；`le forbici` 是剪刀，`un paio di boxer neri` 是黑色平角短裤 | :100、:589、:592 | 成立 | 通过 |
| 旧块删去 4 个不是“事实删除”：旧 2 镜中自我、旧 6 Sophia 的质问、旧 11 父亲阴影的猜测、旧 12 拖回房间均无 R1 事实；留下的 `Cadiamo`/`Nemmeno…`/`Apro gli occhi…` 等仍在原顺序。原 12 块的“旧 10”让我们不再把仅引到 `passato` 的残句当完整 | 见 `3-diff.md` 重组表；原文 :451 仍有下句 | 成立 | 通过 |

## 分组计数

- **逐字**：15/15 块；23/23 片段；MISS 0；`chapter.sh` rc=0；块词数全在 30–70 或 31–64；最长块 64 词（远 ≤100）。
- **对应**：R1 8/8 已落地（修前 8/8 有缺）；15 块按原顺序；R5 14 项全成立；伪造 0；提示型：块数 15 高于建议 7–12（硬限 2–15），0 项阻断。
- **形态**：H1 ✅；导航 5 项 ✅；4 子项齐 ✅；无模板句；`原句 1–15` 连续；4 句 / 31 词的第 4 块已记偏离（见文首）。13 块原样/重选后保持英文原字；新增 8 块全部通过 `chapter.sh` 逐字。
- **假红／误杀**：没有把 `per un attimo` 的猜测、`è ovvio, no?` 的反问或 `tutta colpa di mio padre` 的自述读成旁白事实；没有把 `pizzo nero` 误解为睡衣；没有把 `Mi dispiace… Esme` 的两句拆成旁白；没有把 `l’ultima cosa` 硬塞回引文（已修订：引文是 `un’ultima cosa`）。

## 已核实为正确（防误修）

1. 章首日期：`22 dicembre`＝12 月 22 日，`Tre giorni al Natale`＝距圣诞三天（:22、:25）。不能叫成圣诞夜。
2. 剪刀不是她拿它伤人；开头停在“握剪刀入睡”的自我戒备与镜中自省（:28）。
3. Damien 是在床沿，`bottiglia mezza vuota`，`torso nudo`、`boxer neri`；Sophia 是 `completo intimo di pizzo nero`、在床的另一头 `Dall’altro lato del materasso… c’è Sophia`（:100/:106）。不是“两人都躺床上”的更平静画面；`Ma non è solo.` 的翻转必须保留。
4. 走廊：`afferrarmi per il gomito`、`mi tira contro di sé con troppa foga`、`perdere l’equilibrio`、`porta socchiusa`、`pannello… cede`（:184/:187/:190/:193）。是 Damien 自己的 `irruenza` 让他踉跄，不是他有意用肩膀撞门。
5. `Io… cazzo… le ho detto chiaramente di andarsene` 是 Damien 口中“我叫她走”的版本；`probabilmente`、`continuava a… starmi addosso`、`non avevo nemmeno la forza per stare in piedi` 显示他醉得不稳。不得写成“Sophia 已承认死缠”。
6. `Nemmeno tutto l’alcol…` 和 `Posso affogare… mio stesso nome` 都是 Damien 在杂物间的告白，不是 Esme 的内心台词；`breve pausa` 是动作/眼神，不是句子断句。
7. `Apro gli occhi di scatto…` 的“我”是 Esme；`gli ho cinto il collo`（她环他脖子）在她`senza nemmeno accorgermene`时已经发生，不是“他环她脖子”。
8. `per un attimo… ci fosse Ellie dietro tutto questo. Dietro la storia del vischio, del fiocco e della cassetta. Ma so che è impossibile.`——虚拟式、犹豫、随后否定，不可写成 Ellie 已复活/真策划。
9. `Spettro del Natale passato` 的粗体；`è ovvio, no?` 是他自我确信，不是事实。`Purtroppo, ora ne arriveranno altri due.` 的含义是“还会有另外两个”，下一句 `Quello del Natale presente e poi quello del Natale futuro` 才点名。不要写“幽灵真的来了”。
10. 邀请句 `«Vieni nella mia stanza».` 后面原句是 `Non ci posso credere di averlo detto sul serio.`（:553）；是 Esme 主动邀请，不是 Damien 请求。
11. 收到道歉时灯还没灭：`Lascio andare Damien sul letto ma prima di spegnere la luce lo sento dire un’ultima cosa.`（:589）；最后一句才是 `Mi dispiace… Esme…`。不要把叙述句当成 Damien 说的。
12. `Mi dispiace… Esme.` 是一句短道歉，`È stata tutta colpa di mio padre` 是 Damien 把责任归给父亲，`io sono stato il re dei vigliacchi con te` 是他自贬“懦夫之王”，不是 Esme 的评价。
13. 原文全部是 Esme 第一人称 `现在时`叙事；引语没有把“我”误当 Damien，也没有把 `mi` 系到他身上；`ti`/`tu` 的分配（他对她说）在对话中一致。
14. 旧 11 的 `Non so cosa mi aspettassi…` 与旧 12 的 `Stringo la presa…` 已因 15 块硬限让位；R1 未把它们列为事实。`3-diff.md` 已交代删去 5 个旧块的位置与原因，不留假“全保留”声明。
