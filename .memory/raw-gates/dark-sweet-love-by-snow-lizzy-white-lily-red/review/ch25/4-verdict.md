# ch25 · T3 判定表

- 章：`25. Capitolo 23 — Il ricordo del Natale passato`（`ch25 memory of christmas past.md`）；text `text/ch25_capitolo_23_il_ricordo_del_natale_passat.txt`（541 行 / 3,859 词）。终稿 **15 块 / 51 片段**。
- R1 素读：独立子代理只读 `text/`，得 **8 facts / 10 relationships / 27 numbers**（`review/ch25/1-suread.json`）。主会话回源把 8 条落到新块：1→块 1，2→块 2，3→块 4，4→块 5、6、7，5→块 8，6→块 9，7→块 10、11，8→块 12–15；`«Ellie?»`（:226）和 `Nemmeno sotto tortura`（:436）在块 5、11 的读者提示中有逐字回引，不另占块。旧 12 块缺总起时间、去年留校原因、屋顶目击、坠落断点、报警争执、威胁链和结尾呼名；终稿已补。详见 `3-diff.md`。
- R2/R3 机器值：`bash scripts/chapter.sh "<ch25 md>" --json > review/ch25/2-machine.json` 的 `verdict` 为 **ok**；blocks 15 / segments 51 / segment_miss 0 / quote_long 0 / struct_bad 0 / empty_quote 0 / keyword_bad 0 / cjk_low 0 / template 0 / keyword_long 0 / hole 0 / block_count 0 / words 3859 / block_target [7,12]。纯文本跑 `chapter.sh` **rc=0**：15 块 / 51 片段 / 查无 0；全部引语 ≤100 词。H1、导航 5 项、4 子项、`## 本章词汇` 三档未改。
- 形态：15 块比建议 7–12 多 3，硬限 2–15 内故 `block_count 0`，记录为形态偏离。每块词数 **65 / 69 / 48 / 49 / 55 / 35 / 31 / 31 / 31 / 52 / 30 / 31 / 36 / 31 / 58** 全部 30–70；句子单位 **3 / 2 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3**，全 1–3 句（按原句句末标点计，省略号不另计）。修正过程中两次删到低于 30 词，补回原文整句后重跑，上面是最终值。
- 门禁：整书 `bash scripts/gate.sh "<书目录>"` 初跑 **GATE_RC=1**（文本层 ❌ 2：ch25 原句15 关键词 `Ava` 删句后不在引语内；`ambulanza` 因原文是 `un’ambulanza` 锚不到）；改关键词 `Ava`→`battito di ciglia`、`ambulanza`→`un’ambulanza`（未改引语）后，重跑 `chapter.sh --json` rc=0 与 gate **GATE_RC=0**，全文 `review/2026-12-19-T3-gate-ch25.txt`。`3-diff.md`、`4-verdict.md` 已写，`review/2026-12-19-复核与修复指令.md` 的 ch25 段已追加。

## R4 逐块对应

| 块 | 词 | 引语要点（text 行） | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 65 | `25 dicembre, 22:00`；发誓不再上崖、却又站在崖前、恨与肌肉（:31、:37、:46） | 四人＋Damien | 通过 |
| 2 | 69 | `Il Natale scorso eravamo rimasti qui a scuola tutti e quattro`；两家受报章污蔑；Ava 躲记者、Esme 主动相陪（:43） | 四人／去年 | 通过 |
| 3 | 48 | 海浪节律催眠、思绪滑回那一夜、若能愿抹去（:64） | Damien | 通过 |
| 4 | 49 | Ava 推门；`Eravamo in giardino e abbiamo visto qualcuno sul tetto`；抓外套冲上楼梯（:175、:187） | Ava/Nathan 目击；四人上楼 | 通过 |
| 5 | 55 | 檐边白大衣、红发结剪影；`Ma io non la riconosco`；提示回引 Esme 的 `«Ellie?»`（:199、:226、:238） | Damien 不认识；Esme 认出 | 通过 |
| 6 | 35 | `Non c’è niente da sistemare`；与 Esme 对视却低头；`Sono stanca... smettere di sentire`（:274） | Ellie 对 Esme | 通过 |
| 7 | 31 | `Un secondo prima` ／ `Un secondo dopo` 身体不在；`Esme urla` 凄厉（:307、:310） | Ellie 坠／Esme 尖叫 | 通过 |
| 8 | 31 | `Dobbiamo chiamare la polizia, un’ambulanza!`；`Non vedi che è già morta?`；两家陷丑闻（:331、:334、:346） | Ava 要救／Nathan 阻 | 通过 |
| 9 | 31 | `Se la stampa... siamo finiti`；`Non c’è un solo testimone...`；警察会认为是我们？（:346） | Nathan 威胁 | 通过 |
| 10 | 52 | 情绪关进盒子、`maschera d’avorio`；`«Tu perderai la borsa di studio.`（:361、:376） | Esme 武装／威胁 | 通过 |
| 11 | 30 | Damien 示意表弟关门；`Non diremo la verità`；`Nessuno di noi la dirà.`；提示回引 `Nemmeno sotto tortura`（:421、:430、:436） | Damien／Nathan 关门 | 通过 |
| 12 | 31 | `avevi ragione`、`Avremmo dovuto dire tutto alla polizia`（Esme）；`Mi costa... ma avevi ragione...`（Damien，:490、:496） | Esme、Damien 认错 | 通过 |
| 13 | 36 | `Non per noi quattro, ma per Ellie`；`Abbiamo pensato solo a salvarci la pelle`；`Coprire tutto... più grande errore`（:490、:496、:502） | Esme／Damien／Nathan | 通过 |
| 14 | 31 | 静默听浪、Esme 向 Ava 探身；Ava 问真正去报警吗；`Nessuno risponde.`（:505、:508） | Ava 问／四人沉默 | 通过 |
| 15 | 58 | 中等身材、深外套兜帽；浓密卷发下尖锐不可解的眼睛；`«Adam?»`（:517、:538、:541） | Damien 看／Ava 呼名 | 通过 |

## R5 判定

| 断言 | 原文证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 开头 `25 dicembre, 22:00` 是此夜；“去年圣诞”用 `Il Natale scorso` 才开始闪回；`Ci eravamo giurati...` 是去年那夜发誓 | :31、:37、:43，块 1–2 | 成立 | 通过 |
| 四人都留校：Damien 与 Nathan 两家因丑闻不能回家；Ava 当时住 Nathan 家、为躲记者被迫留下；Esme 是自己选择陪 Damien | :43，块 2 | 成立 | 通过 |
| `Eravamo in giardino...` 是 Ava 的话，只指她和 Nathan；`tetto` 是学校屋顶；`Nel giro di due secondi...` 是 Damien 与 Esme 抓起外套跟去 | :175、:187，块 4 | 成立 | 通过 |
| 屋檐上白衣红结的女孩由 Esme 在 :226 叫 `«Ellie?»`；Damien 的 `Ma io non la riconosco` 是 :238，不是“大家都认不出”；这句 `«Ellie?»` 只在块 5 的读者提示，并不是块 5 的引语片段 | :199、:226、:238，块 5 | 成立 | 通过 |
| `Un secondo prima è lì di fronte a noi` 的主语是 Ellie；“身体不在”是 Damien 看檐前失去踪影，不是已经写雪地尸体；`Esme urla` 是尖叫 | :307、:310，块 7 | 成立 | 通过 |
| `Dobbiamo chiamare la polizia, un’ambulanza!` 是 Ava；`Non vedi che è già morta?` 是 Nathan；`La mia famiglia e quella di Damien...` 是 Nathan 的辩解，不是旁白定罪 | :331、:334、:346，块 8 | 成立 | 通过 |
| `Se la stampa... siamo finiti`、`Non c’è un solo testimone...`、`E se la polizia pensasse che siamo stati noi?` 都是 Nathan 的威胁／假设；`l’abbiamo spinta` 是指控的可能，不是既成事实 | :346，块 9 | 成立 | 通过 |
| 象牙面具是情绪比喻；`«Tu perderai la borsa di studio.` 是 Esme；`Faccio un passo` 的是 Damien，关门的是 `mio cugino` Nathan；`Non diremo la verità`、`Nessuno di noi la dirà`、`Nemmeno sotto tortura` 都是 Damien 的话 | :361、:376、:421、:430、:436，块 10–11 | 成立 | 通过 |
| `avevi ragione` 与 `Avremmo dovuto dire tutto alla polizia` 是 Esme 的认错；`Mi costa un casino... ma avevi ragione tu...` 是 Damien；`Non per noi quattro, ma per Ellie` 是 Esme | :490、:496、:502，块 12–13 | 成立 | 通过 |
| `Abbiamo pensato solo a salvarci la pelle` 是 Damien 自陈（不是旁白）；`coprire tutto` 是掩盖全事；`più grande errore` 是 Nathan 说 | :496、:502，块 13 | 成立 | 通过 |
| `Quindi andiamo dalla polizia dopo tutto questo?` 是 Ava 问；`Nessuno risponde.` 是字面无人在答，不是已经报警，也不是“众人答不去” | :505、:508，块 14 | 成立 | 通过 |
| 末尾的 `È un uomo...` / `Una chioma...` 是 Damien 视角；`«Adam?»` 是 Ava 的疑问，不是叙述者确认 Adam 身份；`cappuccio della felpa` 是兜帽 | :517、:538、:541，块 15 | 成立 | 通过 |
| 15 块词数 65/69/48/49/55/35/31/31/31/52/30/31/36/31/58 全 30–70；句末单位 3/2/3/3/3/3/3/3/3/3/3/3/3/3/3 全 1–3；`chapter.sh --json` 统计 blocks 15 / segments 51 / segment_miss 0 / words 3859 / block_target 7–12 | `review/ch25/2-machine.json` | 成立 | 通过 |
| 15 块超过 `block_target` 7–12 三个、但硬限 2–15 内，`block_count 0`；系 R1 八条与每块 1–3 句的取舍，记录形态偏离 | `review/ch25/2-machine.json`、`3-diff.md` | 成立 | 通过 |
| 关键细节 `«Ellie?»`(:226) 与 `Nemmeno sotto tortura`(:436) 未进引语块，只在块 5、11 的读者提示逐字出现；提示是分析层原文引语，仍可由 `chapter.sh` 逐字核对，不得把它们说成块 5、11 的引语片段 | `3-diff.md`、块 5/11 读者提示 | 成立（需注意） | 通过 |

## 已核实为正确（防误修）

1. `25 dicembre, 22:00` 后 `Ci eravamo giurati...` 是回忆中的发誓，不是此刻刚发誓；“`Eppure... un anno fa`”也指那夜。`Il Natale scorso` 才切回去年。别把两个圣诞混成一时。
2. 去年四人都留校的分配要分清：Damien/Nathan 的“不能回家”是报章把丑闻泼向两家；Ava 住 Nathan 家、为躲记者留下；Esme 是自愿陪 Damien。不要写成“父亲们贪腐被定罪”。
3. `tetto` 是学校屋顶，不是 `scogliera` 悬崖。Ava 的 `Eravamo` 只包括她和 Nathan；抓外套追上去的是 Damien 和 Esme。
4. `«Ellie?»` 是 Esme 说的；`Ma io non la riconosco` 是 Damien 说的。白大衣、红发结是 Ellie，但此时 Damien 尚未认出。`«Ellie?»` 在读者提示，不在引语块。
5. `Un secondo prima` 省主语指 Ellie；`non c’è più` 不是“没有尸体”。旧 9 的雪地血和槲寄生已让位，但不能据此说原文没有这场面。
6. 叫救护车/警察的是 Ava，回“她已经死了”的是 Nathan。`Dobbiamo...` 是引语块内句，`Non vedi...` 的问号指 Nathan 的反问。
7. `Non c’è un solo testimone` 是 Nathan 的说法；`l’abbiamo spinta` 是“他担心警察会信”的假设指控，不是事实；不要写成旁白。
8. `maschera d’avorio` 是比喻。`Tu perderai la borsa di studio.` 是 Esme。Damien 示意 `mio cugino` Nathan 关门，不是 Damien 自己去关门；`Non diremo` / `Nessuno...` / `Nemmeno sotto tortura` 都是 Damien 的话，`sotto tortura` 是夸张。
9. 认错时 `avevi ragione` 是 Esme；`Mi costa...` 是 Damien。`Non per noi quattro, ma per Ellie` 是 Esme，`Abbiamo pensato solo a salvarci la pelle` 是 Damien 自陈，`più grande errore` 是 Nathan。
10. `Nessuno risponde.` 不是“大家都说不去”；没有人回答，所以不算明确拒绝。`dopo tutto questo` 指刚才三人一连串认错之后的此刻。
11. 结尾是 Ava 喊 `«Adam?»` 的问号，不能改成确认句 `È Adam`。`Una chioma...` 的主语是眼前的男人；`cappuccio della felpa` 是卫衣兜帽。原文前两行的“从岩洞出来、手里矩形包裹”没有进本块引语。
12. 词组 `io non la riconosco` 与 `«Ellie?»` 有说话人差；上一版旧 11 的“Ellie 早不信有人救她”已让位，不能把三句之外的旧块内容当成本版引语。
13. 词数改后为 65/69/48/49/55/35/31/31/31/52/30/31/36/31/58（全 30–70）；句末单位 3/2/3/3/3/3/3/3/3/3/3/3/3/3/3（全 1–3）。曾删到 <30 的块 9、11、14 已补回原文整句或整理，最终以 `2-machine.json` 为准。
14. `block_target` 7–12 是建议，15 块仍在 2–15 硬限内；`block_count 0`。这是本书后段普遍 15 块的形态，已记偏离而不伪称建议内。
15. 引语块 11 结尾停在 `Nessuno di noi la dirà.`，没有闭合的 `»` 是因为下一句 `Nemmeno sotto tortura».` 在原文才收引号，本版略去该句、在读者提示回引它；不得把 `»` 补进引语块充当原文。
16. 旧 4 吻、旧 5 灵魂伴侣、旧 9 雪地血衣不在了：这是块数上限下的取舍，不是说原文没写。所有新增/替换引语皆逐字，` … ` 只标省略，没有译文改词。
