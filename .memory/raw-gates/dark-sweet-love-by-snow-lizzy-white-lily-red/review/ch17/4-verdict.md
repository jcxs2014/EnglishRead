# ch17 · T3 判定表

- 章：Capitolo 15 — Le ombre del Natale presente（`ch17 shadows of christmas present.md`），4,686 词。**15 块 / 69 片段**，`block_target` 9–15（15 在建议内），硬限 2–15。
- R1：独立子代理只读 `text/ch17_capitolo_15_le_ombre_del_natale_presente.txt`，列 8 条（`review/ch17/1-suread.json`）；主会话逐条回源。旧 14 块里 **无一条 R1 事实完整落地**；修后 **8/8**。
- R2：`bash scripts/chapter.sh "<ch17 md>" --json > review/ch17/2-machine.json` 重生成：`verdict: ok`，blocks 15 / segments 69 / segment_miss 0；`quote_long 0`、`struct_bad 0`、`empty_quote 0`、`keyword_bad 0`、`cjk_low 0`、`template 0`、`keyword_long 0`、`hole 0`、`block_count 0`。
- 块词数：**33 / 41 / 32 / 38 / 50 / 39 / 57 / 57 / 66 / 65 / 63 / 44 / 65 / 67 / 59**（全 30–70，最小 32，最大 67）。修前旧 14 块 16 片段，机器也绿，但 R1 不中。
- 形态偏离：按原句句末标点计，**第 2、5、7、8、9、10、11、12、13、14 块超过 3 句**（句数依次 4、8、5、6、5、5、4、4、4、5）；其余第 1 块 2 句，第 3、4、6、15 块各 3 句。原因：本章大量对白和短信把事实切成 5–15 词短句，而 R1 的事实（两条短信、威胁命令、攀爬与断梯、字条规则）要求按原文顺序事实落地；15 块上限下保留 30–70 词与 8 条事实只能接受句数偏离。已在 `3-diff.md` 与本节记实际句数，**不伪造句数**，也不拼接非原句。`chapter.sh` 对这一项不判红。
- 形态：H1、5 项导航、4 子项齐；`原句 1–15` 连续；词汇三档齐，例句逐字来自本章 text；H1/导航/词汇未改。

## R4 逐块对应

| 块 | 词 | 中文对应引语（要点） | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 33 | ✓ 我从没想过那顶兜帽之下是我最好的朋友 Miray；我和 Nathan 都清楚看见她把那张纸条塞进我们家门下 | 她和我目击 | 通过 |
| 2 | 41 | ✓ Ray 声音发颤承认受了威胁，说自己在“我不知道！”之后说“这条消息是昨晚到的”，屏幕是与陌生号码的对话 | Ray 说／Ava 看 | 通过 |
| 3 | 32 | ✓ 短信念出：“我知道你们家做了什么。把书桌上那张纸条拿来，从 Ava Clark 的门下塞进去。你的家人捏在我手里。” | 短信命令 | 通过 |
| 4 | 38 | ✓ 我从她手里夺过手机，读到更早的短信：发自两天前；你父亲收了一位公爵的钱 | Ava 读 | 通过 |
| 5 | 50 | ✓ “你母亲是婊子。……那你呢？你把一切都毁了，Ray。……我知道你给你母亲拍的照片。……今天单独和 Ava 待着。……让 Ava 找到红蝴蝶结。……我指望你，Ray。别让我失望，否则你知道会怎样。” | 勒索者发信 | 通过 |
| 6 | 39 | ✓ “随消息，还有照片……”Ray 喘着气说；她拍的是母亲与公爵在一起的照片；不知道对方如何拿到，若流出去父母就完了 | Ray 说／她拍 | 通过 |
| 7 | 57 | ✓ 午夜前十分钟，我和 Nathan 仍站在 Ellie Wallace 墓前。Nathan 说：“偶有噩梦。每一夜。”他继续：“我仍梦见她的脸。”每夜梦见、醒来汗湿，想着本可以救她。 | 他说／Ava 在场 | 通过 |
| 8 | 57 | ✓ “对不起”，他直视着我；“我们当初该听你的。”我低头，然后踮起脚把唇凑近；双唇轻触令全身像短路；我几乎立刻中断这个吻、害怕地退开 | 他道歉／她吻 | 通过 |
| 9 | 66 | ✓ Nathan 把其中一把椅子放到栏杆下，双脚跳上去、向上伸出手臂；近 1.95 米的身高让他小跳一下够到栏杆末端，双手抓住要往上攀；可疑的吱呀声让我发抖 | 他攀／她怕 | 通过 |
| 10 | 65 | ✓ 他不知怎的到达二层，先跨一条腿、悬在边沿向下看，另一条腿消失在视野外；他从栏杆探身，放下窄小木梯；看起来不靠谱，但我想要上去 | 他上／她看 | 通过 |
| 11 | 63 | ✓ 忽然一级踏板屈服、折断；我以为会摔下去，但一只手攥住我的手腕把我往上拉，足够踩到栏杆下的落脚处；Nathan 帮我翻过栏杆；我手指还在发抖 | 他拉／她上 | 通过 |
| 12 | 44 | ✓ 一根破旧木梁连接二层两处断口；另一端有人；一个低着头、坐在地上、双腿伸着、双手反在身后的身影；“那是 Adam”，我低声说 | 她看／他坐 | 通过 |
| 13 | 65 | ✓ 我拿起纸条读出声：“不是一个人，而是两个人必须走过去，若你们想救自己的现在。两人的重量落在错误的位置，杠杆便会启动；否则一条人命会压在良心。”读完，Nathan 深吸一口气、双脚跳上横梁 | 她读／他跳 | 通过 |
| 14 | 67 | ✓ 他已到对面，转身看我，额头全是汗；他奔向暗处伏地、头死沉前垂的 Adam；Nathan 跪下碰他的肩；几番尝试后挺直背回到梁边；“他伤得很重，但会挺过去”，他安慰我 | 他到／他查 | 通过 |
| 15 | 59 | ✓ 我们搀着 Adam（他一臂搭我肩、一臂绕 Nathan 颈后），我仍有一周前那种感觉；走着走着本能望向墓园；不知是否只是想象，我确信看见 Ellie Wallace 碑前有一个身影 | 她扶／她看 | 通过 |

## R5 判定表

| 断言 | 原文证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 新 1 说亲眼看见；不是只凭 Ray 承认；`sotto la nostra porta` 是我们门下 | :49–:50，块 1 | 成立 | 通过 |
| 新 2 中 Ray 昨晚收到短信、号码陌生；“Sono stata minacciata”是受威胁；“Non lo so!”是对“谁威胁你”的答；“屏幕是陌生号码对话”是叙述 | :127，:130–:137，块 2 | 成立 | 通过 |
| 新 3 是发给 Ray 的命令；`Consegna il biglietto`＝交出纸条，`fallo scivolare`＝让它滑进去；`tua famiglia è nelle mie mani`＝你家人在我手中 | :142–:154，块 3 | 成立 | 通过 |
| 新 4 的 `risale a due giorni fa` 是短信可追溯到两天前；`Tuo padre…duca` 是父亲收公爵的钱，不是父亲给钱 | :205–:216，块 4 | 成立 | 通过 |
| 新 5 中“母亲是婊子”是短信的辱骂；`E tu?` 指 Ray；`Hai rovinato tutto`＝你毁了一切；`sola con Ava oggi`＝今天单独和 Ava；`fiocco rosso`＝红蝴蝶结；`Non deludermi o sai cosa succederà` 是威胁 | :217–:236，块 5 | 成立 | 通过 |
| 新 6 的 `Con il messaggio, c’erano le foto` 是“随信息附有照片”；`che ho scattato a mia madre` 是 Ray 拍的母亲，不是母亲拍公爵；`se saltassero fuori` 是曝光假设；`i miei genitori sarebbero rovinati` 是“我父母就完了” | :238–:243，块 6 | 成立 | 通过 |
| 新 7 说午夜前十分钟在 Ellie Wallace 墓碑前（`lapide` 不是“墓穴”）；`Ho gli incubi. Ogni notte`；`sognare il suo volto`；`mi sveglio sudato`；`avrei potuto salvarla` 是“本可以救她” | :415–:435，块 7 | 成立 | 通过 |
| 新 8 的 `Avremmo dovuto ascoltarti` 是“我们早该听你的”；`in punta di piedi` 是 Ava 踮脚；`avvicino le mie labbra alle sue` 是她凑近；`Interrompo quel bacio` 是她打断；`spaventata` 是害怕，不是讨厌 | :466–:480，块 8 | 成立 | 通过 |
| 新 9 的 `una delle tante sedie` 是其中一把；`sotto alla ringhiera` 是栏杆下面；`Balza sopra con i piedi` 是跳上椅/踏板；`metro e novantacinque` 约 1.95 米；`piccolo salto` 小跳；`cigolio…rabbrividire` 是吱呀声让她发抖 | :661–:676，块 9 | 成立 | 通过 |
| 新 10 的 `piano superiore`＝上一层，`Scavalca prima con una gamba`＝先翻一条腿，`in bilico`＝悬着、摇摇欲坠，`cala`＝放下，`scaletta da appoggio fatta in legno`＝木制靠梯；`Non promette nulla di buono`＝不祥；不是她把梯子放下去 | :670–:686，块 10 | 成立 | 通过 |
| 新 11 的 `un gradino cede, si spezza`＝一级踏板屈服断裂；`una mano mi stringe il polso e riesce a tirarmi su`＝一只手握住我手腕把我拉上；`scavalcare la ringhiera`＝翻过栏杆；`dita tremanti`＝手指发抖；动作施事是 Nathan | :697–:711，块 11 | 成立 | 通过 |
| 新 12 的 `due parti spezzate del piano superiore` 是二层的两处断口；`C’è una persona dall’altra parte` 是另一端有人；`testa china`＝低头；`seduta a terra`＝坐地；`braccia dietro la schiena`＝手在背后；`Quello è Adam` 是 Ava 的低声确认 | :724–:740，块 12 | 成立 | 通过 |
| 新 13 的 `Non uno solo, ma due dovranno attraversare`＝不是一人而是两人必须过；`presente`＝现在（也双关圣诞颂歌“现在之灵”）；`peso di entrambi`＝两人的重量；`leva si attiverà`＝杠杆会启动；`O una morte sulla coscienza avverrà`＝否则良心会背一条人命/死亡，不是已有人死；`balza sulla trave…piedi`＝跳上梁 | :763–:774，:805，块 13 | 成立 | 通过 |
| 新 14 的 `È arrivato dall’altra parte` 是 Nathan 到了对面，不是 Adam 过来；`Corre verso Adam…a peso morto in avanti`＝ Adam 伏地、头死沉前垂；`si inginocchia e gli tocca una spalla`＝跪下碰肩；`Dopo svariati tentativi…raddrizza la schiena`＝试了几次才直起身；`È messo male ma se la caverà`＝“伤得很重但他会活下来”；`mi rassicura` 是安慰“我”（Ava） | :877–:890，块 14 | 成立 | 通过 |
| 新 15 的 `D’istinto`＝凭本能；`guardo verso il cimitero`＝望向墓园；`Non so se…soltanto immaginato`＝不知是不是只是想象；`sono convinta di aver visto una sagoma davanti alla lapide di Ellie Wallace`＝“我确信看见 Ellie Wallace 墓碑前的一个身影”；`sagoma` 不是已确认的人，正文没说是鬼 | :958–:976，块 15 | 成立 | 通过 |
| 原文 :49 与 :154 两处是 `Miray`，其余多数地方是 `Ray`；引语原样保留 `Miray`，中文分析用通行名 Ray，不把两者改成同一拼法的引语 | :49，:154 | 成立 | 通过 |
| 旧稿中仍保留的 旧 2→新 6（文字全块一致）、旧 9 后三句→新 9、旧 5 首句→新 7 首句、旧 11 首句→新 13 末句均逐字；让位的是旧 1/3/4/6/7/8/10/12/13/14 及旧 11 余二句，未伪造其内容 | `3-diff.md` 重组表 | 成立 | 通过 |

## 分组计数

- **逐字**：15/15 块；69/69 片段；MISS 0；`chapter.sh` rc=0；块词数全 30–70，最大 67 词（<100）。R4 15 块全通过。
- **对应**：R1 8/8 修后落地（修前无一条完整）；15 块按原文顺序 15/15；R5 16 项成立；伪造 0；中文引述的内容都有引语支撑（修掉了旧中文“脏钱”等未入引语的说法）。提示型：句数超过 3 的 10 块（2/5/7/8/9/10/11/12/13/14；4/8/5/6/5/5/4/4/4/5 句）；块数 15 在建议 9–15 内；0 阻断。
- **形态**：H1 ✅；导航 5 项 ✅；4 子项齐 ✅；`原句 1–15` 连续；`3-diff.md` 有新旧映射。词汇三档齐、例句逐字取自本章 text；H1、导航、词汇未改。

## 已核实为正确（防误修）

1. 新 1 `sotto quel cappuccio`＝“那顶兜帽下”，`sotto la nostra porta`＝门下/门缝；`infilava` 是“把……塞进”。原句 `Miray` 是原文拼写（本章仅 :49、:154 两处；多数处 `Ray`），不是把朋友换了名字。
2. 新 2 的 `Sono stata minacciata` 是“我受到了威胁”，不是“我威胁了别人”；`ieri notte` 是昨夜；`numero sconosciuto` 是陌生号码。`«Non lo so!», sbotta Ray…` 是她答“不知道”，`sbotta` 脱口而出。
3. 新 3 `So cosa ha fatto la tua famiglia` 是短信对 Ray 说“你家人做了什么”；`Consegna` 命令式；`fallo scivolare` 使它滑进门下。原句里没有“脏钱”一句，删除中文多余的“我也知道他们拿过的那些脏钱”——该句不在本块引语。
4. 新 4 `Le strappo il cellulare dalle mani`＝从 Ray 手里夺手机，`mi`/“我”是 Ava；`risale a due giorni fa`＝追溯到两天前，非“两天后”；`ha accettato soldi da un duca`＝父亲收公爵的钱。
5. 新 5 是勒索短信语气：`Tua madre è una puttana` 不是旁白骂 Ray 母亲；`E tu?` 之后接 `Hai rovinato tutto, Ray`；`So delle foto che hai scattato a tua madre`＝知道你拍的你母亲的照片；`Resta da sola con Ava oggi`＝今天要单独和 Ava 在一起；`Lascia che trovi il fiocco rosso`＝让 Ava 找到红蝴蝶结；`Conto su di te`＝指望你；`Non deludermi…`＝别让我失望。
6. 新 6 `Con il messaggio, c’erano le foto`＝短信附了照片；`Le foto che ho scattato a mia madre insieme al duca`＝我拍的“母亲与公爵”的照片，不是“我母亲拍的”；`respiro mozzato`＝屏息/倒抽气；`se saltassero fuori`＝若曝光；`i miei genitori sarebbero rovinati`＝我父母会完蛋。
7. 新 7 `Ho gli incubi. Ogni notte`＝“我常做噩梦。每夜。”；`Continuo a sognare il suo volto`＝继续梦见她的脸；`mi sveglio sudato`＝出汗醒来；`pensando che avrei potuto salvarla`＝想着我本可以救她。`Dieci minuti prima di mezzanotte` 是午夜前十分钟，不是午夜。
8. 新 8 是 Ava 主动踮脚吻 Nathan；`Avremmo dovuto ascoltarti` 的说话者是 Nathan（前文 mormora lui，直视我）；`Il tocco delicato delle nostre bocche manda in cortocircuito tutto il mio corpo` 不是他的主动；`ritraendomi spaventata` 是她“害怕地退开”，不是她厌恶。
9. 新 9 的 `metro e novantacinque` 是 1.95 米；`Nathan si avvicina… la posiziona…` 他搬椅子；`Balza sopra…protende le braccia` 他踩上去、伸出手；`si aggrappa…prova a sollevarsi` 他抓住、试图攀起；`Un cigolio…mi fa rabbrividire` 是 Ava 发抖，不是她发出声音。
10. 新 10 `raggiungere il piano superiore` 是到达上一层（教堂二层）；`Scavalca…una gamba…in bilico` 他跨腿悬着；`Anche l’altra gamba si solleva e poi sparisce dalla mia vista` 另一条腿也上去了；`cala una misera scaletta…in legno` 他把木梯放下来；`Non promette nulla di buono` 不祥。
11. 新 11 `un gradino cede, si spezza` 踏板断裂；`una mano mi stringe il polso e riesce a tirarmi su` 一只手攥住她的手腕往上拉；`quanto basta per farmi appoggiare i piedi…` 足够让脚搭到下面；`Nathan mi aiuta a scavalcare` 他扶她翻；`dita tremanti` 手指抖。
12. 新 12 `parti spezzate` 是断成两截的部分；`Una figura…testa china…gambe stese…braccia dietro la schiena` 姿势不是“趴在地上”；`Quello è Adam` 是 Ava 小声说，不是旁白定案；旧第 11 块的 `sedia`/`cappella` 描述已让位，但原文气味与场景仍可回查。
13. 新 13 `due dovranno attraversare` 将来义务；`Il peso di entrambi nel posto sbagliato` 两人重量放错位置；`leva si attiverà` 机关；`O una morte sulla coscienza avverrà` 是纸条的威胁/道德后果，不是已发生；`balza sulla trave con entrambi i piedi` 双脚跳上梁。`presente` 双关合法，中文已注。
14. 新 14 `È arrivato dall’altra parte` 的主语是 Nathan（前句在说他）；`si inginocchia` 跪下；`gli tocca una spalla` 碰 Adam 的肩；`Dopo svariati tentativi` 多次尝试；`si caverà`＝他会撑过去/生还；`mi rassicura` 是安慰 Ava。`tono dolce` 已不在本块引语，中文也未再写“温柔地”（已从旧句删去）。
15. 新 15 `D’istinto` 本能地；`sagoma` 只是身影；`sono convinta di aver visto` 是她的确信，不是旁白确认；`davanti alla lapide di Ellie Wallace` 碑前；`Una settimana fa` 是“一周前”，旧两句前置的 `Mentre aiutiamo Adam…` 交代她扶着 Adam。`sagoma` 不是“鬼”，原文未定身份。
16. 保留句逐一对照：新 6 = 旧 2（含 `il respiro mozzato`）；新 9 后三句 = 旧 9（`Con la sua statura…`起）；新 7 首句 = 旧 5 首句（`Dieci minuti…Wallace.`）；新 13 末句 = 旧 11 首句（`Nathan butta fuori…piedi.`）。旧 5 次句 `Non so perché…tormentando` 已让位，新 7 的“Elliott 墓前”有独立原文支撑。
