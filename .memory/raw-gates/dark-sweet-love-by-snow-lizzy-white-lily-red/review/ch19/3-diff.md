# ch19 · R3 对账

- 章：Capitolo 17 — Il Natale delle bugie（`ch19 the christmas of lies.md`），4,113 词；旧 **13 块 / 13 片段 → 新 13 块 / 77 片段**，引语块词数 **65, 63, 36, 64, 57, 63, 67, 38, 66, 39, 61, 60, 34**（全部 30–70；最小 34，最大 67）。
- R1：独立子代理只读 `text/ch19_capitolo_17_il_natale_delle_bugie.txt` 得 8 条（`review/ch19/1-suread.json`）；主会话逐条回源。旧 13 块里没有一条 R1 事实完整落地：旧 1 只写到 Ava 等 Adam、缺 `24 dicembre, 14:00` 与 `non ricorda nulla`；旧 2–9 依次只是书在床头、`Neanche dopo` 的片段、“如果传出去”、`Non sapevo` 三连、朝她迈步再指门、去找 Damien 的开头、向 Damien 列线索、`catene`；旧 10–13 仅覆盖 `Se queste ombre…`、砸书、`Ci penso io`、跌下楼梯。**修后 8/8 落地。**
- 修后：**13 块 / 77 片段 / 查无 0 / 空引语 0**。原文顺序：① :31–:49 →② :70–:82 →③ :115–:121 →④ :235–:238 →⑤ :241–:250 →⑥ :292–:304 →⑦ :427–:448 →⑧ :610–:613 →⑨ :637–:649 →⑩ :652 →⑪ :661–:679 →⑫ :688–:727 →⑬ :730–:733。`…` 是省略上下文，各片段仍逐字回查，`chapter.sh` 计 77 片段全中。
- 计句口径（引语内原句末标点，含开头日期短句）：**5 / 8 / 4 / 7 / 7 / 5 / 7 / 5 / 6 / 2 / 7 / 5 / 2**。**11/13 块超过 3 句**（只有第 10、13 块各 2 句）；11 个超句块依次为 1、2、3、4、5、6、7、8、9、11、12。本章多对白与三字短句，15 块硬限下同时要保 8 条 R1 事实与 30–70 词，无法再把多数块拆进 1–3 句而不超块数或掉事实；已按实数记下，不伪造句数、不拼非原句。`block_target` **7–13**，13 块在建议内。

## R1 八条对照

| R1 事实 | 修前 | 修后落地块（text 行） | 修后引语落点 |
|---|---|---|---|
| 1 12 月 24 日 14:00，Nathan 在 Ava 床上等她；一小时前她去看前夜被击中头部、除被陌生人拖到礼拜堂外均不记得的 Adam | 旧 1 只有等她/一小时/前夜被打；无日期时刻，无“不知怎么到礼拜堂、不知陌生人脸” | **新 1**（:31–:49） | `24 dicembre, 14:00 … Sono nella stanza di Ava…aspetto che torni. … Un’ora fa è andata da Adam…mi dice che qualcuno lo ha colpito alla testa. … Per il resto, non ricorda nulla, né come è arrivato alla cappella né il volto dello sconosciuto…` |
| 2 Ava 回来说 Adam 很差、惊魂未定、什么都不记得，只重复正回房时被人打；她随后提议说真话，认为若对方要逼他们坦白，还能补救 | 旧 3 只有 `Neanche dopo…` 的责问；旧 6 只有指门；无 Adam 报告、`lezione/coraggio`、`Dovremmo dire la verità / rimediare` | **新 2–3**（:70–:121） | 新 2：`«Male, è sconvolto. Non ricorda nulla. Ha ripetuto…qualcuno lo ha colpito». … «Io credo che volesse darci una lezione». … «…il coraggio di rischiare per salvare qualcun altro…»`；新 3：`«Dovremmo dire la verità» … Mi irrigidisco… «Possiamo ancora rimediare» … «farci confessare…»` |
| 3 Ava 回击说自家无贵族头衔、无 Monroe 家的巨富，她只想做正确的事；Nathan 叫她别装好人，说她同样有罪 | 旧 4 只有“如果传出去”的代价，无“没有头衔/财富”“做对的事”“同样有罪” | **新 4**（:235–:238） | `«Io non ho niente da perdere. La mia famiglia non possiede nessun titolo nobiliare, né ha la grande ricchezza…» … «Io voglio solo… fare la cosa giusta». … «Non comportarti da buona samaritana, Ava. … Tu sei colpevole quanto noi».` |
| 4 Ava 喊那夜他们威胁了她；Nathan 否认强迫她，说她当时也认为沉默对大家好，并问她为何没去报警 | 旧 5–6 只有 `Non sapevo` 与“想弥补却指门”；无 `costretta/minacciata`、`tacere`、`polizia` | **新 5**（:241–:250） | `«Mi avete costretta!»… «Voi mi avete minacciata quella notte!». … «Non ti abbiamo costretta a fare nulla» … «Anche tu hai pensato che fosse meglio tacere…». … «E allora perché non sei andata dalla polizia?… Perché non l’hai fatto, eh?»` |
| 5 Ava 说 Nathan 更在乎保住自家，骂他“Mi disgusti, Nathan Monroe”；Nathan 僵住，想起这话出自他爱了八年的女孩 | 旧 7 只有“去找 Damien”，旧 8 只有线索清单；无“保家”“Mi disgusti”、僵住与八年 | **新 6**（:292–:304） | `«…salvare il culo della tua famiglia…». … «Mi disgusti, Nathan Monroe». … A quelle parole, mi paralizzo. … Faccio un passo all’indietro, intontito. … …la ragazza che ami da otto, lunghissimi anni.` |
| 6 Damien 承认与 Esme 收到同样纸条、听磁带，前夜从林中冻湖救 Sophia；说对方针对四人——那夜在屋顶的人 | 旧 8 只有线索清单；旧 9 只有 `catene`；无同纸条/同磁带/救 Sophia/`noi quattro`/屋顶 | **新 7**（:427–:448） | `«Nat, io ed Esme… abbiamo ricevuto lo stesso biglietto». … «Anche noi abbiamo ascoltato le cassette. Ieri notte, abbiamo salvato Sophia dal lago ghiacciato nel bosco…» … «Ha preso di mira noi quattro…» … «Quelli che erano sul tetto quella notte».` |
| 7 Nathan 指红笔划线 `Cercate le ombre…` 与他们的纸条相同；Damien 又说另一处划线正是他与 Esme 纸条原话；Damien 把书摔向墙 | 旧 9 只有 `catene`；旧 10–11 有 `Se queste ombre…` 与砸书；无 `Cercate le ombre` 与“与我们的纸条相同” | **新 8–10**（:610–:652） | 新 8：`“Cercate le ombre delle cose che sono state”. … «…La stessa frase…che c’era sul nostro biglietto»`；新 9：`… una frase sottolineata. … “Se queste ombre rimangono inalterate nel futuro…” … «È la stessa frase del biglietto…io ed Esme. La stessa, Nate!»`；新 10：`… Prende il libro e lo lancia addosso al muro…` |
| 8 Nathan 认定幕后只一人，说“Risolvo tutto io”后离开 Damien 房间；到二楼听近处响动，未转身后脑遭钝器击中，手上有血，未看见袭击者的脸便跌下楼梯 | 旧 12 只有 `Ci penso io`、旧 13 只有跌下，无 `Risolvo tutto io`、`solo una persona`、二楼、`nuca`、血 | **新 11–13**（:661–:733） | 新 11：`«Risolvo tutto io»… «Può essere solo una persona. Solo lui…la prova…sta urlando…» … «Devo andare»`；新 12：`«Ci penso io»…«Tu non fare cazzate…» … Sono all’altezza del secondo piano…un rumore… Un rumore vicino. … un oggetto contundente mi colpisce alla nuca.`；新 13：`… c’è del sangue sulla mia mano. … Non riesco a vedere il volto…precipito giù per la scalinata.` |

## 重组与编号

| 新号 | 来源 | 说明 |
|---:|---|---|
| 1 | 旧 1 三句全留＋补 :31、:49 末句 | 日期时刻、Ava 床、一小时、前夜被打、记忆空白（R1-1） |
| 2 | 新增 | Adam 差、不记、回房即被打；`lezione`、`coraggio` 推测（R1-2） |
| 3 | 新增 | `Dovremmo dire la verità`、僵住、`rimediare`、逼坦白（R1-2） |
| 4 | 新增 | 无头衔无巨富、只做对的事；被骂装好人、同样有罪（R1-3） |
| 5 | 新增 | `Mi avete costretta`、否认、沉默对大家好、为何不报警（R1-4） |
| 6 | 新增 | 保家族、`Mi disgusti, Nathan Monroe`、僵住、八年（R1-5） |
| 7 | 新增 | 同纸条、同磁带、救 Sophia、`noi quattro`、屋顶（R1-6） |
| 8 | 新增 | `Cercate le ombre…` 与我们纸条同句（R1-7） |
| 9 | 旧 10 全块保留＋新增 :637、:649 | 第二处划线句、那是 Damien 与 Esme 纸条原话（R1-7） |
| 10 | 旧 11 全块保留 | 绷紧的胃、砸书、低吼（R1-7） |
| 11 | 新增 | `Risolvo tutto io`、只有一个他、非全知、`Devo andare`（R1-8） |
| 12 | 旧 12 全块保留＋新增 :715/:718/:727 | `Ci penso io`、安抚与轻拍、离开；二楼近响、后脑钝器（R1-8） |
| 13 | 旧 13 全块保留＋新增 :730 | 摸头见血、没看见脸、跌下楼梯（R1-8） |

- **全块/整句保留**：旧 1 的 3 句（嵌入新 1，成为该块第 2–4 个原句片段）、旧 10（新 9 中段）、旧 11（新 10）、旧 12（新 12 开头）、旧 13 的最末句（新 13 第二句）。旧 2（《圣诞颂歌》在柜上）、旧 3（`Neanche dopo…`）、旧 4（丑闻毁我一生）、旧 5（`Non sapevo` 三连）、旧 6（想弥补、她指门）、旧 7（去找 Damien 的过渡）、旧 8（线索清单）、旧 9（`catene`）让位。取舍理由：旧 13 块无一条 R1 完整，13 块建议上限（7–13）内只能优先补全“时刻→Adam 记忆空→Ava 的提议→头衔与罪→代价→威胁与报警→`Mi disgusti`→同纸条与同磁带→红字同文→砸书→只有一个他→二楼被击→血与脸”的链条；让位句未改写原意，可在 `text/` 回查。
- 修后 `review/ch19/2-machine.json` verdict ok：blocks 13、segments 77、segment_miss 0、quote_long 0、struct_bad 0、empty_quote 0、keyword_bad 0、cjk_low 0、template 0、keyword_long 0、hole 0、block_count 0。词数 [65,63,36,64,57,63,67,38,66,39,61,60,34] 全 30–70；`block_target` 7–13，13 块在建议内；全部引语 ≤100 词。
- 原文拼写按 `text/` 逐字保留（如 `un’ora` 的弯引号、`sul tetto quella notte`、`l’ho` 不改成直引号）。`solo una persona / Solo lui` 的省略三段各自为句，未拼成一句；`…` 分隔的每段仍逐字核。

## 防误读（中文/关键词顺带校）

- 新 1 `24 dicembre, 14:00` 是 12 月 24 日 14:00；`Sono nella stanza di Ava` 的叙述者是 Nathan（男性），不是 Ava；`Un’ora fa è andata da Adam` 是 Ava 去看 Adam。`era messo male` 指前夜 Adam 情况差，`qualcuno lo ha colpito alla testa` 是被击头；`non ricorda nulla, né…né…` 是两重否定，不能写成“记得礼拜堂”。`cappella` 是礼拜堂不是教堂穹顶。
- 新 2 `Ava butta fuori un sospiro esausto.` 无语义缺失，是 Ava 叹气；`è sconvolto` 指 Adam 惊恐/崩溃，不是 Ava；`Ha ripetuto che stava tornando in camera e poi… qualcuno lo ha colpito` 是 Adam 的复述。`Io credo che volesse darci una lezione` 的 `volesse` 指袭击者；`Voleva vedere se avevamo il coraggio di rischiare per salvare qualcun altro` 是 Ava 的猜测，`Tu non pensi sia così?` 是她问 Nathan，不是旁白评价。
- 新 3 `Dovremmo dire la verità` 是 Ava 的提议；`Mi irrigidisco a quell’affermazione` 的主语是 Nathan；`Possiamo ancora rimediare` 是她继续说的；`magari possiamo prendere in considerazione di farlo` 的 `lo` 指坦白，不是“补救”本身。`farci confessare` 的 `farci` 是“逼/使 我们”。
- 新 4 `«È vero», bisbiglia lei` 是 Ava；`Io non ho niente da perdere` 是她的反唇而非事实断言；`titolo nobiliare` 是贵族头衔，`potente famiglia Monroe` 是 Monroe 家的权势/巨富。`buona samaritana` 是反讽的“好心女施主”；`Tu sei colpevole quanto noi` 是 Nathan 对她的指控，不是作者判断；`Ho la fronte sudata` 是 Nathan 的生理反应，不是 Ava。
- 新 5 `Mi avete costretta!`/`Voi mi avete minacciata quella notte!` 是 Ava 的指控（`avete` 复数，指 Nathan 一方），不是旁白自证；`Non ti abbiamo costretta a fare nulla` 与 `Anche tu hai pensato che fosse meglio tacere per il bene di tutti` 是 Nathan 的否认与反指。`dalla polizia` 是“去警察那里/报警”，不是被警察抓；`Potevi farlo` 是“你本可以去”不是“你做过”。
- 新 6 `salvare il culo della tua famiglia` 的粗话直译是“保住你家屁股/脱身”；`Mi disgusti, Nathan Monroe` 是“你让我恶心/我厌恶你”；`mi paralizzo` 是 Nathan 僵住，`Faccio un passo all’indietro` 是他退了一步；`otto, lunghissimi anni` 是爱她的年头，不是两人交往八年。`ciò che senti` 用第二人称泛指，不是对读者发指令。
- 新 7 `Porca puttana` 是 Damien 的粗口；`anche noi abbiamo ascoltato le cassette` 的 noi 是 Damien 与 Esme；`salvato Sophia dal lago ghiacciato nel bosco` 是前夜他们所救，别和 Nathan/Ava 救 Adam 混。`Ha preso di mira noi quattro` 的施事是“对方”，`quelli che erano sul tetto quella notte` 是 Nathan 续说，不是 Damien 补的名字；`noi quattro` 不指两位男主。
- 新 8 `Cercate le ombre delle cose che sono state` 是书页红笔划线引句；`sussurro, indicando la sottolineatura in rosso` 的主语是 Nathan；`Anche questa è una coincidenza, Damien?` 是他反问，`tanto per dire`；`La stessa frase del cazzo che c’era sul nostro biglietto` 是他说“极像/同句”的判断，`del cazzo` 只是加强语气。
- 新 9 `E anche questa ha una frase sottolineata` 仍是 Nathan 看见下一处；`“Se queste ombre…”` 是书中引文，`popolazione in sovrappiù` 是“过剩人口”，不是旁白赞成死亡；`Non è possibile` 等省略是 Damien 被打断前反应；`È la stessa frase del biglietto che abbiamo ricevuto io ed Esme` 是 Damien 说的，`La stessa, Nate!` 是重复强调；`io ed Esme` 是 Damien 与 Esme，不是 Nathan 与 Esme。
- 新 10 `nervi tesi`、`stomaco sottosopra` 是 Nathan 的感受，砸书的施事是 Damien；`perdere le staffe` 是“失控/发火”；`lancia addosso al muro` 是“摔向墙”；`ringhio` 是低吼而不是喊叫；`si propaga` 的主语是低吼。
- 新 11 `Risolvo tutto io` 是 Nathan 说的，`E come?` 是 Damien 问，`angoscia` 是 Damien 声音里的焦虑；`Può essere solo una persona / Solo lui` 是 Nathan 心里断定，`Non posso esserne sicuro al cento per cento` 是他的保留，不能写成已经点名；`la prova…sta urlando` 是比喻；`Devo andare` 的主语是 Nathan，`gelo mio cugino` 是“我冷冷地对表弟说”，并非表弟说。
- 新 12 `voce più confortevole`/`schiaffetto giocoso` 是 Nathan 用来安慰 Damien；“Ci penso io”和“Risolvo tutto io”都是他的承担，不表示他已有计划；`prima che possa fermarmi` 是 Damien 没来得及拦他；`all’altezza del secondo piano` 是二楼；`Un rumore vicino` 是“近处一声响”；`oggetto contundente` 是钝器，`nuca` 是后脑/后颈；`Non faccio in tempo a girarmi` 是“来不及回头”。
- 新 13 `Strizzo gli occhi` 是眯眼，`mi tocco la testa` 是摸头；`sangue sulla mia mano` 是手上的血，`precipito giù per la scalinata` 是跌下楼梯；`Non riesco a vedere il volto` 的原因是`perché precipito…`（因为正在摔下），不是不想看或失忆。`il mio aggressore` 是未露脸的袭击者，不是某人名。
- 原词/数字不改：`24 dicembre, 14:00`（不是 23 日）、`un’ora fa`、`ieri notte`、`un anno fa`、`otto, lunghissimi anni`、`secondo piano`、`terzo piano`；`due frasi`等数字在原文出现而未混入引语。未改本章词汇表、H1、五条导航。

## 修后门禁

`bash scripts/chapter.sh "<ch19 md>"` rc=0：**13 块 / 77 片段 / 查无 0**；4,113 词；`block_target` **7–13**，13 块在建议内；硬限 2–15；块词数全 30–70；全部引语 ≤100 词。`bash scripts/chapter.sh "<ch19 md>" --json > review/ch19/2-machine.json` 重生成：verdict ok；blocks 13、segments 77、segment_miss 0、quote_long 0、struct_bad 0、empty_quote 0、keyword_bad 0、cjk_low 0、template 0、keyword_long 0、hole 0、block_count 0。提示型（不阻断）：11/13 块句数超过 3（见上）；其余无 `block_target` 偏离。
