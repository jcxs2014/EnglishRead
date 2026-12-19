# ch20 · T3 判定表

- 章：Capitolo 18（`ch20 falling for my ex again at christmas.md`），4,084 词。**13 块 / 26 片段**，`block_target` 7–13（13 在建议内；硬限 2–15）。
- R1：独立子代理只读 `text/ch20_capitolo_18_come_innamorarsi_di_nuovo_de.txt`，列 8 条（`review/ch20/1-suread.json`）；主会话逐条回源。旧 10 块**没有一条 R1 事实完整落地**；修后 **8/8**。
- R2：`bash scripts/chapter.sh "<ch20 md>" --json > review/ch20/2-machine.json` 重生成：`verdict: ok`，blocks 13 / segments 26 / segment_miss 0；`quote_long 0`、`struct_bad 0`、`empty_quote 0`、`keyword_bad 0`、`cjk_low 0`、`template 0`、`keyword_long 0`、`hole 0`、`block_count 0`。
- 块词数：**30 / 50 / 58 / 67 / 54 / 54 / 67 / 54 / 60 / 67 / 69 / 53 / 62**（全 30–70）。旧 10 块 16 片段 → 新 13 块 26 片段。
- 形态偏离：按原句句末标点计（引语内独立问句/叹句计入，省略号不计），句数 **2 / 5 / 4 / 7 / 6 / 5 / 4 / 4 / 3 / 7 / 7 / 6 / 6**。**第 2–8、10–13 共 11 块超过 3 句**，第 1 块 2 句、第 9 块 3 句。原因是多对白、引语短句与 8 条 R1 事实在 13 块建议上限内的取舍；已在 `3-diff.md` 与本节记实际句数，不伪造句数、不拼非原句。
- 形态：H1、5 项导航、4 子项齐；`原句 1–13` 连续；词汇三档齐、例句逐字来自本章 text；H1/导航/词汇未改（仅导航概括补上 Aiden 承认撒谎）。

## R4 逐块对应

| 块 | 词 | 中文对应引语（要点） | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 30 | ✓ 我来到 Esme 房门前，不祥寂静，握把推门，房间是空的 | 我进门／房空 | 通过 |
| 2 | 50 | ✓ Aiden 承认撒谎：“快被 Esme 气死”；刚才 Logan 和 Sophia 拖她走，她明确叫他别跟；她不想他碍事 | 他承认／她被拖走 | 通过 |
| 3 | 58 | ✓ 寒意、脑中惨状拼合：痴迷《圣诞颂歌》的疯子不是 Sophia 就是 Logan；Logan 独自面对两个女孩；三秒说出她去哪 | 他推断／他逼问 | 通过 |
| 4 | 67 | ✓ Sophia 与 Logan 在屋顶几米外堵住每条退路，强逼她上来；从前她会怕；Logan 威胁开口就倒霉，Sophia 说没人信、视频已删 | 他们胁／她反抗 | 通过 |
| 5 | 54 | ✓ Sophia 被“空口威胁”刺到，说“下次可以比把你扔坑里埋掉更狠”；Logan 僵住转问“是你把她扔进坑里的？” | 她说漏／他追问 | 通过 |
| 6 | 54 | ✓ Sophia 一巴掌打中 Logan，他受惊手指滑脱；Esme 脚滑、伸手只抓冷空气、失衡后仰坠落 | 她打他／她滑落 | 通过 |
| 7 | 67 | ✓ Damien 探身屋顶边，一手撑檐、一手扣住她肩，肌肉因用力发抖；他全力拉回，两人失衡滚在湿水泥地上 | 他救／两人滚倒 | 通过 |
| 8 | 54 | ✓ Esme 说死也不是大损失；Damien 一僵后答“如果你死，我承受不了”，要继续呼吸也只剩余壳，灵魂跟她走，分不清你我边界 | 她自轻／他告白 | 通过 |
| 9 | 60 | ✓ Esme 抬身消掉颈间距离，绝望地吻他；他双手扣背拉近，她抓住他仍因肾上腺素紧绷发抖的手臂 | 她先吻／相拥 | 通过 |
| 10 | 67 | ✓ Sophia 吼“你从没像看她那样看我”，说漏去年“让你们分手”；Damien 低声问什么意思；Esme 冷水浇身，问是不是告诉他父亲两人在一起 | 她说漏／她质问 | 通过 |
| 11 | 69 | ✓ 望着自己：头发、眼、身体脸都没错；“我本身没有错。我只是不同”；垂眼呼气；对镜笑几秒，不再找要改正的缺陷 | 她看／她接纳 | 通过 |
| 12 | 53 | ✓ 他转头看她：忘了她什么都不知道，找她前已和 Nathan 谈过，本要告诉她，当然是在发现她悬在屋顶半空前；她问 Nathan 关什么事 | 他说／她追问 | 通过 |
| 13 | 62 | ✓ 他透露 Nathan 和 Ava 收到完全一样的纸条：槲寄生、红蝴蝶结、信；对方不满足于两人，织了更大的网；“我们都在里面。全部四个人” | 他揭示／四人入局 | 通过 |

## R5 判定表

| 断言 | 原文证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 新 1 `arrivo davanti alla porta della stanza di Esme` 是 Damien 到门前；`il silenzio... cattivo presagio` 是预兆描写，`maniglia` 是把手、`vuota` 是房空 | :52，块 1 | 成立 | 通过 |
| 新 2 `«E va bene, ho mentito!»` 是 Aiden 认错；他“起来”的 `si alza` 是 Aiden；`trascinando via` 是 Logan 与 Sophia 拖 Esme，`lei mi ha detto esplicitamente di non andare con loro` 是 Esme 明确不许跟 | :112，块 2 | 成立 | 通过 |
| 新 2 `sono arrabbiato a morte con Esme` 是 Aiden 的抱怨；`lei mi ha detto` 的 `lei` 指 Esme；`non mi voleva tra i piedi` 是他的话，不是旁白事实 | :112，块 2 | 成立 | 通过 |
| 新 3 `deve per forza essere… Logan` 是 Damien 的推断，非叙述者宣布；`entrambe` 是 Sophia 与 Esme 两女孩；`alla sua mercé` 是“在他掌握中” | :130、:133，块 3 | 成立 | 通过 |
| 新 3 `Ti do tre secondi` 是 Damien 的威胁；`dove l’hanno portata` 问去处；`hanno`（第三人称复数）说明带走她的是别人 | :136，块 3 | 成立 | 通过 |
| 新 4 `mi sbarrano ogni via di fuga`、`costretta a salire... con la forza` 指 Sophia 与 Logan 强迫 Esme；`Un tempo... terrorizzata` 不是现在的恐惧 | :202，块 4 | 成立 | 通过 |
| 新 4 `urla Logan sovrastando il vento` 的 `Se parli, fai una brutta fine` 是 Logan 的威胁；`aggiunge sprezzante Sophia` 的 `Nessuno ti crederebbe mai` 与 `ho già cancellato tutti i video` 出自 Sophia | :211、:214，块 4 | 成立 | 通过 |
| 新 5 `minacce a vuoto` 是 Esme 反问；`Sai di cosa sono capace` 与 `La prossima volta potrei... fossa e seppellirti` 出自 Sophia；`si irrigidisce... verso di lei` 的主语是 Logan | :238、:241，块 5 | 成立 | 通过 |
| 新 5 `Sei stata tu a buttarla nella fossa?` 是 Logan 对 Sophia 的惊问；`la` 指 Esme；`buttare nella fossa` 是被扔进坑里（不是泛泛“陷阱”）；此处没有 Sophia 明说认罪 | :241，块 5 | 成立 | 通过 |
| 新 6 `Sophia lo colpisce in pieno volto` 的 `lo` 指 Logan；`nella sorpresa`, `le dita di Logan scivolano via` 指受惊手指滑脱，不是蓄意松手 | :310，块 6 | 成立 | 通过 |
| 新 6 `il mio piede perde aderenza sul cornicione` 的 `mio` 是 Esme；`appiglio` 是支撑处，`aria gelida` 是抓空；`precipito all’indietro` 是向后坠 | :313、:316，块 6 | 成立 | 通过 |
| 新 7 `È sdraiato... una mano... l’altra ancorata alla mia spalla` 的主语是 Damien；`tremano per lo sforzo` 是手臂肌肉；`Mi tira indietro` 的施事是 Damien | :334、:337，块 7 | 成立 | 通过 |
| 新 7 `perdiamo entrambi l’equilibrio` 是两人都失衡；`ruzzolare sul cemento bagnato` 是滚倒在湿水泥地；`uno sopra l’altro` 是一上一下；没有第三人在场 | :337，块 7 | 成立 | 通过 |
| 新 8 `«Non sarebbe stata una grande perdita».` 是 Esme 先前的话；`Se tu dovessi morire…` 起是 Damien 的回应，`dovessi` 为虚拟条件，`non potrei sopravvivere` 是 Damien 的第一人称 | :364、:367，块 8 | 成立 | 通过 |
| 新 8 `Continuerei a respirare` 不是活下去的同义；`di me non rimarrebbe più nulla` 是自我消散；`dove finisco io e dove cominci tu` 是“我/你”的边界 | :367，块 8 | 成立 | 通过 |
| 新 9 `mi sollevo appena` 与 `lo bacio` 的施事是 Esme；`Le sue mani` 是 Damien 的手，`mi trascinano contro di sé` 是他把她拉近 | :385、:394，块 9 | 成立 | 通过 |
| 新 9 `ancora tesi e tremanti per l’adrenalina di prima` 指 Damien 的手臂仍紧绷发抖；`di prima` 指屋顶惊险后的肾上腺素，不是害怕亲吻 | :394，块 9 | 成立 | 通过 |
| 新 10 `farvi lasciare l’anno scorso` 是 Sophia 的失言，意为“让你们俩在去年分手”；`voce pericolosamente bassa` 是 Damien 的追问声音 | :424、:430，块 10 | 成立 | 通过 |
| 新 10 `La verità mi investe come una secchiata d’acqua gelata` 的 `mi` 是 Esme；`Sei stata tu` 与 `a dire a suo padre` 是 Esme 的推断式质问；`vero?` 不是 Sophia 的供词 | :433，块 10 | 成立 | 通过 |
| 新 11 `niente di sbagliato in questi capelli / nei miei occhi / in questo corpo` 并列排比；`Sono soltanto diversa` 是 Esme 的自述，不是他人评价 | :478、:481、:484，块 11 | 成立 | 通过 |
| 新 11 `Abbasso lo sguardo` 与 `Mi sorrido allo specchio` 的主语是 Esme；`senza cercare difetti da correggere` 是“不找要改的缺陷”，`per qualche secondo` 限定时间 | :487，块 11 | 成立 | 通过 |
| 新 12 `Lui si volta a guardarmi` 的他是 Damien；`prima di cercarti ho parlato con Nathan` 是早于找她；`sospesa a mezz’aria sul tetto` 回指 Esme 坠落被抓住前的一刻 | :556，块 12 | 成立 | 通过 |
| 新 12 `Scuoto il capo` 的主语是 Esme；`ironia e rabbia nelle sue ultime parole` 指 Damien 的话；`E Nathan cosa c’entra` 是 Esme 发问，不是回答 | :559，块 12 | 成立 | 通过 |
| 新 13 `stessi identici biglietti` 是“完全相同”而非相似；`che arrivano a noi` 的“我们”是 Damien 与 Esme；`rivela lui` 是 Damien 透露 | :562，块 13 | 成立 | 通过 |
| 新 13 `Il vischio, il fiocco rosso, le lettere… tutto` 是纸条线索；`non si sta accontentando di noi due` 扩大范围；`E ci siamo dentro tutti. Tutti e quattro»` 明说四人都在网里，不是“四个人全知内情” | :562，块 13 | 成立 | 通过 |
| 旧 1→新 1 全句保留；旧 2→新 2 前补承认；旧 3→新 3 补三秒；旧 5→新 7 补拉回；旧 6→新 8 前加 Esme 的话；旧 8→新 10 后接追问；旧 9→新 11 前加镜中肯定；旧 10→新 13 补全整段；新 4/12 为新加，旧 4 让位 | `3-diff.md` 编号表 | 成立 | 通过 |
| 全部 13 块 26 片段逐字可回查 `text/`；引语中的 `…` 只省略原文，未改词；H1、5 导航、词汇三档未改（例句均出自本章 text）；`原句 1–13` 连续 | `2-machine.json`；`3-diff.md` | 成立 | 通过 |

## 分组计数

- **逐字**：13/13 块；26/26 片段；查无 0；`chapter.sh` rc=0；块词数全 30–70，最大 69 词（<100）。R4 13 块全通过。
- **对应**：R1 8/8 修后落地（修前无一条完整）；新 13 块按原文起点排序；R5 26 项成立；伪造 0；中文引述与关键词有引语支撑。提示型：11/13 块按句末标点超过 3 句（2–8、10–13），第 1 块 2 句、第 9 块 3 句；块数 13 在建议 7–13 内；0 阻断。
- **形态**：H1 ✅；导航 5 项 ✅；4 子项齐 ✅；`原句 1–13` 连续；`3-diff.md` 有旧新映射。词汇三档齐，例句逐字来自本章 text；H1、导航、词汇未改（导航概括只补 Aiden 承认撒谎）。

## 已核实为正确（防误修）

1. 新 1 的 `spingo la porta ed entro`、`la trovo vuota` 的主语都是 Damien；`il silenzio che mi accoglie` 中的 `mi` 是他。空房原因留待下一段，不在本块加解释。
2. 新 2 的 `E va bene, ho mentito!` 是 Aiden 对“有没有撒谎”的承认；后面“气死了”仍是他的情绪。`trascinando via` 与 `esplicitamente di non andare con loro` 是同一段里对 Esme 被拖走、叫他别跟的证言，不可删。
3. 新 3 的 `deve per forza essere… Logan` 保留省略号；“Logan, che...”的逗号是原文同位补语；`entrambe` 指 Sophia 与 Esme，不能写成“两个男孩”或“两股势力”。
4. 新 4 的 `Un tempo una situazione del genere mi avrebbe terrorizzata` 的主语是 Esme；`hai sentito cos’ha detto?` 是 Logan 对 Esme 说；`Se parli` 是 Logan 的威胁、`Nessuno ti crederebbe mai` 是 Sophia 的威胁，两句不可对调。
5. 新 5 的 `Sophia mi taglia di nuovo la strada` 是 Sophia 拦路；`Sai di cosa sono capace` 的 `sono` 是 Sophia；`Logan si irrigidisce e si gira di scatto verso di lei` 是 Logan 的反应；`Sei stata tu a buttarla nella fossa?` 的 `la` 指 Esme。
6. 新 6 的 `Sophia lo colpisce in pieno volto` 里的 `lo` 指 Logan，不是 Esme；`le dita di Logan scivolano via dal colletto della mia divisa` 的主语是 Logan 的手指；`appiglio` 是“能抓的东西”，不是名词“武器”。
7. 新 7 的 `una mano... l’altra ancorata alla mia spalla` 指 Damien 两手的分配；`I muscoli del braccio gli tremano` 的 `gli` 是 Damien；`uno sopra l’altro` 是两人一起滚倒，不是有人压住别人。
8. 新 8 的 `«Non sarebbe stata una grande perdita»` 是 Esme 的自轻话，不能归给 Damien；Damien 的“如果你死”是 `Se tu dovessi morire…`，`io non potrei sopravvivere` 的 `io` 是他；引语结尾停在 `dove cominci tu.`，原文后面还有无引号收束的未引句，`»` 未硬加。
9. 新 9 的 `Mi sollevo appena`、`lo bacio` 是 Esme 的动作；`Le sue mani... mi trascinano` 是 Damien 的手；`Mi aggrappo alle sue spalle` 仍是 Esme 的动作；`l’adrenalina di prima` 是刚才的惊恐，不是“爱的肾上腺素”。
10. 新 10 的 `farvi lasciare l’anno scorso` 是 Sophia 对 Damien 说“我让你们分手”的失言，不是“我让你们在一起”；`suo padre` 是 Damien 父亲，不是 Esme 父亲；`Sei stata tu... vero?` 是 Esme 问，尚未得到回答。
11. 新 11 的 `niente di sbagliato in questi capelli` 是白发，`nei miei occhi` 是红瞳；`Sono soltanto diversa` 是 Esme 的自我接纳，不是“我很特别”；`Abbasso lo sguardo... polmoni` 之后原文还有 `Quando torno...`，但本块用 `…` 省略，中文不可补句。
12. 新 12 的 `Prima di cercarti ho parlato con Nathan` 是 Damien 说；`Ero venuto da te per raccontarti tutto` 是过去未完的打算；`sospesa a mezz’aria sul tetto` 是他说 `ovviamente` 的黑色幽默；`E Nathan cosa c’entra` 是 Esme 问，不是她知道内情。
13. 新 13 的 `stessi identici biglietti` 是“完全相同的纸条”，不是相似；`Il vischio, il fiocco rosso, le lettere… tutto` 与 `tutti e quattro` 都在 Damien 的话里；`non si sta accontentando di noi due` 的主语是 `Chiunque ci stia perseguitando`。
14. 引语内的 `perché`, `perché`, `anch’io`, `più`, `qualcuno` 等拼写按 `text/` 逐字，未换 ASCII、未改标点；`«...»` 内外嵌套关系保持原样。
15. 门禁数字与 `2-machine.json` 一致：blocks 13、segments 26、segment_miss 0、words 4084；`block_target` 7–13、硬限 2–15；`verdict` ok；无 quote_long、cjk_low、keyword_bad、struct_bad、empty_quote、template、keyword_long、hole。
