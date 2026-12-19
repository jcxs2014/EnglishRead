# ch19 · T3 判定表

- 章：Capitolo 17 — Il Natale delle bugie（`ch19 the christmas of lies.md`），4,113 词。**13 块 / 77 片段**，`block_target` 7–13（13 在建议内），硬限 2–15。
- R1：独立子代理只读 `text/ch19_capitolo_17_il_natale_delle_bugie.txt`，列 8 条（`review/ch19/1-suread.json`）；主会话逐条回源。旧 13 块**没有一条 R1 事实完整落地**；修后 **8/8**。
- R2：`bash scripts/chapter.sh "<ch19 md>" --json > review/ch19/2-machine.json` 重生成：`verdict: ok`，blocks 13 / segments 77 / segment_miss 0；`quote_long 0`、`struct_bad 0`、`empty_quote 0`、`keyword_bad 0`、`cjk_low 0`、`template 0`、`keyword_long 0`、`hole 0`、`block_count 0`。
- 块词数：**65 / 63 / 36 / 64 / 57 / 63 / 67 / 38 / 66 / 39 / 61 / 60 / 34**（全 30–70）。修前旧 13 块 13 片段，机器也绿，但 R1 不中。
- 形态偏离：按原句句末标点计（含开头日期短句），句数 **5 / 8 / 4 / 7 / 7 / 5 / 7 / 5 / 6 / 2 / 7 / 5 / 2**。**第 1–9、11–12 共 11 块超过 3 句**（第 10、13 块各 2 句）。本章多对白、三字短句；15 块硬限与 8 条 R1 事实、30–70 词同时约束，无法再拆进 1–3 句而不超块数或掉事实。已在 `3-diff.md` 与本节记实际句数，不伪造句数，不拼非原句。
- 形态：H1、5 项导航、4 子项齐；`原句 1–13` 连续；词汇三档齐，例句逐字来自本章 text；H1/导航/词汇未改。

## R4 逐块对应

| 块 | 词 | 中文对应引语（要点） | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 65 | ✓ 12 月 24 日 14:00；Nathan 在 Ava 床上等她；一小时前她去看 Adam；前夜他被击头；不记得到礼拜堂的经过与陌生人脸 | 他等／她去看 | 通过 |
| 2 | 63 | ✓ Ava 说 Adam 很差、惊魂未定、不记，只反复说回房被击；她说对方想给教训，看他们有无冒险救人的勇气，问他是否也这样想 | 她说／他听 | 通过 |
| 3 | 36 | ✓ Ava 低声说该说真话；Nathan 僵住；她再说还能补救，若目标是逼他们坦白，可以考量 | 她提／他僵 | 通过 |
| 4 | 64 | ✓ Ava 说她无物可失：家无头衔、无 Monroe 巨富，只愿做对的事；Nathan 汗额心跳，叫她别装好人，说她也同样有罪 | 她答／他刺 | 通过 |
| 5 | 57 | ✓ Ava 喊那夜被胁迫、被威胁；Nathan 否认逼她，说她当时也觉得为大家好而沉默；反问她为何没去报警 | 她怒／他反问 | 通过 |
| 6 | 63 | ✓ Ava 说保住家族屁股更要紧，骂 `Mi disgusti, Nathan Monroe`；Nathan 僵住后退、茫然，意识到这是爱了八年的女孩的话 | 她骂／他僵 | 通过 |
| 7 | 67 | ✓ Damien 说他与 Esme 也收同纸条、听同磁带、前夜从林中冰湖救 Sophia；他纠正目标是四人，Nathan 补充是在屋顶那夜的人 | 他承认／他补 | 通过 |
| 8 | 38 | ✓ 书页红笔划 `Cercate le ombre delle cose che sono state`；Nathan 指认说这与“我们”的纸条是同一句 | 他指认 | 通过 |
| 9 | 66 | ✓ 又一处划线 `Se queste ombre rimangono inalterate nel futuro…`；Damien 打断说这是他与 Esme 纸条上的同一句 | 他读到／他确认 | 通过 |
| 10 | 39 | ✓ Nathan 胃翻、神经紧，看 Damien 快失控；后者拿书摔向墙，发出绝望低吼，声浪遍房 | 他看／他砸 | 通过 |
| 11 | 61 | ✓ Nathan 说 `Risolvo tutto io`；Damien 问 `E come?`；Nathan 心里认定只有一人、虽没百分之百把握；他冷冷对表弟说 `Devo andare` | 他承担／她追问 | 通过 |
| 12 | 60 | ✓ `Ci penso io`；他假装语气安抚、轻拍他脸叫他别犯傻，在被他拦下前离开；到二楼听近处响声，未及转身后脑已中钝器 | 他走／中击 | 通过 |
| 13 | 34 | ✓ Nathan 眯眼摸头，随即注意到手上有血；他没看清袭击者的脸，因为已从楼梯跌下去 | 他跌／看不见 | 通过 |

## R5 判定表

| 断言 | 原文证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 新 1 `24 dicembre, 14:00` 是 12 月 24 日 14:00，不是 23 日；`Sono nella stanza di Ava` 的叙述者为 Nathan，`un’ora fa è andata da Adam` 的施事为 Ava | :31、:49，块 1 | 成立 | 通过 |
| 新 1 `era messo male` 指前夜 Adam 情况坏，`qualcuno lo ha colpito alla testa` 是被击头；`non ricorda nulla` 的 `né…né…` 列出经过与陌生人脸 | :49，块 1 | 成立 | 通过 |
| 新 2 `Ava butta fuori un sospiro esausto` 是 Ava 叹气；`è sconvolto` 指 Adam；`Ha ripetuto…qualcuno lo ha colpito` 是 Adam 的复述 | :70，块 2 | 成立 | 通过 |
| 新 2 `Io credo che volesse darci una lezione` 与 `Voleva vedere se avevamo il coraggio…` 是 Ava 的推测，`Tu non pensi sia così?` 是她的反问，不是旁白 | :76、:82，块 2 | 成立 | 通过 |
| 新 3 `Dovremmo dire la verità` 是 Ava 的提议；`Mi irrigidisco a quell’affermazione` 的主语是 Nathan；`Possiamo ancora rimediare` 是她继续说的 | :115、:118、:121，块 3 | 成立 | 通过 |
| 新 3 `Se il suo obiettivo è farci confessare` 的 `suo` 指对方、`farci` 是“使我们/逼我们”；`magari possiamo prendere in considerazione di farlo` 的 `lo` 指坦白 | :121，块 3 | 成立 | 通过 |
| 新 4 `«È vero», bisbiglia lei` 是 Ava；`Io non ho niente da perdere` 是她的反唇；`titolo nobiliare` 是贵族头衔、`grande ricchezza…Monroe` 是 Monroe 家巨富 | :235，块 4 | 成立 | 通过 |
| 新 4 `Ho la fronte sudata e il cuore continua a battermi all’impazzata` 是 Nathan 的感受；`buona samaritana` 是反讽；`Tu sei colpevole quanto noi` 是 Nathan 对她的指控 | :238，块 4 | 成立 | 通过 |
| 新 5 `«Mi avete costretta!»… «Voi mi avete minacciata quella notte!»` 是 Ava 的指控（`avete` 复数），`Non ti abbiamo costretta a fare nulla`／`Anche tu hai pensato…` 是 Nathan 的否认与反指 | :241、:244，块 5 | 成立 | 通过 |
| 新 5 `dalla polizia` 是报警/去警察那里，`Potevi farlo, Ava` 是“你本可以”；结尾 `Perché non l’hai fatto, eh?` 是 Nathan 追问，不是她说自己没报 | :250，块 5 | 成立 | 通过 |
| 新 6 `salvare il culo della tua famiglia` 的粗话指保住家族；`Mi disgusti, Nathan Monroe` 是 Ava 的骂；`mi paralizzo`/`Faccio un passo all’indietro` 的主语是 Nathan | :292、:295，块 6 | 成立 | 通过 |
| 新 6 `Questo è ciò che senti…` 是第二人称泛指的叙述概括；`otto, lunghissimi anni` 是爱她的年数，不是两人交往年数；`la ragazza che ami` 的 `ami` 指 Nathan | :304，块 6 | 成立 | 通过 |
| 新 7 `io ed Esme` 是 Damien 与 Esme；`stesso biglietto`、`ascoltato le cassette`、`salvato Sophia dal lago ghiacciato nel bosco` 都是 Damien 对 Nathan 的承认 | :427、:436，块 7 | 成立 | 通过 |
| 新 7 `Ha preso di mira noi quattro` 是 Damien 对 Nathan 的纠正；`Quelli che erano sul tetto quella notte` 是 Nathan 的续说；`noi quattro` 指屋顶那夜的四个人 | :445、:448，块 7 | 成立 | 通过 |
| 新 8 `Cercate le ombre…` 是书页红笔划线引句；`sussurro, indicando la sottolineatura in rosso` 与 `La stessa frase…nostro biglietto` 的主语是 Nathan | :610、:613，块 8 | 成立 | 通过 |
| 新 9 `E anche questa ha una frase sottolineata` 仍是 Nathan 看见下一处；`“Se queste ombre…”` 是书中引文；`Ma che importa?`、`Se deve morire…` 是引文内部，不是旁白的立场 | :637、:640，块 9 | 成立 | 通过 |
| 新 9 `È la stessa frase del biglietto…io ed Esme` 是 Damien 打断 Nathan 所说；`La stessa, Nate!` 是强调；`io ed Esme` 仍为 Damien 与 Esme | :649，块 9 | 成立 | 通过 |
| 新 10 `nervi tesi`/`stomaco sottosopra` 属 Nathan；`perdere le staffe` 的是 Damien；`lancia addosso al muro` 是摔书；`ringhio disperato` 是低吼，`si propaga` 的主语是低吼声 | :652，块 10 | 成立 | 通过 |
| 新 11 `Risolvo tutto io` 是 Nathan 说；`E come?` 是 Damien 问、`angoscia` 属他声音；`Può essere solo una persona / Solo lui` 与 `Non posso esserne sicuro al cento per cento` 都是 Nathan 心里话 | :661、:664、:670、:673、:676，块 11 | 成立 | 通过 |
| 新 11 `Devo andare` 的主语是 Nathan；`gelo mio cugino a bassa voce` 是“我冷冷地对表弟说”，不是表弟说 | :679，块 11 | 成立 | 通过 |
| 新 12 `voce più confortevole`、`schiaffetto giocoso` 是 Nathan 对 Damien 的安抚与轻拍；`prima che possa fermarmi` 是 Damien 来不及拦他 | :688，块 12 | 成立 | 通过 |
| 新 12 `all’altezza del secondo piano` 是二楼；`Un rumore vicino` 是近处响声；`oggetto contundente` 是钝器、`nuca` 是后脑；`Non faccio in tempo a girarmi` 是来不及回头 | :715、:718、:727，块 12 | 成立 | 通过 |
| 新 13 `sangue sulla mia mano` 是手上的血；`Non riesco a vedere il volto` 的原因由 `perché precipito giù per la scalinata` 给出（正在跌下），不是不想看或失忆；`il mio aggressore` 未露脸 | :730、:733，块 13 | 成立 | 通过 |
| 旧 1 的 3 句嵌新 1、旧 10→新 9、旧 11→新 10、旧 12→新 12、旧 13 末句→新 13；旧 2–9 让位；全程按引语起点（31→49→70→…→730→733）排序，无倒置无重复 | `3-diff.md` 重组表 | 成立 | 通过 |
| 所有 13 块共 77 片段逐字可回查 `text/`，`…` 仅为上下文省略；未改 H1、5 导航、三档词汇表，且词汇例句来自本章 text | `2-machine.json`；`3-diff.md` | 成立 | 通过 |

## 分组计数

- **逐字**：13/13 块；77/77 片段；MISS 0；`chapter.sh` rc=0；块词数全 30–70，最大 67 词（<100）。R4 13 块全通过。
- **对应**：R1 8/8 修后落地（修前无一条完整）；13 块按原文顺序 13/13；R5 26 项成立；伪造 0；中文引述与关键词有引语支撑。提示型：11/13 块句数超过 3（1–9、11–12；5/8/4/7/7/5/7/5/6/7/5 句），第 10、13 块各 2 句；块数 13 在建议 7–13 内；0 阻断。
- **形态**：H1 ✅；导航 5 项 ✅；4 子项齐 ✅；`原句 1–13` 连续；`3-diff.md` 有新旧映射。词汇三档齐、例句逐字取自本章 text；H1、导航、词汇未改。

## 已核实为正确（防误修）

1. 新 1 的 `24 dicembre, 14:00` 是 12 月 24 日 14:00，不是 23 日；`Sono nella stanza di Ava` 为 Nathan 说话，`è andata da Adam` 的 Ava。
2. 新 1 `era messo male` 说的是前夜 Adam 的情况；`qualcuno lo ha colpito alla testa` 是被击头；`non ricorda nulla, né…né…` 千万别改成“记得怎样到礼拜堂”。
3. 新 2 的 `«Male, è sconvolto.` 引号在句内未闭合（原文如此分段）；`è sconvolto` 指 Adam；`una lezione`、`il coraggio`、`rischiare per salvare qualcun altro` 都是 Ava 的推测，不可写成作者定性。
4. 新 3 `Mi irrigidisco` 是 Nathan，`Possiamo ancora rimediare` 是 Ava；`il suo obiettivo` 的 `suo` 指发威胁的人，`farci confessare` 是“逼我们坦白”，不是“我们逼人坦白”。
5. 新 4 `«È vero», bisbiglia lei` 的主语是 Ava；`niente da perdere` 是她的话，不是旁白；`titolo nobiliare` 是贵族头衔；`buona samaritana` 是反讽，`colpevole quanto noi` 是 Nathan 的指责。
6. 新 5 的 `Mi avete costretta!`、`Voi mi avete minacciata quella notte!` 是 Ava 的指控；`Non ti abbiamo costretta a fare nulla`、`Anche tu hai pensato che fosse meglio tacere per il bene di tutti` 是 Nathan 的否认；`dalla polizia` 是“去警察那里/报警”，不是被警察抓。
7. 新 6 的 `salvare il culo della tua famiglia` 是粗话“保住你家族”，不是字面屁股；`Mi disgusti, Nathan Monroe` 是“我厌恶你”；`mi paralizzo` 是 Nathan，`otto, lunghissimi anni` 是爱她的年数，不是交往年数。
8. 新 7 的 `io ed Esme` 是 Damien 与 Esme；他们听了磁带、前夜从林中的冻湖救了 Sophia。`noi quattro` 是 Damien 纠正 Nathan 的范围词，`quelli…sul tetto` 是 Nathan 续说；不要把它读成只有两位主角。
9. 新 8 `Cercate le ombre delle cose che sono state` 是书里红笔划出的句子；`Anche questa è una coincidenza, Damien?` 是 Nathan 反问；`La stessa frase del cazzo che c’era sul nostro biglietto` 的脏话只是情绪强调，核心是“同句”。
10. 新 9 的 `Se queste ombre rimangono inalterate nel futuro…` 是书中红字引文；`Ma che importa?`、`Se deve morire…` 都在引文内，不能把说话人算作作者；`È la stessa frase del biglietto che abbiamo ricevuto io ed Esme` 出自 Damien，`La stessa, Nate!` 才带呼语。
11. 新 10 的 `i nervi tesi`、`stomaco sottosopra` 属 Nathan 的感受；`perdere le staffe` 的是 Damien；`lancia addosso al muro` 是“摔向墙”；`ringhio` 是低吼，不是喊叫。
12. 新 11 的 `Risolvo tutto io` 是 Nathan 的宣称，`E come?` 是 Damien 问；`Può essere solo una persona`/`Solo lui` 是 Nathan 心里断定，但 `al cento per cento` 自认没有十足把握；`Devo andare` 是 Nathan 说，`gelo mio cugino` 是“我冷冷地对表弟说”。
13. 新 12 的 `voce più confortevole`、`schiaffetto giocoso`、`Ci penso io` 都是 Nathan 的动作；`all’altezza del secondo piano` 是二楼；`nuca` 是后头/后颈；`oggetto contundente` 是钝器，不是刀；`prima che possa fermarmi` 是 Damien 拦不住他。
14. 新 13 的 `sangue sulla mia mano` 是手上的血；`precipito giù per la scalinata` 是跌下楼梯；未看见脸的原因明写着 `perché…`，不是失忆或不想看；`il mio aggressore` 没有点名。
15. 原文拼写和标点按 `text/` 逐字保留：`un’ora` 弯引号、`sul tetto quella notte`、`l’ho`、`perché`、`qualcuno lo ha colpito`；中文的“他／她”按说话人与动作归位，不把 Ava 的台词写成旁白。
16. 数字与层级：`24 dicembre, 14:00`、`un’ora fa`、`ieri notte`、`un anno fa`、`otto, lunghissimi anni`、`secondo piano`、`terzo piano`、`noi quattro` 均保留；未改 H1、5 条导航、词汇表、`1-suread` 标引。
17. 门禁数字与 `2-machine.json` 一致：blocks 13、segments 77、segment_miss 0、words 4113；`block_target` 7–13、硬限 2–15；`verdict` ok。
