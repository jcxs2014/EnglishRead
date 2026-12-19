# ch21 · T3 判定表

- 章：Capitolo 19（`ch21 christmas confessions.md`），3,088 词。**10 块 / 30 片段**，`block_target` 6–10（10 在建议内；硬限 2–15）。
- R1：独立子代理只读 `text/ch21_capitolo_19_confessioni_di_natale.txt`，列 8 条（`review/ch21/1-suread.json`）；主会话逐条回源。旧 10 块里**只有第 1 条由旧 2 完整落地**；修后 **8/8**（见 `3-diff.md` 的 R1→新块表）。
- R2：`bash scripts/chapter.sh "<ch21 md>" --json > review/ch21/2-machine.json` 重生成：`verdict: ok`，blocks 10 / segments 30 / segment_miss 0；`quote_long 0`、`struct_bad 0`、`empty_quote 0`、`keyword_bad 0`、`cjk_low 0`、`template 0`、`keyword_long 0`、`hole 0`、`block_count 0`。
- 块词数：**44 / 41 / 49 / 33 / 38 / 41 / 42 / 42 / 46 / 32**（全 30–70）。旧 10 块 10 片段 → 新 10 块 30 片段。
- 形态偏离：按原句句末标点计（省略号不另计），句数 **2 / 4 / 3 / 3 / 4 / 4 / 5 / 3 / 3 / 4**。**第 2、5、6、7、10 共 5 块超过 3 句**；第 1、3、4、8、9 块在 1–3 句内。原因是这一章多直接引语与短对白，要在 `block_target` 6–10 内保住 8 条 R1 事实；已在 `3-diff.md` 与本节记实际句数，不伪造句数、不拼接非原句。
- 形态：H1、5 项导航、4 子项齐；`原句 1–10` 连续；词汇三档齐、例句逐字来自本章 text；H1/导航/词汇未改（只改 `## 精读`）。
- R1 修前证据缺口（主会话回源）：旧 1 只有节庆假笑，旧 3 只有 Jamie 暗恋动机，旧 4 只有 St. George 受伤后的担忧，旧 5 只有期待，旧 6 只有 Ray 抓手腕，旧 7 只有墓碑前 `sagoma`（没说 Ray、死讯、乌鸦），旧 8 只有声音远去；旧 9 缺“发现他倒地/手有血/后脑伤/双肘起身”，旧 10 只有 11 词的末尾指认而缺 `Mi ha aggredito`。

## R4 逐块对应

| 块 | 词 | 中文对应引语（要点） | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 44 | ✓ 12 月 24 日 18:00，距圣诞一天；Ava 坐大厅舞台，双腿悬垂，与 Nathan 争吵后胃里仍翻搅；四个多小时他仍未露面 | 她等／他缺席 | 通过 |
| 2 | 41 | ✓ Jamie 讥讽“看得出来”，坐她旁边，猜是那个 Monroe 的错；警告“像 Nathan Monroe 这样的男人会伤透你们这种女孩的心”；Ava 冷冷回“少管闲事” | 他讥讽／她截回 | 通过 |
| 3 | 49 | ✓ Adam 额头按冰袋；“够了，Jamie”，用平时刻意玩笑以外的口气喝止；Jamie 随后向天举手认输，走开去帮大家筹备节庆 | 他喝止／他退出 | 通过 |
| 4 | 33 | ✓ 然而有时向别人敞心很难；对 Nathan，她花八年才说喜欢他；又花八年才吻他 | 她说／她吻 | 通过 |
| 5 | 38 | ✓ “Ellie 已经死了”；“可我在她墓碑前看见一个人影”；“那儿有好几只乌鸦，也许只是影子”；“Ray，我看见的绝不是什么乌鸦影子” | Ray 否认／Ava 坚持 | 通过 |
| 6 | 41 | ✓ 突然停电；多亏习惯随身带的手机手电，她一级一级往上走；冷不防一只手搭上肩，她尖叫并猛地转身 | 她走／手搭肩 | 通过 |
| 7 | 42 | ✓ 学校杂役 Gavin 盯着她，额头有汗、脸颊下巴沾土；“快逃”，语气阴森；“他会抓住你们，他……”；他转身消失在黑暗 | 他警告／她成受警告者 | 通过 |
| 8 | 42 | ✓ 房间地板上是 Nathan；他手上有血，用双肘撑地想起身；她查看发现他后脑有伤口，血已干 | 她找／他伤 | 通过 |
| 9 | 46 | ✓ 她知道这些问题帮不了他，却需要知道发生了什么才能帮；在二楼房间发现他挣扎着，“这很奇怪”；Nathan 低声“我遭袭了” | 她问／他被袭 | 通过 |
| 10 | 32 | ✓ 他瞪大眼，视线移开几秒，像在努力回想重要细节；“是那个杂役，声音颤抖着继续，是 Gavin，Ava。就是他。” | 他指认／Gavin 被指 | 通过 |

## R5 判定表

| 断言 | 原文证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| `24 dicembre, 18:00` 与 `Un giorno al Natale` 是原文的两行时间定位，不是任何人的台词；`Mi siedo...` 的说话者/经验者是 Ava；`Sono trascorse più di quattro ore` 是她从争吵以来等待的时长 | :22、:25、:40，块 1 | 成立 | 通过 |
| 新 2 的 `Oh, si vede` 是 Jamie 的讽刺，`E fammi indovinare` 是他说出的猜测；`Quelli come Nathan Monroe` 是他口中“像 Nathan Monroe 这样的人”，不是旁白 | :67、:79，块 2 | 成立 | 通过 |
| 新 2 的 `Quelli come Nathan Monroe spezzano il cuore alle ragazze come te` 是 Jamie 的警告原句（不是 Ava 说）；`Fatti gli affari tuoi` 是 Ava 堵回去的话，`lo gelo` 的 `lo` 指 Jamie | :79、:103，块 2 | 成立 | 通过 |
| 新 3 的 `Si tiene una busta di ghiaccio premuta sulla fronte` 指 Adam 自己按着冰袋；`Falla finita, Jamie` 是 Adam 对 Jamie 说的；`non usa il suo solito tono scherzoso` 说的是 Adam 这次不似往常 | :121、:124，块 3 | 成立 | 通过 |
| 新 3 的 `Dopodiché` 主语仍是 Jamie，举手的是 Jamie，不是 Adam；`alza le mani al cielo in segno di resa` 是举手认输；`si allontana per dare una mano agli altri` 是走去帮忙，不是愤怒离开 | :127，块 3 | 成立 | 通过 |
| 新 4 的 `Tuttavia` 承接上段，不是“可是 Nathan”；`aprire il mio cuore ad altri` 是 Ava 向他人敞心；`mi piace` 是“喜欢”不是 `amo`；`baciarlo` 的 `lo` 指 Nathan | :157、:160、:163，块 4 | 成立 | 通过 |
| 新 4 两次 `otto anni` 是两个分述的时长（告白与亲吻），不是相加为“十六年”，也不是“交往八年”的明证 | :160、:163，块 4 | 成立 | 通过 |
| 新 5 的 `Ellie è morta` 是 Ray 的话（前句是 `«Ava», il suono della voce di Ray...`），不是旁白；`una figura` 是 Ava 的目击叙述，不是已被证明的鬼；`davanti alla sua lapide` 的 `sua` 指 Ellie | :301、:310，块 5 | 成立 | 通过 |
| 新 5 的 `Girano parecchi corvi lì, magari era l’ombra…` 是 Ray 的猜测，`ombra` 不是已确认的乌鸦；`quello che ho visto` 是 Ava 坚持的目击，`non era di certo` 是她的反驳 | :316、:319，块 5 | 成立 | 通过 |
| 新 6 的 `All’improvviso la corrente salta` 是停电，不是“电源跳闸后灯自动亮”；`torcia del mio telefono` 是 Ava 的手机手电；`un gradino dopo l’altro` 是逐级走，不是跑；`mi porto dietro per abitudine` 的 `mi` 是 Ava | :388，块 6 | 成立 | 通过 |
| 新 6 的 `una mano si appoggia sulla mia spalla` 此时未说是 Gavin 的手，`mi giro di scatto`、`Emetto un urlo` 的主语都是 Ava；手的主人在下一块才出现 | :391，块 6 | 成立 | 通过 |
| 新 7 的 `L’inserviente, Gavin` 是同位语（Gavin 是学校杂役）；`fronte sudata` 是额头的汗，`sporco di terra` 是沾土，不能据此写成“浑身泥”或“杀人犯”；`mi sta fissando` 的主语是 Gavin | :394，块 7 | 成立 | 通过 |
| 新 7 的 `Scappa` 是 Gavin 对 Ava 的祈使；`Lui vi prenderà, lui…` 是 Gavin 的警告；`vi` 为复数（你们），`lui` 的身份还没有在本句给出；`Si volta e sparisce nel buio` 的主语是 Gavin | :397、:403，块 7 | 成立 | 通过 |
| 新 8 的 `Disteso sul pavimento della stanza, c’è Nathan` 是空间存在句，躺在那里的是 Nathan；`Ha del sangue sulle mani` 是手上有血，不是“鼻子或脸上流血”；`usando i gomiti per fare pressione` 是用双肘撑地想起身，不是用手肘压伤口 | :475，块 8 | 成立 | 通过 |
| 新 8 的 `Controllo e noto` 的主语是 Ava；`ferita dietro la nuca` 是后脑的伤口；`sangue che ormai si è asciugato` 是血已经干，不是刚流下来；本块不含“昏迷”或“死亡”的说法 | :487，块 8 | 成立 | 通过 |
| 新 9 的 `queste domande` 是 Ava 的问题，`ho bisogno di sapere` 是她自己的需要；`per poterlo aiutare` 的 `lo` 指 Nathan；`una stanza del secondo piano` 是二楼，不是三楼；`agonizzante` 是痛苦挣扎，不是死亡 | :520，块 9 | 成立 | 通过 |
| 新 9 的 `«Mi ha aggredito»` 是 Nathan 对 Ava 说的受袭，`sussurra` 说明声音低而弱，`filo di voce` 是微弱嗓音；他在这里还没说出袭击者是谁 | :526，块 9 | 成立 | 通过 |
| 新 10 的 `Lui sbarra gli occhi` 的 `Lui` 是 Nathan；`distoglie lo sguardo`、`come se stesse cercando di ricordarsi un dettaglio importante` 是他移开视线、像在回想重要细节，不是旁白断言他失忆 | :556，块 10 | 成立 | 通过 |
| 新 10 的 `continua con voce tremante` 是 Nathan 的话继续，`voce tremante` 是颤抖的嗓音；`È l’inserviente` 是职位称谓，`È Gavin, Ava. È lui` 把名字钉住；`continua` 不是新说话人 | :574，块 10 | 成立 | 通过 |
| `2-machine.json` 的实测：blocks 10 / segments 30 / segment_miss 0 / words 3088 / block_target 6–10 / verdict ok；无 quote_long、struct_bad、empty_quote、keyword_bad、cjk_low、template、keyword_long、hole、block_count；块词数全 30–70 | `review/ch21/2-machine.json` | 成立 | 通过 |
| 全部 10 块 30 片段逐字回查 `text/`；引语中的 `…` 只略去不连续的原文，未改词、未拼接非原句；`原句 1–10` 连续；H1、导航、词汇未改（词汇例句出自本章 text） | `2-machine.json`、`3-diff.md` | 成立 | 通过 |

## 已核实为正确（防误修）

1. 新 1 的 `24 dicembre, 18:00`、`Un giorno al Natale` 是两行独立时间定位；别硬补标点把它们当“完整句”。`Mi siedo...` 的主语是 Ava，`Sono trascorse...` 是她的时间感受，`discussione con Nathan` 不意为“Nathan 主动提出分手”。
2. 新 2 的 `Oh, si vede` 与 `E fammi indovinare` 都是 Jamie 的话，别把第一句当旁白。`la colpa è di quel Monroe` 是他对“谁有错”的猜测，不是 Ava 承认；`Fatti gli affari tuoi` 是 Ava 对 Jamie 说的。
3. 新 3 的 `Dopodiché` 承接 `Jamie capisce...`（text :127），主语是 Jamie；Adam 只负责 `Falla finita, Jamie`；`alza le mani al cielo` 中的 `le mani` 是 Jamie 的；`non usa il suo solito tono scherzoso` 说的是 Adam。
4. 新 4 的 `due otto anni` 是两个分别的时长，别相加成“十六年”。`Tuttavia` 前接 Adam 话题，不是“然而 Nathan 还是没有回来”；`mi piace` 翻译成“喜欢”即可。
5. 新 5 的 `Ellie è morta` 是 Ray 的原话；`una figura` 不能被写成“Ellie 的鬼魂已现身”。`Girano parecchi corvi lì` 是 Ray 的推测，`magari`（也许）不能丢；Ava 的回应是否认“乌鸦影子”，不是确认“真是鬼”。
6. 新 6 的 `mi porto dietro per abitudine` 指的是 Ava 的手机；`Grazie all’aiuto della torcia...` 开头的 `Grazie` 是“多亏”，不是“感谢”。`Emetto un urlo` 按原文拼写，不能写成 `E m etto` 或添空格。
7. 新 7 的 `L’inserviente, Gavin` 中 `inserviente` 是学校杂役；`vi` 是复数“你们”，不能翻成“他会抓住你”。`Si volta e sparisce nel buio` 之后 Gavin 没再回答，别补成“带她逃走”或“救护她”。
8. 新 8 的 `Ha del sangue sulle mani` 的 `Ha` 是 avere（有），不是 dare；`sangue sulle mani` 是“手上的血”，不是“手上的伤口”。`gomiti` 是双肘，不是膝盖；`ferita dietro la nuca` 不是额头。
9. 新 9 的 `agonizzante` 是“痛苦不堪、挣扎”，不是已死；`secondo piano` 是二楼，和之前的 `terzo piano` 猜测不同。`Mi ha aggredito` 是 Nathan 自己的陈述（直接引语），不是旁白的第三人称定论。
10. 新 10 的 `Lui sbarra gli occhi` 的 `Lui` 是 Nathan；`distoglie lo sguardo` 是他移开目光，不是 Ava；`dettaglio importante` 是他想回忆的“重要细节”，不是“重要的证据”。`È Gavin, Ava. È lui` 的标点照原文，中间 `Ava` 是呼语。
11. 引语中 `…` 的切分是原句跳读，不能把两段拼成一个原句；引语外中文说明可以概括上下文，但不能冒充逐字引语。`È l’inserviente`、`È Gavin` 的字母大写与重音按 text；引语中未选 `Qualcuno mi ha aggredito, cazzo`，不可挪入新 10。