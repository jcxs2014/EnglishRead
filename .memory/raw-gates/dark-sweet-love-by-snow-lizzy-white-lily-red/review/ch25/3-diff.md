# ch25 · T3 深审差分

- 章：`25. Capitolo 23 — Il ricordo del Natale passato`（`ch25 memory of christmas past.md`）；text `text/ch25_capitolo_23_il_ricordo_del_natale_passat.txt`（541 行 / 3,859 词）。
- 修前：**12 块 / 15 片段**；旧词数 30 / 30 / 46 / 52 / 57 / 52 / 36 / 33 / 40 / 44 / 36 / 35，旧 1–12 依次是：崖上恨意→Esme 说“巧合”→海浪催眠→吻→灵魂伴侣→门外脚步打断→白大衣红发结→Ellie 说累→雪地血与槲寄生→象牙面具→“她早不信有人救她”→卷发锐眼。旧稿没有把总起时间、去年留校原因、屋顶目击与报警争执、死亡瞬间、威胁细节和结尾呼名连成一条叙事链。
- R1：独立子代理只读 `text/`，得 **8 facts / 10 relationships / 27 numbers**（`review/ch25/1-suread.json`）；全部 8 项可落到新块，另有 `«Ellie?»`（:226）与 `Nemmeno sotto tortura`（:436）两处原句在相应块的读者提示中回引，不挤进三句封顶的引语块。
- 改法：**15 块 / 51 片段**。全部引语是原文逐字子串；` … ` 只标记被省略的原文片段，不添词、不改写。旧 1 的末句保留，前补 `25 dicembre, 22:00` / `Ci eravamo giurati...` / `Eppure...`；旧 3、7、8、10、12 保留骨架，旧 2、4、5、6、9、11 让位。新 2、4、7、8、9、12、13、14 直接按 R1 的“去年—目击—死亡—报警—威胁—悔意—沉默”重排。
- 总览版式未改：H1、5 项导航、4 子项、`## 本章词汇` 三档；只重写 `## 精读` 的引语和 4 个子项文字。

## 旧 → 新

| 旧 | 新 | 处理 |
|---|---|---|
| 1 | 1 末 | 原末句保留；前补 `25 dicembre, 22:00`、`Ci eravamo giurati...`、`Eppure,... un anno fa` |
| 2 | — | Esme 的“巧合？”退场；新 2 换了去年圣诞四人留校的交代 |
| 3 | 3 | 海浪催眠整段保留（三句分列，词数 46→48） |
| 4 | — | 吻段退场；新 4 是 Ava 报屋顶有人、四人冲上楼梯 |
| 5 | — | “灵魂伴侣”退场；留给 R1 的实际目击与威胁 |
| 6 | — | 门外脚步／推门转入新 4 的“Ava spinge la porta...”；旧 6 的吻中断不另占块 |
| 7 | 5 | 白大衣、红发结两句保留；加 `Ma io non la riconosco...` 支撑“Damien 不认识她” |
| 8 | 6 | Ellie 的“我累了…只想不再有感觉”整段保留 |
| 9 | — | 雪地血与槲寄生退场；新 7 用 `Un secondo prima / Un secondo dopo` 写坠落断点 |
| 10 | 10 | 象牙面具两句保留；加 `«Tu perderai la borsa di studio.` 的威胁开端 |
| 11 | — | “她的眼里早无希冀”退场；由新 12–14 的三人认错与沉默承担回顾 |
| 12 | 15 | 卷发与锐利眼睛一句保留；前加 `È un uomo...` 与 `«Adam?»` |

## R1 → 新块内证据

| R1 | 新块 | text 行 | 引语要点 |
|---|---:|---|---|
| 1 时间地点＋旧誓 | 1 | 31、37、46 | `25 dicembre, 22:00`、四人曾发誓不来、`un anno fa`、恨这崖 |
| 2 去年四人留校 | 2 | 43 | 四人都留在学校；两家因丑闻不能回家；Ava 被记者逼留；Esme 主动陪 Damien |
| 3 花园见屋顶有人 | 4 | 175、187 | `Eravamo in giardino e abbiamo visto qualcuno sul tetto`；两秒内抓起外套冲楼梯 |
| 4 白大衣、红发结、Ellie 说累并坠落 | 5、6、7 | 199、226、238、274、307、310 | 檐边剪影、白大衣红结、`non la riconosco`；`«Ellie?»` 在读者提示；`Sono stanca...`；`Un secondo dopo...` |
| 5 报警／救护与“已死” | 8 | 331、334、346 | `Dobbiamo chiamare la polizia, un’ambulanza!`；`Non vedi che è già morta?`；`La mia famiglia...` |
| 6 Nathan 威胁与“无证人” | 9 | 346 | `Se la stampa scopre questa storia, siamo finiti.`；`Non c’è un solo testimone...`；`E se la polizia pensasse che siamo stati noi?` |
| 7 Esme 威胁奖学金、Damien 关门 | 10、11 | 361、376、421、430、436 | 象牙面具；`Tu perderai la borsa di studio.`；`Faccio un passo... chiudere la porta`；`Non diremo la verità`；`Nessuno di noi la dirà.`＋提示中的 `Nemmeno sotto tortura` |
| 8 认错、问报警、Adam | 12、13、14、15 | 490、496、502、505、508、517、538、541 | `avevi ragione`／`dovuto dire tutto alla polizia`／`più grande errore`；`Nessuno risponde.`；卷发、尖眼、`«Adam?»` |

## 防误读

1. 开头的 `25 dicembre, 22:00` 是此夜；`Il Natale scorso` 才切回一年前。旧誓 `Ci eravamo giurati...` 是回忆里说的，不是此刻新立誓。`Eppure... un anno fa` 的“一年前”就是 Ellie 坠楼那夜。
2. 四人去年都在学校：Damien/Nathan 两家被报章围攻，Ava 当时住 Nathan 家、为躲记者也被迫留，Esme 是**自己选择**留下陪 Damien。原文 `accusando i nostri padri di aver corrotto mezza politica e la stampa assediava i cancelli` 被本块省略，不能写成“四个父亲都被控贪腐”。
3. “Eravamo in giardino...” 是 Ava 的话，指她和 Nathan 在花园；不是四人一起目击。`tetto` 是学校屋顶，不是开头 `scogliera` 的崖。`Nel giro di due secondi...` 的两人是 Damien 与 Esme。
4. `Una sagoma...` 与 `Indossa...` 是屋檐上的白大衣女孩；`Ma io non la riconosco` 是第一人称 Damien。原文 :226 的 `«Ellie?»` 由 Esme 低声叫出，读者提示回引该句；Damien 至此仍不认识她。`Il cappotto bianco` 不是已落地的尸体。
5. `Un secondo prima è lì...` 省了主语，指 Ellie；`un secondo dopo il suo corpo non c’è più` 是 Damien 看坪前失去踪影，不是“尸体在雪里消失”。`Esme urla` 是尖叫，不是说话；真正落地后的白衣与血是上一版旧 9 的内容，终稿未再引。
6. `«Dobbiamo chiamare la polizia, un’ambulanza!` 是 Ava；`Non vedi che è già morta?` 是 Nathan 的回答。`La mia famiglia e quella di Damien... scandalo` 是 Nathan 的辩解，不是旁白替他家定罪。
7. `Se la stampa... siamo finiti`、`Non c’è un solo testimone...`、`E se la polizia pensasse...` 都是 Nathan 的威胁／假设；`l’abbiamo spinta` 里“推”是 Nathan 说警察可能相信的罪名，不是既成事实。`Non diremo la verità`、`Nessuno di noi la dirà`、`Nemmeno sotto tortura` 是 Damien 的话；`mio cugino` 是 Nathan。
8. `una maschera d’avorio` 是情绪的比喻，不是实体面具；说 `«Tu perderai la borsa di studio.` 的是 Esme。Damien `Faccio un passo` 而 `indico a mio cugino` 关门，不是 Nathan 上前；`Non diremo...` 与 `Nessuno...` 之间省了 `Guardo prima Ava, poi Esme e infine mio cugino.`，直接接着说不改说话人。
9. 认错顺序：`avevi ragione` 是 Esme 先对 Ava；`Avremmo dovuto dire tutto alla polizia` 也是她；`Mi costa... ma avevi ragione tu fin dal primo momento` 是 Damien。`Non per noi quattro, ma per Ellie` 是 Esme；`Abbiamo pensato solo a salvarci la pelle` 是 Damien 自陈；`più grande errore` 是 Nathan。
10. `«Quindi andiamo dalla polizia dopo tutto questo?»` 是 Ava 的问句；`Nessuno risponde.` 不是“有人拒绝”，是无人回答，也不是他们已经去报警。`dopo tutto questo` 指刚才那串认错。
11. 结尾 `È un uomo...` / `Una chioma...` 的“我”和“我们”仍是 Damien 的视角；`«Adam?»` 是 Ava 的惊问，原文只给名字+问号，不能写成已经确认身份。 `cappuccio della felpa` 是兜帽，不是 `cappuccio` 的帽子。紧邻上文的“从岩洞出来、手里矩形包裹”未收入本块，但读者提示保留了指向。
12. 旧 4 吻、旧 5 灵魂伴侣、旧 9 雪地血衣是块数上限下的取舍，原文未删、未改词。`5` 的 `io non la riconosco` 还需要 `«Ellie?»`（读者提示 :226）才能读出“Esme 认出、Damien 不认出”的落差，不要反过来说 Damien 先认出。

## 门禁

- `bash scripts/chapter.sh "<ch25 md>"` **rc=0**：15 块 / 51 片段 / 查无 0；本章 3,859 词，`block_target` 7–12、硬限 2–15；全部引语 ≤100 词。
- `bash scripts/chapter.sh "<ch25 md>" --json > review/ch25/2-machine.json`：verdict **ok**；counts = blocks 15 / segments 51 / segment_miss 0 / quote_long 0 / struct_bad 0 / empty_quote 0 / keyword_bad 0 / cjk_low 0 / template 0 / keyword_long 0 / hole 0 / block_count 0。
- 终稿每块词数 **65 / 69 / 48 / 49 / 55 / 35 / 31 / 31 / 31 / 52 / 30 / 31 / 31 / 36 / 58**，全部 30–70；按原句句末标点计 **3 / 2 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3**，全部 1–3 句（省略号不另计）。15 块比建议的 7–12 多 3、仍在硬限 2–15，`block_count` 0：**形态偏离，记录**。

**块序更正**：机器序查发现原 12（`In merito...`，text :490）被放在原 14（`Rimaniamo...`，text :487）之前。已按源文重排并逐块重编号为：**12 = `Rimaniamo...`＋`Quindi andiamo dalla polizia...`＋`Nessuno risponde.`；13 = `«In merito...` 的认错段；14 = `Non per noi quattro...`＋`Abbiamo pensato...`＋`Coprire tutto...`；15 不变**。引语与四子项整块移动，未改字；本文件与 `4-verdict.md` 的词数、逐块表已按新编号更新。

## 门禁修复

- 初跑 `bash scripts/gate.sh "<书目录>"` **GATE_RC=1**：文本层 ❌ 2 条。① ⑱ `structure.py keywords`：原句 15 关键词 `Ava` 已因删句不在本块引语内 → 关键词行 `/ Ava` 改为 `/ battito di ciglia`。② ⑫ `structure.py anchor` 凭空造词：`ambulanza` 因原文写 `un’ambulanza`、全书词表查无裸词 → 关键词 `ambulanza` 改为 `un’ambulanza`。两次只改关键词行，未改引语/正文。
- 重跑 `bash scripts/chapter.sh "<ch25 md>" --json > review/ch25/2-machine.json` **JSON_RC=0**；重跑 `bash scripts/gate.sh "<书目录>"` **GATE_RC=0**（0 条阻断型），全文存 `review/2026-12-19-T3-gate-ch25.txt`。2-machine 仍是 blocks 15 / segments 51 / words 3859 / segment_miss 0 / quote_long 0 / struct_bad 0 / empty_quote 0 / keyword_bad 0 / cjk_low 0 / template 0 / keyword_long 0 / hole 0 / block_count 0，verdict ok。
