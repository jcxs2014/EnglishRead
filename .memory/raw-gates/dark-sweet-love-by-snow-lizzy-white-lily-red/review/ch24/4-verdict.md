# ch24 · T3 判定表

- 章：`24. Capitolo 22 — Natale sotto la luna`（`ch24 christmas under the moon.md`）；text `text/ch24_capitolo_22_natale_sotto_la_luna.txt`（583 行 / 4,325 词）。终稿 **15 块 / 55 片段**，`block_target` 8–14（15 比建议上限多 1，硬限 2–15 内，`block_count 0`）。
- R1 素读：独立子代理只读 `text/`，列 8 facts / 10 relationships / 27 numbers（`review/ch24/1-suread.json`）；主会话回源核对 8 事实全部在新块中有原文锚点。旧 13 块缺 R1-2 碑文年份、R1-3 的“一年”与自我判决、R1-4 的死亡时刻与穿雾手、R1-5 学校/汗/内裤细节、R1-6 Aiden 可可、午夜屋顶等、R1-7 父亲旧伤害与原谅、R1-8 的“整夜”一掷（旧 13 已有新歌后半）；终稿以新增/改换 15 块覆盖，见 `3-diff.md` 的 R1→块表。
- R2：`bash scripts/chapter.sh "<ch24 md>" --json > review/ch24/2-machine.json` rc=0，`verdict ok`：blocks 15 / segments 55 / segment_miss 0 / words 4325 / quote_long 0 / struct_bad 0 / empty_quote 0 / keyword_bad 0 / cjk_low 0 / template 0 / keyword_long 0 / hole 0 / block_count 0；块词数 **53 / 39 / 51 / 63 / 37 / 44 / 56 / 58 / 59 / 47 / 65 / 32 / 40 / 34 / 61**（全 30–70、全部引语 ≤100 词）；按原句句末标点计句数 **3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 2 / 2 / 3 / 3 / 3 / 3**，全部 1–3 句。`block_target` 8–14 的超出属形态偏离，已记录。
- R3：初跑全 gate **GATE_RC=1**，文本层唯一 ❌ 是 `⑫ structure.py anchor` 的 `凭空造词 1 处`：关键词 `orlo`、`ultima` 没有按 source 的 `sull’orlo`、`l’ultima` 整串锚定。把关键词改回原句整串，未改引语；重跑 `chapter.sh --json` 与 `gate.sh`，**GATE_RC=0**，全文 `review/2026-12-19-T3-gate-ch24.txt`。此后 H1、导航 5 项、4 子项、`## 本章词汇` 三档未改。
- 门槛：`review/ch24/3-diff.md`、`4-verdict.md` 已写；`review/2026-12-19-复核与修复指令.md` 的 ch24 段仍待写入，之后 commit。未把失败 gate 存成通过版。

## R4 逐块对应

| 块 | 词 | 引语要点（text 行） | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 53 | `24 dicembre, 23:00`；`Un giorno al Natale`；墓园浓雾、鸦鸣、床上纸条命令独自此时来（:46） | Damien 独赴／纸条 | 通过 |
| 2 | 39 | `Dalla coltre bianca` 后三米巨影、黑斗篷、镰刀；他问 `Sei tu lo Spettro del Natale futuro?`（:52、:55） | Damien 见影／幽灵未答 | 通过 |
| 3 | 51 | 两人到墓地中央；他张口看第一碑前失声：`Nathan Monroe … 2009-2028 … In eterno ricordo`；只剩两年（:70–100） | Damien 看碑／Nathan 生卒 | 通过 |
| 4 | 63 | 目光被第二碑吸去：`Damien Monroe … 2009-2027`；`Io… morirò tra un anno?`；早知自己站在 `sull’orlo`（:115–139） | Damien 看己碑／自判 | 通过 |
| 5 | 37 | `L’alcol... un’illusione di salvezza.` 接 `«È l’alcol, vero? … A portarmi via prima ancora di aver vissuto?`（:142、:154） | Damien 归因／酒 | 通过 |
| 6 | 44 | `«Dimmi come fare per cambiare il futuro!`；灵魂如空气抓空；前倾一瞬雾散，强光满眼（:160、:166 一带） | Damien 央求与扑空／幽灵 | 通过 |
| 7 | 56 | 她插呼吸机、数十线缆缠臂；`«Ora del decesso: una e ventisette»`；他的手穿过她如烟（:196、:211、:229） | 医生宣告／Esme；手穿雾 | 通过 |
| 8 | 58 | 他猛坐起大口喘气；被子缠腿、被汗浸湿；只穿 boxer 冲出门找 Esme（:244、:253、:268） | Damien 惊醒／找 Esme | 通过 |
| 9 | 59 | 她知自己答应过留在房内锁上门，却违约；前半夜与 Aiden 热可可、融 marshmallow；Aiden 说 Damien 已上床（:283、:286） | Esme 违约叙事／Aiden | 通过 |
| 10 | 47 | 檐边远望，裹从房带来大羽绒被；`È passata da poco la mezzanotte`；明天最后考验（:289、:292） | Esme 独处／等待 | 通过 |
| 11 | 65 | Damien 裸上身、boxer、薄汗、胸急起落；他拥抱到 Esme 喘不过气；`pensavo fossi morta`（:304、:310、:319） | Damien 冲上／抱住 | 通过 |
| 12 | 32 | `«Il mio cuore ti ha già perdonato, Damien.` 想问真相；`Mi ha detto... ti avrebbe rovinata.` 是父亲威胁（:430、:487） | Esme 原谅／父亲威胁 | 通过 |
| 13 | 40 | `Se mi avesse solo picchiato...`；`Non sarebbe stata certo la prima volta`；`cattiverie... odiassi` 自陈（:466–475、:499） | Damien 承认旧打与狠话 | 通过 |
| 14 | 34 | 她质问 `quattro frasi crudeli` 与 `Mi hai fatta stare malissimo`；`Stavo per dire amore»` 是她说（:502–535） | Esme 回应／几乎说爱 | 通过 |
| 15 | 61 | `Restiamo... tutta la notte`；同眠新歌；`un cielo oscuro` 反爱月亮（:577、:583） | 两人相拥／暗夜恋月 | 通过 |

## R5 判定表

| 断言 | 原文证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 开头是 `24 dicembre, 23:00` 的约时，不是已经到墓园的时刻；`Un giorno al Natale` 也是独立开头句 | :40、:43、:46，块 1 | 成立 | 通过 |
| 幽灵没有答话；`Sei tu lo Spettro del Natale futuro?` 是 Damien 的猜问，后文紧接 `Ci fermiamo` 已是它带路；`alta almeno tre metri`、`fluttua` 是 Damien 的观感 | :52、:55、:70，块 2–3 | 成立 | 通过 |
| 两块碑相邻：Nathan `2009-2028`，Damien `2009-2027`；`Nathan morirà tra soli due anni?` 是 Damien 对其寿命的追问，不是叙述者已定 | :88、:91、:100、:121、:124、:133，块 3–4 | 成立 | 通过 |
| `Io… morirò tra un anno?` 是 Damien 的恐惧；`sull’orlo di un precipizio` 是他早知自己走在崖边，不是已经坠落 | :133、:139，块 4 | 成立 | 通过 |
| 酒是 Damien 的自我归因/自判（`È l’alcol, vero?`），不是旁白证明死亡由酒造成；`un’illusione di salvezza` 是他对酒的判断 | :142、:154，块 5 | 成立 | 通过 |
| `«Dimmi come fare per cambiare il futuro!` 是 Damien 的央求，`Ma lo spirito... d’aria` 是他抓空，`Cado... luce` 是他倒地之势，不是他真死；原文 :160 的 `!` 保留 | :160、:166，块 6 | 成立 | 通过 |
| `«Ora del decesso: una e ventisette»` 是医生说的 1:27 死亡时刻，非 13:27；`Un tubo...` 是 Esme 的呼吸机，`cavi... braccia` 是她的手臂；`Allungo le mani...` 是他的手穿她如 `fumo` | :196、:211、:229，块 7 | 成立 | 通过 |
| 改写后的 `Spalanco gli occhi...` 由 Damien 第一人称：先前是梦，眼前醒在寝室；被子上的汗是他的，`solo un paio di boxer` 是他冲出去找 Esme；`Esme.` 不是被留下的对象 | :244、:253、:268，块 8 | 成立 | 通过 |
| 她没有守约留在房里；`So bene di aver promesso... chiusa a chiave...` 是已违约的自觉；Aiden 陪她喝热可可，`Aiden mi ha detto che si era già messo a letto` 说的是 Damien 已睡，不是 Aiden 睡 | :283、:286，块 9 | 成立 | 通过 |
| `cornicione del tetto` 是学校屋顶檐边，`coperta del piumone` 是她从房间带来的大被；`mezzanotte` 是刚过，与开头 23:00 非同时；翌日 `l’ultima prova` 还没发生 | :289、:292，块 10 | 成立 | 通过 |
| Damien `a torso nudo` / `in boxer` / 汗是 304 行；`ritmi frenetici` 省略号前省略的是比喻，不是断句错；`Prima che possa chiedergli...` 是 Esme 没来得及问；`Pensavo fossi morta` 是 Damien 的怕，“你死”不是事实 | :304、:310、:319，块 11 | 成立 | 通过 |
| `«Il mio cuore ti ha già perdonato, Damien.` 与 `vorrei sentire la verità` 都是 Esme；后句 `Mi ha detto che se non mi fossi allontanato... ti avrebbe rovinata` 的主语是 Damien 父亲，时态是条件而非已发生 | :430、:487，块 12 | 成立 | 通过 |
| `Se mi avesse solo picchiato...` 是 Damien 承认被父亲打过（反事实让步）；`Non sarebbe stata certo la prima volta` 是旧例不止一次；`cattiverie... odiassi` 是他故意说狠话的动机，不是 Esme 的辱骂 | :466–475、:499，块 13 | 成立 | 通过 |
| `quattro frasi crudeli`、`Mi hai fatta stare malissimo` 是 Esme 对 Damien 说；`Stavo per dire amore»` 也是 Esme 的几乎说出的原话；`amore` 不是完整的 `ti amo`，原文没有让她说完 | :502–535，块 14 | 成立 | 通过 |
| `Restiamo... tutta la notte` 是相拥同眠，不是性事；新歌是 Damien 哼；`un cielo oscuro... la amava...` 的 `la` 是该句的月亮，`più di ogni altra cosa` 不指宗教承诺 | :577、:583，块 15 | 成立 | 通过 |
| 15 块词数 53/39/51/63/37/44/56/58/59/47/65/32/40/34/61 全 30–70，句末标点句数 3/3/3/3/3/3/3/3/3/2/2/3/3/3/3，全部 1–3；`chapter.sh --json` verdict ok，blocks 15 / segments 55 / segment_miss 0 / words 4325 / block_target 8–14 | `review/ch24/2-machine.json`、`3-diff.md` | 成立 | 通过 |
| `block_target` 8–14，15 块在硬限 2–15，`block_count` 0，属形态偏离而非阻断；全 15 个块号连续、55 片段逐字，三档词汇/H1/导航未改 | `review/ch24/2-machine.json`、`3-diff.md` | 成立 | 通过 |

## 已核实为正确（防误修）

1. `23:00` 不是抵达殿堂时间；`24 dicembre, 23:00` 本身在 block 1 句首。不要给 `Dove il suono del mare...`（上一章）混进本章，本章是墓园与学校屋顶，无海边。
2. 墓碑年份不可倒置：`Nathan Monroe 2009-2028`、`Damien Monroe 2009-2027`；`2009` 是生年，不是年龄。`Io… morirò tra un anno?` 的省略号为 Damien 的停顿，不是原文漏字。
3. `una e ventisette` 是 `1:27`，不是 `13:27`。死后医院有呼吸机、导线等；`come se fosse fatto di fumo` 是触觉比喻，不是她化成烟。
4. `si era già messo a letto` 的主语是 Damien（Aiden 转述），不是 Aiden；`Aiden` 不是她的男友，他与 Esme 只是坐在公共客厅喝热可可。`cioccolata calda` 与 `marshmallow` 的原文是小写，中文释义不是引文。
5. `ha promesso... chiusa a chiave` 是她自己承认失约：答应 Damien 留锁在房里，不是“锁了门”；她实际去了学校屋顶（`cornicione del tetto della scuola`）。`mezzanotte` 与 block 1 `23:00` 相隔约一小时，不是同一时刻。
6. Damien 只穿 `boxer`；`torso nudo` 是裸上身，不是全裸。`pensavo fossi morta` 是他误以为 Esme 死，不是宣告死亡。`abbraccio` 是拥抱，不是吻。
7. `Il mio cuore ti ha già perdonato` 是 Esme 在听他解释前就已原谅；`Ti ha picchiato?` 的 `Ti` 是 Damien，不是 Esme。`Se mi avesse solo picchiato...` 承认他自己被父打，`non... la prima volta` 指不是首次。
8. `Stavo per dire amore` 是“差点说出爱”，原文 Esme 没说完就被他接话；不能用替换的 `Ti amo` 作逐字引语。新歌的暗夜“爱”的是月亮（`la`），不是 Esme；`Restiamo... tutta la notte` 是拥抱同眠一整夜。
9. 旧 10 的“两个月亮”与旧 3 的“灵魂延伸”不进 15 终稿是块数所限的取舍；原文与中文层未删改叙事，中文层仍可提到 Nathan/Esme 关系。不得把这两个旧块当错引；3-diff 已列让位来源。
10. `review/2026-12-19-T3-gate-ch24.txt` 是**关键词改后** rc0 的版本；早先失败版未保留为通过。`chapter.sh --json` 与 gate 均以改 `sull’orlo di un precipizio` / `l’ultima prova` 后为准。
