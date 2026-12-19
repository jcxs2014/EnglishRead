# ch15 · T3 判定表

- 章：Capitolo 13 — Il canto di Natale（`ch15 the christmas carol.md`），4,228 词，**15 块 / 27 片段**。
- R1：独立子代理仅读 `text/ch15_capitolo_13_il_canto_di_natale.txt`，8 条事实；主会话逐条 `start:end` 核对，8/8 成立（`review/ch15/1-suread.json`）。
- R2：重生成 `bash scripts/chapter.sh "<ch15 md>" --json > review/ch15/2-machine.json`：`verdict: ok`，15 块 / 27 片段 / 查无 0；`quote_long 0`、`struct_bad 0`、`empty_quote 0`、`keyword_bad 0`、`cjk_low 0`、`template 0`、`keyword_long 0`、`hole 0`、`block_count 0`。
- 修前：旧 10 块 / 10 片段机器全绿，但 R1 对照 **8/8 有缺**（4、5、6、8 完全无落地；1、2、7 半缺；3 有半）；修后 8/8 落地。块词数 [69,32,31,38,55,45,39,34,37,38,35,38,49,42,34]，全部 30–70 词；建议 8–13，15 超建议、硬限 2–15 内（提示不阻断）。
- 形态偏离一行：**只有第 12 块是 4 句 / 38 词**（`Poi…// Rimango…// Dopo anni…// Sto baciando…`）；同窗若收 3 句就不足 30 词，取 30–70 词下限优先。其余 14 块 1–3 句。第 9、10、11、12、13、15 块含 `…`，是原顺序省略；每段单独逐字验过 27/27。
- 形态：H1 `# 15. Capitolo 13 — Il canto di Natale` 沿用既有；五条导航、子项、`## 本章词汇` 三档、`## 一句话总结` 齐。未改词汇表、H1、导航。修后整书 gate 等下一步记录。

## R4 逐块对应

| 块 | 词 | 中文对应引语 | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 69 | ✓ 12月23日、离圣诞两天；“两天内发电机第三次跳闸”，自己被迫下学校地下室查看；以为像之前会自行恢复，已快一小时，只得靠常理与逻辑找故障 | 他见/想/做 | 通过 |
| 2 | 32 | ✓ 把一个小把手朝上抬——配电盘上唯一仍朝下的一块；电流恢复，地下室灯“click”亮起 | 他做/灯亮 | 通过 |
| 3 | 31 | ✓ “我就让他们那么做了，像任何混蛋会做的那样”；有时觉得 Ava 有理由看不起他；另一些时候只想回到过去改掉 | 他的自认/想法 | 通过 |
| 4 | 38 | ✓ Ellie 有华裔血统，父母迁到苏格兰、开百货店；后来破产，一家只能卖掉公司偿还全部债务 | 旁白交代 | 通过 |
| 5 | 55 | ✓ Scrooge 夜里查看时看见老搭档 Marley 的鬼魂；他被沉重钢链困住，是贪婪该付的残酷代价；Marley 来警告、救他 | 见/说 | 通过 |
| 6 | 45 | ✓ Marley 警告会有三位精灵来访；这是他最后救赎/得救的机会；不想被锁链困得和 Marley 一样就听；Gavin 的声音渐渐低成耳语 | Gavin 转述 | 通过 |
| 7 | 39 | ✓ 被三精灵的探访吓怕后，Scrooge 圣诞早晨醒来、彻底改变：捐出全部财产、救 Tiny、成城里最和善慷慨的人；他说完停顿，转头看“我” | Gavin 说 | 通过 |
| 8 | 34 | ✓ “我站着不动，又转过头”；Gavin 盯他、眉头收拢、唇上挂着含混的笑；“不想落得像 Marley 一样，就得效仿 Scrooge” | Gavin 盯/说 | 通过 |
| 9 | 37 | ✓ Jamie 抬眉问“若我竞选学生代表，有机会赢你吗？”；从一到十，“我”赢的概率？Nathan 恼火答“零” | Jamie 问／Nathan 答 | 通过 |
| 10 | 38 | ✓ “我和 Ava 要谈。”Jamie 一厘米都不动。“我不知道你有没有懂，我在叫你走开”——他尽量客气，却彻底失败 | Nathan 说／Jamie 不动 | 通过 |
| 11 | 35 | ✓ “你要愿意，我示范给你看”，低声，拇指和食指托起她下巴；“再靠近一点”，低声；Ava 向前一步，却还不够 | Nathan 做/说；Ava 动 | 通过 |
| 12 | 38 | ✓ 他用双手捧住她脸颊，就在那一刻 Ava 抢先：“她的唇压上我的”时他愣住；“多年过去，这事真的发生了”；“我正在吻 Ava Clark” | Ava 先吻／他的意识 | 通过 |
| 13 | 49 | ✓ 兜帽人在门前敲门，极其迅速把一张纸条从门下塞入；“我”立刻认出红丝绒蝴蝶结与槲寄生叶；是他还是她藏在这场病态游戏后 | 兜帽人做／他看 | 通过 |
| 14 | 42 | ✓ “我还是继续跑”；对方跑错方向，走廊尽头是死胡同；他喘着气慢慢靠近，怕做一个错动作；兜帽人背对墙 | 他追／对方停 | 通过 |
| 15 | 34 | ✓ 兜帽人仍低头、兜帽完全遮脸；嘴唇紧抿、心跳如鼓，他抓住帽檐把它从脸前掀开；“Ray?” | 他掀／他问 | 通过 |

## R5 判定表

| 断言 | 证据（text 行号） | 结论 | 档位 |
|---|---|---|---|
| 章首日期是 `23 dicembre`、`Due giorni al Natale`，不是 12 月 24 日或圣诞夜；`quasi un’ora fa ormai` 是“已经快一个小时”，不是“第三天” | :22；块 1 | 成立 | 通过 |
| 是**第三次**发电机跳闸；`Alzo una piccola manopola verso l’alto, l’unica che era verso il basso`——把唯一仍朝下的把手向**上**抬，不是往右拨/关掉 | :29；块 2 | 成立 | 通过 |
| Nathan 说的是 `Li ho lasciati fare`：他让对方动手/放任发生，`proprio come farebbe un bastardo qualsiasi` 是自责；不是“我没看见”或“我跳下去救人” | :79；块 3 | 成立 | 通过 |
| Ellie 有华裔血缘：`aveva origini cinesi`；父母迁到**苏格兰**`Scozia` 开大百货店，店后来 `fallì`（失败），全家卖公司还债；不是从中国直接搬来，也不是被赶走 | :109；块 4 | 成立 | 通过 |
| Marley 是 Scrooge 的**老搭档鬼魂**（`fantasma del suo vecchio socio, Marley`），被 `catene d’acciaio` 锁住；`avidità`（贪婪）是生前之罪；他来 `avvertirlo, per salvarlo`——警告并救他，不是来杀 | :244；块 5 | 成立 | 通过 |
| 三精灵（`tre spiriti`）会 `a fargli visita`；是 `ultima possibilità di redenzione, di salvezza` 与 `ultima occasione`；不是三精灵已经登场。Marley 的告诫通过 Gavin 转述，声音 `si affievolisce in un sussurro` | :274–:290；块 6 | 成立 | 通过 |
| Scrooge 被**三精灵探访后** `terrorizzato`，在**圣诞早晨**（`la mattina di Natale`）醒来才变；`Dona tutta la sua ricchezza`（全部财富）、`salva la vita a Tiny`、`il più gentile e generoso`。不是 Nathan 自己捐钱，也不是已经发生的救赎 | :313；块 7 | 成立 | 通过 |
| Gavin 的手在 :352 `La mano di Gavin, però, si chiude attorno al mio braccio`（闭合扣着我手臂）——发生在引语 8 前的叙述句；**引语 8 从 `Resto fermo…` 起不含这句**，中文理解已注明文本证据，不冒充引语。`sopracciglia contratte`、`sorrisetto ambiguo` 正对应“皱眉、含义不明的笑” | :352、:355；块 8＋中文 | 成立 | 通过 |
| `Rappresentante d’istituto` 是学生代表，不是“学生会主席”；Jamie 问的是 Nathan 若参选的胜算（`vincere contro di te`），不是让 Nathan 去参选；从一到十；`Zero` 是 Nathan 的回答，`scocciato` 是恼火 | :385–:391；块 9 | 成立 | 通过 |
| Jamie 不动是“一厘米都不动”（`non si muove di un centimetro`），不是被推；Nathan 的 `ti sto dicendo di andartene` 是第二轮直说，`cercando di essere il più gentile possibile, ma fallendo miseramente` 是叙述者对“失败”的评价；不是 Jamie 先说要走 | :430–:450；块 10 | 成立 | 通过 |
| `Te lo mostro, se vuoi` 是“你要愿意我示范给你看”；`tra pollice e indice`（拇指与食指）托下巴。`Vieni più vicina` 是“再靠近”；**Ava `fa un passo in avanti`（向前一步）**，`ma ancora non è abbastanza` 是旁白判断，不能写成“Nathan 把 Ava 拉过来” | :559–:570；块 11 | 成立 | 通过 |
| 先 `Poi le prendo le guance con le mani`（接着他捧她脸颊），紧接着 **`Ava mi anticipa`（Ava 抢在他前头）**：是她先吻，不是 Nathan 主动亲下；`Rimango stupito`（他愣住）是她嘴唇贴上来的一刻 | :577–:585；块 12 | 成立 | 通过 |
| `Dopo anni, sta succedendo davvero` 是“多年后，真的发生了”；`Sto baciando Ava Clark` 是**现在进行时**；他认识到正在吻的是 Ava。别译成“我从好久以前就吻过 Ava”或把它当旁白事实 | :580–:588；块 12 | 成立 | 通过 |
| `fiocco rosso di velluto` 是红丝绒（不是缎）蝴蝶结；`foglia di vischio` 是一片槲寄生**叶**（不是“槲寄生枝”）；`È lui, o lei, insomma…` 是“是他或她、总之…”的迟疑猜测，兜帽人性别未确定；`gioco malato` 是“病态的游戏” | :709–:712；块 13 | 成立 | 通过 |
| 追的人先跑错方向；`vicolo cieco` 是死胡同、`corridoio è finito` 是走廊到头；他 `con il fiato corto`、`lentamente`、怕动错；**Ava `scivola al mio fianco`（滑到他身旁）**，她手放兜帽人肩上一拽、强迫对方转向“我们”（:739–:742），不是只有 Nathan 一个人到 | :730–:744；块 14＋:739–740 | 成立 | 通过 |
| 掀帽的是 Nathan `afferro il cappuccio e glielo scosto dal viso`；`Ha ancora la testa china` 是兜帽人仍低着头；`tachicardia a mille` 是 Nathan 心跳狂乱。`Sbarro gli occhi` 是他睁大眼；**不是**兜帽人露眼。末尾 `«Ray?»` 带问号，是 Nathan 的疑问判断，不是旁白已确认身份 | :742–:754；块 15 | 成立 | 通过 |
| 旧 2、4、5、9 因 15 块硬限让位，原句仍在 text；旧 1（扩日期）、旧 3、6、7、8 原样保留，旧 10 仅向后延伸至 `gioco malato` 没有改词。移动没有打乱顺序：22→31→79→109→244→274→313→355→385→430→559→577→709→730→742 | `text/` 行号；`3-diff.md` | 成立 | 通过 |

## 分组计数

- **逐字**：15/15 块；27/27 片段；MISS 0；`chapter.sh` rc=0；块词数全部 30–70；最长 69 词（<100）。
- **对应**：R1 8/8 成立落地（修前 8/8 有缺）；15 块按原顺序；R5 15 项全成立；伪造 0；提示型：块数 15 高于建议 8–13（硬限 2–15），0 项阻断。
- **形态**：H1 ✅；导航 5 项 ✅；4 子项齐 ✅；`原句 1–15` 连续；27 片段逐字；除第 12 块 4 句/38 词已记偏离外，其余 1–3 句；词汇三档表格例句全部逐字出自本章 text。
- **假红／误杀**：未把 `per un attimo` 式的受限视角（本章 13 的 `È lui, o lei`）当作旁白事实；未把 Gavin 的 `Se non si vuole finire…` 条件句改写成命令；未把 Nathan 的“零”当作 Jamie 的实际得票；未把 `Ava mi anticipa` 写成 Nathan 主动；未把 `Sbarro gli occhi` 的主人错给 Ray；`…` 是逐段省略、每段已查。

## 已核实为正确（防误修）

1. 开场 `23 dicembre`, `Due giorni al Natale`, `È la terza volta in due giorni` (:22)：12 月 23 日、两天内第三次跳闸，不是 12 月 24 日；`quasi un’ora fa ormai` (:26) 是“已快一小时”。
2. `Alzo una piccola manopola verso l’alto, l’unica che era verso il basso` (:29)：**向上**抬、唯一朝下的一只；`La corrente riprende a funzionare...con un sonoro click` (:31) 是电恢复后灯亮。
3. `Li ho lasciati fare, proprio come farebbe un bastardo qualsiasi` (:79)：Nathan 自认让对方做了，不是“他阻止不了”。后半 `A volte penso che Ava abbia ragione a disprezzarmi. Altre, invece, vorrei solo tornare indietro…cambiare le cose.` 的自悔与过去欲望均保留。
4. Ellie 家史 `origini cinesi`、`si erano trasferiti in Scozia`、`grande magazzino`、`fallì`、`vendere la società…debinditi` (:109) 是父母开的一间百货店，不是 Ellie 开；`debiti` 复数“债”。
5. Marley 出场 (244) 是 Gavin 转述的 Scrooge 故事内画面。`catene d’acciaio`、`vecchio socio`、`avidità` 三词注意；`avvertirlo, per salvarlo` 是“警告他、救他”。
6. 三精灵 `tre spiriti verranno a fargli visita` (274)；`ultima possibilità di redenzione, di salvezza`（救赎/得救的最后机会）与 `ultima occasione`（最后机会）重复，不能合并漏一句。`la voce che pian piano si affievolisce in un sussurro` 是 Gavin 的声音。
7. Scrooge 的 `Dona tutta la sua ricchezza`（不是只捐一些）、`salva la vita a Tiny`（救 Tiny 的命）、`la mattina di Natale`（圣诞早晨）、`completamente`（彻底）保留（:313）。`Terrorizzato dopo la visita di quei tre spiriti` 是被三精灵造访**之后**。
8. 抓臂 :352 `La mano di Gavin, però, si chiude attorno al mio braccio` 是故事里的动作，发生在第 8 引语前；`Resto fermo, immobile e giro di nuovo la testa` 和 `sopracciglia contratte`、`sorrisetto ambiguo` 都在第 8 块。；`Se non si vuole finire come Marley, bisogna seguire l’esempio di Scrooge` (:355) 是条件句，不是命令。
9. `Ho qualche possibilità di vincere contro di te…rappresentante d’istituto?` (:385) 与 `Da uno a dieci…` (:388)、`Zero` (:391) 是 Jamie 的挑衅问与 Nathan 答；`scocciato` 是“恼火/不耐烦”，不是伤心。
10. `«Io e Ava dobbiamo parlare»` (:430)：这是把 Jamie 支走的开场；`Jamie non si muove di un centimetro` (:433)，`ti sto dicendo di andartene` (:436) 才是更直接叫走；`fallendo miseramente` 是“好心客气彻底失败”。不要把三句写成 Jamie 主动离开。
11. 托下巴 :559 是 `prendendole il mento tra pollice e indice`（拇指/食指夹托下巴），不是掐脸；`Vieni più vicina` :568，Ava `fa un passo in avanti` (:570)，`ma ancora non è abbastanza` 是“还不够”。
12. **主动者是 Ava**：`in quell’istante Ava mi anticipa` (:580)，接着 `Rimango stupito…le sue labbra premono sulle mie`，`:587` 是 `Dopo anni, sta succedendo davvero.`，:588 `Sto baciando Ava Clark.`。不能改写为 Nathan 先亲。
13. 兜帽人门口：`una figura incappucciata, ferma davanti alla porta chiusa della stanza di Ava` (:700) 是她房前；`fa scivolare sotto la porta un biglietto` (:709)，`attorno a quel pezzo di carta, c’è un fiocco rosso di velluto e una foglia di vischio`，`È lui, o lei…gioco malato` (:712) 是 Nathan 的猜想，不是身份确认。
14. 追：`comincia a correre dalla parte opposta del corridoio` (:718)，`Corro, corro e corro` (:724)，`vicolo cieco` + `ha corso dalla parte sbagliata e il corridoio è finito` (:730)，`fiato corto…lentamente` (:733)。**Ava 追到**：`Ava scivola al mio fianco…Appoggia la mano sulla sua spalla, strattonandola appena` (:739)，`Lo obbliga a girarsi verso di noi` (:742)。不能写 Nathan 独自到或 Ava 还在远处。
15. 收尾：`Ha ancora la testa china e il cappuccio che copre interamente il suo viso` (:742)，`afferro il cappuccio e glielo scosto dal viso` (:745) 是 Nathan 掀；`Sbarro gli occhi` (:748) 是 Nathan 本人的眼；`Ava si ritrae` (:751) 是 Ava 退一步；最后 `«Ray?»` (:754) 是疑问，旁白未替读者确认。
