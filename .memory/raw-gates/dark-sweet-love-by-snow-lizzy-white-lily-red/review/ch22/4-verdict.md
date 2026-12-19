# ch22 · T3 判定表

- 章：Capitolo 20（`ch22 the quietest christmas ever.md`），2,438 词。**8 块 / 9 片段**，`block_target` 4–8（8 在建议内；硬限 2–15）。
- R1：独立子代理只读 `text/ch22_capitolo_20_dicevano_il_natale_pi_tranqu.txt`，列 8 条（`review/ch22/1-suread.json`）；主会话逐条回源锚点。旧 8 块只有主干，R1 的“先进 Ava 房—厨房找酒并说谎—门牌与翻找—百分百确认与一楼食堂—雪中误认垃圾袋—抓腕与两指探颈动脉—Ava 看见口袋／Esme 抽湿纸与纸条后半—Nathan 说被推／一楼学生涌出／逐脸扫视”缺在 `## 精读` 的中文层。修后 **8/8** 有块内证据（见 `3-diff.md`）。
- R2：`bash scripts/chapter.sh "<ch22 md>" --json > review/ch22/2-machine.json` 重生成：`verdict: ok`，blocks 8 / segments 9 / segment_miss 0；`quote_long 0`、`struct_bad 0`、`empty_quote 0`、`keyword_bad 0`、`cjk_low 0`、`template 0`、`keyword_long 0`、`hole 0`、`block_count 0`。
- 块词数：**32 / 37 / 55 / 39 / 44 / 51 / 42 / 40**（全 30–70）；所有引语 ≤100 词。8 块 9 片段未增减，引语、块号、H1、导航和词汇未改；只补中文分析。
- 形态偏离：按原句句末标点计（省略号不另计），句数 **3 / 2 / 3 / 2 / 3 / 2 / 3 / 3**，全部在 1–3 句内；无需新增或改换引语。8 块在 `block_target` 内。
- 形态：H1 `22. Capitolo 20 — Dicevano: il Natale più tranquillo di sempre`；5 项导航；4 子项齐；`原句 1–8` 连续；三档词汇齐、例句逐字来自本章 `text/`；词汇表、导航、H1 未改。

## R4 逐块对应

| 块 | 词 | 中文对应引语（要点） | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 32 | ✓ Esme 跟 Damien 下楼，惊问连 Nathan 和 Ava 也在经历这一切；`Chi può avercela... noi quattro?`；补叙时间为 12 月 24 日 20:00 | 她惊问／他听着 | 通过 |
| 2 | 37 | ✓ 不管背后是谁，都知晓去年圣诞 Ellie 的事与四人的角色；若有人追猎，必与她有关 | Damien 推断／不明报复者 | 通过 |
| 3 | 55 | ✓ 路过厨房，Damien 本能冲入翻柜找酒，神经紧绷，需要麻痹思绪之物，却什么也没找到；补叙先到一楼 Ava 房，`“Qui non c’è”` 后关门，又向 Esme 撒谎说找水瓶 | 他找酒／没说出口的恐惧 | 通过 |
| 4 | 39 | ✓ Nathan 快速翻黄页，按住一页：“属于 inserviente”；红笔划出的词句像四人收到的恐吓纸条；补叙 Ava 判他、Damien 追问 `cento per cento`，Nathan 答 `Sì, sicuro`，说他往一楼 `mensa` 走 | Nathan 出示／Ava 推断／Damien 追问 | 通过 |
| 5 | 44 | ✓ 可怖的响声震墙，东西高处坠落砸地；Damien 看他人发白的脸，确认不是自己的幻觉；补叙门牌和 Nathan／Ava 在翻找、雪地黑影从垃圾袋到腿臂工装的辨认 | 巨响降临／四人惊觉 | 通过 |
| 6 | 51 | ✓ 雪灌进鞋，Damien 冲下入口台阶，一秒认出那张毁容、四肢错位的是 Gavin；补叙 Nathan 按住他手腕，Damien 用两指摸颈动脉无搏动，Ava 替他说“死了” | Damien 认尸／Gavin 已死 | 通过 |
| 7 | 42 | ✓ 这纸写“将来之影”：做过的事不可改、藏久必被找出、最糟只是有人发现真相。补叙 Ava 看见口袋有东西，Esme 抽出湿纸；念过的三句之后还有 `Vi sbagliavate... Ore 23:00, 25 dicembre. Dove il suono del mare...` | 信威胁四人／Esme 朗读 | 通过 |
| 8 | 40 | ✓ Damien 低语“可能是任何人”；他脑中成形：凶手就在校内，必是被雪困住的同学之一。补叙 Nathan 退一步说有人推他，Damien 接“同一追猎者”；一楼学生涌出、他逐张脸扫视 | Damien 收束猜疑／同学被看的对象 | 通过 |

## R5 判定表

| 断言 | 原文证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| `24 dicembre, 20:00` 与 `Un giorno al Natale` 是两行独立日期／时间定位，不是人物台词；Esme 是跟着 Damien 下楼的那位 | :25、:28、:31，块 1 | 成立 | 通过 |
| 旧 1 的 `Chiunque ci sia dietro...` 是 Damien 的推断（`dico` 前的对话归属），不是旁白对“复仇者”的定论；`sa` 指对方知道 Ellie 事件与四人的角色 | :34，块 2 | 成立 | 通过 |
| “先查 Ava 房没人”在块外 :55–61；`«Qui non c’è»` 是 Damien 关门时说的，不是 Ava 的话 | :61，块 3 补叙 | 成立 | 通过 |
| 旧 3 的 `Quando passiamo davanti alle cucine...` 主语是 Damien 与 Esme；`scatto d’istinto`、`bottiglia d’alcol` 是 Damien 找酒，不是 Esme；`bottiglietta d’acqua` 是他向 Esme 的谎言 | :64、:67、:70，块 3 | 成立 | 通过 |
| `Appartiene all’inserviente`、`Guardate qui...` 都是 Nathan 的话；`Deve esserci lui dietro` 是 Ava 的推断；红笔词句只被说成 `simili`，尚未是旁白的定罪 | :124、:127，块 4 | 成立 | 通过 |
| `cento per cento` 是 Damien 问 Nathan 是否完全确定的措辞；`«Sì, sicuro»` 是 Nathan 的回答；`mensa del primo piano` 是 Nathan 说最后见 Gavin 去向的地方 | :139、:142、:148，块 4 | 成立 | 通过 |
| 巨响是 `Un suono orribile`，随后 `Qualcosa precipita dall’alto`；`non è stata una mia allucinazione` 是 Damien 看他人的脸之后确认，不是先有视觉证据 | :157、:160，块 5 | 成立 | 通过 |
| `Gavin Murray – Non entrare` 是门上的牌子；`È la stanza dell’inserviente` 说明那是清洁工房；`spalanco la porta senza... bussare` 的主语是 Damien，推门时 Nathan 与 Ava 已在房内翻找 | :79、:82、:85、:91，块 5 | 成立 | 通过 |
| 出门到中庭时先注意 `un sacco dell’immondizia` 一样的黑暗轮廓；`una gamba, di un braccio e di una giacca da lavoro` 是随后辨认出的细节；`portone d’ingresso` 是正门，不是教室门 | :169、:172，块 5 | 成立 | 通过 |
| `mi blocca il polso` 的主语是 Nathan，受事是 Damien；Nathan 说 `Non toccarlo, Damien, dobbiamo chiamare qualcuno`；抓腕发生在他要翻尸体时 | :202，块 6 | 成立 | 通过 |
| `gli appoggio due dita sulla carotide` 的 `gli` 是 Gavin，施事是 Damien；`non trovo alcun battito` 是他的检查结果；不能说成 Nathan 摸了颈动脉 | :208，块 6 | 成立 | 通过 |
| `«È morto», dice Ava al posto mio, vedendo che non riesco a parlare`：宣布的是 Ava，Damien 因失语说不出口；不是 Nathan 或旁白 | :211，块 6 | 成立 | 通过 |
| `tasca dell’inserviente` 的发现归 Ava（她先说 `C’è… c’è qualcosa che spunta...`）；从 `tasca esterna` 抽出那张 `pezzo di carta ripiegato` 的是 Esme 的 `sue dita` | :256、:259，块 7 | 成立 | 通过 |
| `Vi sbagliavate... prima che il mondo sappia cosa avete fatto. Ore 23:00, 25 dicembre. Dove il suono del mare...` 是同一封信念词的延续；`Ore 23:00, 25 dicembre` 是信给的时间，`Dove...` 仍是未解的地点谜面 | :265，块 7 | 成立 | 通过 |
| `Qualcuno lo ha spinto. Qualcuno lo ha scaraventato giù` 是 Nathan 退了一步后的推断，不是旁白；`la stessa persona che ci sta perseguitando` 是 Damien 的接话推断 | :271、:274，块 8 | 成立 | 通过 |
| `Gli altri studenti del primo piano` 是“一楼的其他学生”，不是“一年级学生”；他们是被声音与喧嚷引到门口；此前图书馆/其他人未目睹下手 | :286，块 8 | 成立 | 通过 |
| `I miei occhi scivolano su ciascuno...` 的主语是 Damien；他逐一扫脸之后才有 `Potrebbe essere stato chiunque`；`L’assassino è in questa scuola` 是他心里的结论，不是已证实的身份 | :292、:295，块 8 | 成立 | 通过 |
| `Gavin ... messo a tacere`／“知道太多”只是 Damien 的推断（`Credo`），本章没有查明凶手或证实灭口动机；`Potrebbe essere stato chiunque` 也仍是 Damien 的猜疑 | :283、:295，块 8 | 成立 | 通过 |
| 修后 `2-machine.json`：verdict ok；blocks 8 / segments 9 / segment_miss 0 / words 2438 / block_target 4–8；无 quote_long、struct_bad、empty_quote、keyword_bad、cjk_low、template、keyword_long、hole、block_count；块词数均 30–70 | `review/ch22/2-machine.json` | 成立 | 通过 |
| 全部 8 块 9 片段逐字回查 `text/`；引语、块号、H1、5 项导航、词汇未改；新增的中文层 inline 原文均见本章 `text/`（`24 dicembre, 20:00`、`Qui non c’è`、`cento per cento`、`Sì, sicuro`、`Gavin Murray – Non entrare`、`due dita sulla carotide`、`Ore 23:00, 25 dicembre` 等），不是新引语 | `review/ch22/2-machine.json`、`3-diff.md` | 成立 | 通过 |

## 已核实为正确（防误修）

1. 旧 1–8 原样保留为 1–8；修的是中文层的覆盖，不是引语。不要为了“更像章节”添引语或把旧 4/5 的字句换掉（8 块已在 `block_target` 4–8 的上限，均 30–70 词）。
2. `24 dicembre, 20:00` 是独立时间行；`Esme mi segue...` 的 `mi` 是 Damien。`Chiunque ci sia dietro...` 是 Damien 的口头推断，不是旁白；`Ellie lo scorso Natale` 指去年圣诞。
3. 旧 3 之前两人已到一楼 Ava 房间门口：`Qui non c’è` 是 Damien 关门时说的；`Quando passiamo davanti alle cucine` 之后才是他冲进厨房。`bottiglietta d’acqua` 是他的谎，`non trovo nulla` 是没找到酒。
4. `Appartiene all’inserviente`、`sfoglia`、`Guardate qui` 都是 Nathan。`Deve esserci lui dietro` 是 Ava 推断不是定罪。`cento per cento` 是 Damien 的追问；`Sì, sicuro` 是 Nathan 回答；`mensa del primo piano` 是一楼食堂。
5. `Un suono orribile...` 是声响，`Qualcosa precipita...` 是随即坠落之物，Damien 先听到再借他人的脸确认不是幻觉。`Gavin Murray – Non entrare` 只是门牌，不能添第三人名。雪景里的 `sacco dell’immondizia` 是误认，`una gamba...` 才是认出。
6. `mi blocca il polso` 的主语是 Nathan，抓的是 Damien 的手腕；`gli appoggio due dita sulla carotide` 是 Damien 把两指放在 Gavin 的颈动脉；`non trovo alcun battito` 是 Damien 的检查；`«È morto»` 由 Ava 说，不是 Nathan 宣布。
7. 旧 7 的引语仅是短信开头 `Queste...` 至 `...verità`；下一句从 `Vi sbagliavate.` 起还有完整内容，已作为 block 7 的 inline 原文补录。`Ore 23:00, 25 dicembre` 是信上时间；`Dove il suono del mare è cullato dal peccato di ciò che avete fatto` 是谜面，原文并未写“海边”。`tasca dell’inserviente` 由 Ava 发现；抽纸并念信是 Esme。
8. `Qualcuno lo ha spinto...` 是 Nathan 的推断；`la stessa persona` 是 Damien 的推断。`del primo piano` 是“一楼”，不是“一年级”；`compagni rimasti bloccati` 与停航暴雪相连。结尾的凶手／灭口动机仍是 Damien 的猜疑，不能升格成旁白事实。
9. `Potrebbe essere stato chiunque` 是 Damien 的低声自语；`L’assassino è in questa scuola.` 是他心里的想法，不是已确认的凶手身份。引语与 Chinese 中所有引用的大小写、重音、标点按 `text/` 逐字保留，`…` 仅是原句跨句的断开，不是省略号造字；已核实 `原句 1–8` 连续、未改词汇、导航与 H1。
