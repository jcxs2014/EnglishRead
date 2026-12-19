# ch11 · R3 对账

- 章：Capitolo 9 — La voce del Natale passato（`ch11 voice of christmas past.md`），5,291 词，原 10 块→**15 块**。
- R1：独立子代理只读 `text/ch11_capitolo_9_la_voce_del_natale_passato.txt`，8 条；主会话复验 8/8 锚点均能 `text[start:end] == anchor`。

| R1 事实 | md 对应 | 修前状况 | 修后 |
|---|---|---|---|
| 1 Ava 花数小时劝 Nathan 相信去槲寄生处是好主意 | 原句 1（新 1，:70） | 开篇直接从「Ava 避开我的目光」开始，前半整段空缺；读者看不出她来劝了多久、他说的是不是反话 | 新 1 引 `A quanto pare noi. Ava ha insistito per ore per convincermi che andare lì fosse davvero una buona idea. … Eppure, mi rendo anche conto che non possiamo ignorare quello che ci sta succedendo.`；中译、关键词（A quanto pare noi / ha insistito per ore / non possiamo ignorare）与 why 均对标。 |
| 2 树旁雪覆盖的根间有旧纸盒，外系红丝绒缎带 | 新 7（旧 5，:523） | 原块后半部分已有，缺「树旁/雪根间/红丝绒」的完整空间关系 | 已补全为 `Un oggetto giace a terra, di fianco a un albero. Tra le radici coperte di neve, c’è una scatola di cartone… nastro rosso di velluto`；关键词 giace / scatola di cartone / velluto。 |
| 3 内森用力按键打开录音机仓门，仓内找到皱脏纸片；上写 `Cercate… esumatelo` 三句 | 新 8（:583） | 整幕缺（原 5 只到纸盒外观，直接跳纪念碑） | 新增 N3：`Pigio sul tasto… sonoro click… pezzo di carta, spiegazzato e sporco`；纸片 `Cercate le ombre delle cose che sono state. … Cercate, e se sono quelle che sono, domandatevi di chi è la colpa. … Cercate dove giace l’ombra del vostro passato ed esumatelo.` |
| 4 两人到失踪一年的 Ellie Wallace 墓碑前；遗体从未找到，父母和学校立纪念墓碑 | 新 9（旧 6，:709） | 墓碑／一年／父母校方都有；译文把 `in teoria` 意译成「通常来说」，弱化了原词 | 保留原引语，修正中译为「所以**理论上**，根本不可能宣告她死亡」；关键词 `in teoria` |
| 5 内森打开木盒盖，里面两盘磁带；透明仓门贴白色不干胶标签，写 Ava 与 Nathan | 新 10（:790） | 缺整条（没有磁带数量、标签和名字） | 新增 N4：`Alzo il coperchio… due cassette… sportello trasparente… etichette adesive bianche… Ava e Nathan.`；中译/关键词独立成块。 |
| 6 第一盘末尾 Ellie 警告「你们会得到应得；你 Nathan Monroe…」 | 新 12（旧 7，:889） | 只有她控诉家庭的段落，缺 `Prima o poi… Nathan Monroe` 的收尾；读者看不到从「loro」收成单数点名 | 追加 `… «Prima o poi, avrete ciò che vi meritate. Tu avrai ciò che ti meriti, Nathan Monroe»`；关键词加 `Prima o poi / Nathan Monroe`；why 解释 you 复数→单数、姓＋名。 |
| 7 内森回想 Ellie 差点溺死的夜里，承认自己只是站着看、没动一根手指 | 新 13（旧 8，:890） | 旧块承认的是别的、缺 `sono rimasto fermo` 与 `Non ho mosso un dito`，中文也没把「站在旁边看」说实 | 改为完整引 `Gli altri avevano portato Ellie in riva al mare, contro la sua volontà. … Per poco non l’hanno lasciata affogare quella notte. … Ma io… sono rimasto fermo, a guardare. … Non ho mosso un dito per impedire il tutto.`；中译、why 明确「其他人才是施事，Nathan 只是站着看没动」。 |
| 8 第二盘里 Ellie 直接问 Ava Clark `Perché sei rimasta ferma a guardare…` | 新 14（旧 9，:982） | 旧块只到第三人称的「她为什么照做」，缺最后一句直接叫 `Ava Clark` | 追加 `… «Perché sei rimasta ferma a guardare, Ava Clark?»`；关键词加 `Ava Clark`；why 讲第三人称 lei→直呼其名；中译把误写的「**三楼**的学生都知道」改回「**一楼**的学生都知道」（原文 `primo piano`）。 |

## 其他修复

- **Gavin 盘问（新 4，:367）**：原块只有他盯着看的一笔，缺整段对白。新增 N2：`«Tu non dovresti essere al terzo piano?»`、`«Le regole valgono sempre, Monroe»`、`Per questa volta, lascerò stare`；中译说明是 Gavin 在盘问 Nathan（不是 Ava 被问楼层），关键词 `terzo piano / Le regole valgono sempre / Per questa volta`。
- **第一盘录音的日期与开头（新 11，:850）**：原块直接从「我受够了」开始，缺 `Primo novembre. È l’una di notte.` 与「今天差点溺死」；新增 N5：日期口吻、`Non riesco a dormire`、`Sono quasi affogata oggi`、16 岁 / 穷。引语保留原文的标点，不在 `Mi domando` 前补 `«`（修前多补引号曾使 `chapter.sh` 报 `原句11` 查无 1，已改）。这里「今天」是录音里的 11 月 1 日，不能读成案发前夜。
- **纸盒与标本式贺词（旧 3、旧 2）**：保留，未改内容；将前章留下的 `Ava` 名字在一楼（primo piano）与 Nathan 的三楼（terzo piano）区分开写。
- **导航**：五项的「Gavin 盘问 → 旧录音机＋纸 → Ellie 碑前挖出两盘磁带 → 录音逐一追问沉默」与修后正文一致，无残留矛盾。

## 新号与旧号

原 10 块→15 块：

- 新 1（N1，:70，34 词）、新 4（N2，:367，33 词）、新 8（N3，:583，64 词）、新 10（N4，:790，33 词）、新 11（N5，:850，53 词）为**新增**。
- 其余：新 2=旧 1（:226，37 词，未动）；新 3=旧 2（:319，42 词，未动）；新 5=旧 3（:385，40 词，未动）；新 6=旧 4（:496，38 词，未动）；新 7=旧 5（:523，39 词，未动）；新 9=旧 6（:709，47 词，仅改中译 in teoria）；新 12=旧 7（:889，56 词，追加警告）；新 13=旧 8（:890，40 词，改写为承认站着看）；新 14=旧 9（:982，55 词，追加 Ava Clark／改 primo piano）；新 15=旧 10（:991，31 词，未动）。编号 1–15 连续，全部保持原文顺序。

## 编造检查

- 未把 `Gavin 的盘问`写成他认识 Ava、或把 `terzo piano` 当作 Ava 的楼层；文本明确问的是 Nathan `Tu non dovresti essere al terzo piano?`，同学们所处的是一楼。
- `in teoria` 是原文词，译文改为「理论上」；`un’ora fa`（头浸水一小时前）与 `Primo novembre`（11 月 1 日凌晨 1 点）按原文的录音时间，不挪到 12 月。
- 第一盘警告由 Ellie 的录音说出；不是 Nathan 或 Ava 的自述。
- 溺海夜的施事者明确是 `Gli altri`（其他人），Nathan 的 `Ma io… sono rimasto fermo` 是承认旁观；没有把他说成动手者，也没有写成他跳下去救。
- 磁带标签名字是 `Ava e Nathan`（不是 Ava Nathan、Nathan Avo）；「两盘磁带」一致。`Cercate...` 三句为纸片原文，未改。

## 修后门禁

- `bash scripts/chapter.sh "<ch11 md>"` **rc=0**：15 块 / 32 片段 / 查无 0；5,291 词；建议 10–15 块（15 块=建议内）；无 >100 词引语、空引语、子项缺、关键词不符、中文薄、模板套话、残句。
- `bash scripts/chapter.sh "<ch11 md>" --json > review/ch11/2-machine.json`：verdict ok；blocks 15 / segments 32 / segment_miss 0 / quote_long 0 / struct_bad 0 / empty_quote 0 / keyword_bad 0 / cjk_low 0 / template 0 / keyword_long 0 / hole 0 / block_count 0；各块 words: 34,37,42,33,40,38,39,64,47,33,53,56,40,55,31。
- 等待整书 gate 与提交，见后续归档。
