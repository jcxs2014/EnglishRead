# ch26 · T3 判定表

- 章：`26. Capitolo 24 — Lo Spettro del Natale futuro`（`ch26 spectre of christmas future.md`）；text `text/ch26_capitolo_24_lo_spettro_del_natale_futuro.txt`（1,096 行 / 7,255 词）。终稿 **15 块 / 31 片段**。
- R1 素读：独立子代理只读 `text/`，得 **8 facts / 10 relationships / 24 numbers**（`review/ch26/1-suread.json`）。8 条分别落到导航起句及块 1、3–6、7、8、9–11、12、13–14、15；Osborn／报警被打发、Gavin 的“意外”、十分钟与“本可救他”等细节在块 12、15 的读者提示里回指。旧 15 块只到雪球念头、三人盯着 Ava 与火堆旁等待，缺报纸各自内容、恋情、来信、计划、报警要求、雪球—枪响动作链与事后否认次序；终稿已补。详见 `3-diff.md`。
- R2/R3 机器值：`bash scripts/chapter.sh "<ch26 md>" --json > review/ch26/2-machine.json` 的 `verdict` 为 **ok**；blocks 15 / segments 31 / segment_miss 0 / quote_long 0 / struct_bad 0 / empty_quote 0 / keyword_bad 0 / cjk_low 0 / template 0 / keyword_long 0 / hole 0 / block_count 0 / words 7255 / block_target [13,15]。纯文本跑 `chapter.sh` **rc=0**：15 块 / 31 片段 / 查无 0；全部引语 ≤100 词。H1、导航 5 项、4 子项、`## 本章词汇` 三档完整。
- 形态：本章 7,255 词，`block_target` 建议 13–15、硬限 2–15；终稿 15 块**在建议区间内**，无形态偏离。每块词数 **59 / 32 / 65 / 58 / 49 / 59 / 36 / 40 / 38 / 37 / 33 / 41 / 42 / 31 / 35** 全部 30–70；按原句句末标点计 **每块 3 句**（省略号不另计），全部 1–3 句。
- 门禁：单章 `chapter.sh` rc=0；整书 `bash scripts/gate.sh "<书目录>"` **GATE_RC=0**、**0 条阻断型**，全文 `review/2026-12-19-T3-gate-ch26.txt`。`review/ch26/3-diff.md`、`4-verdict.md` 已写，`review/2026-12-19-复核与修复指令.md` 的 ch26 段已追加。

## R4 逐块对应

| 块 | 词 | 引语要点（text 行） | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 59 | 认出反追踪者是 Adam；旧识／朋友的亲近与“我救过的人”（:34，见 :22、:49、:67） | Ava 认出；Adam 持枪；Nathan 握手护身 | 通过 |
| 2 | 32 | “Oh, sì, invece”；自称 `lo Spettro del Natale futuro`；称四人为 `assassini`（:169） | Adam 自卫式顶回并自称幽灵 | 通过 |
| 3 | 65 | 报纸写 Esme 被送精神病院：纵火共谋、烧大半学校、“红眼”致疯（:238） | Esme 读报；报纸写其假想未来 | 通过 |
| 4 | 58 | 报纸写 Nathan 将成总理，又由前妻／前侦探 Ava 指他受贿、买通议员（:256） | Nathan 读报；报纸写其假想未来 | 通过 |
| 5 | 49 | 报纸写 Damien 将继承苏格兰最大财富，却死于酒精与抗抑郁药混合（:280） | Damien 读报；报纸写其假想未来 | 通过 |
| 6 | 59 | 报纸写 Monroe Hill 女尸属 Ava，前侦探因负罪感“自杀”（:295） | Ava 读报；报纸写其假想未来 | 通过 |
| 7 | 36 | 与 Ellie 秘密交往两年；`primo piano` 恋爱被禁；她学戏剧、想当演员（:457） | Adam 自述；Ellie 的梦想／他指控四人夺走 | 通过 |
| 8 | 40 | 平安夜收到 Ellie 留言 `Mi dispiace tanto...`；立刻搭第一班渡轮回岛（:487） | Adam 自述；Ellie 发消息 | 通过 |
| 9 | 38 | 抬头见四人探身屋顶，`L’avete spinta voi`；若留在她身边就不会死（:496） | Adam 的指控与自责；四人被指 | 通过 |
| 10 | 37 | 神经性摇头；“就算 Ellie 自己跳下”，`dove si trova...corpo?`（:610） | Adam 逼问；四人沉默 | 通过 |
| 11 | 33 | “也许不是你们推的”，但“是你们把 Ellie 尸体扔进海”；`vi ho visti`（:652） | Adam 亲眼所见之说；四人受控抛尸 | 通过 |
| 12 | 41 | 花一年策划复仇；`Tutto è andato secondo i piani`；暴风雪是 `colpo di fortuna`（:724） | Adam 自述；计划与意外 | 通过 |
| 13 | 42 | 朝天开枪；`Dovete dire la verità`；去警察局，让 Ellie 灵魂自由（:850、:853） | Adam 开枪／命令；四人受要求 | 通过 |
| 14 | 31 | `Giochiamo a palle di neve?` 暗号；雪球击中 Adam 脸；`Un colpo di pistola`（:916、:940、:943） | Ava 示意与投掷；枪响；Damien 护 Esme | 通过 |
| 15 | 35 | `Adam si è già fatto cadere all’indietro`；Damien 说 `Tutto questo non è mai successo`；结局或重演（:979、:1030、:1096） | Adam 仰面跌下；Damien 发起否认；叙述者悬置结局 | 通过 |

## R5 判定

| 断言 | 原文证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| `25 dicembre, 23:00`；`È Adam.` 是 Ava 的确认；四人面对持枪 Adam，Nathan 握手并于此前挡在 Ava 身前 | :22、:28、:34、:49、:67，导航＋块 1 | 成立 | 通过 |
| “未来圣诞幽灵”是 Adam 自称；报纸是“不改变就会发生”的假想未来，不是事实或已发生预言 | :169、:220、:265、:304，块 2–6 | 成立 | 通过 |
| 报纸中 Esme 的“纵火／红眼致疯”、Nathan 的“总理／前妻举报”、Damien 的“遗产／死亡”、Ava 的“尸体／自杀”都是 Adam 给的未来；Ava 现在不是 Nathan 前妻，也未死 | :238、:256、:280、:295，块 3–6 | 成立；条件式非事实 | 通过 |
| Adam 与 Ellie 已秘密交往两年；`primo piano` 恋爱被禁；Ellie 学戏剧、想当演员 | :457，块 7 | 成立 | 通过 |
| 平安夜 Ellie 发来 “Mi dispiace tanto. Ricordati che ti amo, Adam”；Adam 搭第一班渡轮回岛，到校见她从屋顶坠落、已死 | :487，块 8＋读者提示 | 成立（无“遗书”一词） | 通过 |
| Adam 先指控 `L’avete spinta voi`，后又让出 `Magari non l’avete spinta voi`，核心转成 `siete stati voi a gettare il corpo... in mare`；Esme 喊出尸体在海里 | :496、:610、:637、:652，块 9–11 | 成立 | 通过 |
| 计划一年，`Tutto... secondo i piani` 是 Adam 的说法，随即承认暴风雪是 `colpo di fortuna`；Scott 被付钱、Ray 被威胁送纸条、Sophia 在三楼被威胁；Gavin 借书使他想到圣诞计划，后发现真相而被他灭口 | :724、:766、:775、:787、:793，块 12＋读者提示 | 成立 | 通过 |
| Adam 开枪朝天空，要求四人去警察局说真话；Ava 先答 `D’accordo, lo faremo`，Adam 不信她，数段后才上膛指向 Esme，Damien 说 `Uccidi me` | :850、:853、:865、:877、:892、:898，块 13＋读者提示 | 成立；顺序不可倒置 | 通过 |
| `Giochiamo a palle di neve?` 是对 Nathan 的暗号；Ava 掷中 Adam 脸；枪响后 Damien 扑护 Esme，两人倒地均无伤；Nathan 夺枪 | :916、:940、:943、:946、:952，块 14＋读者提示 | 成立；Damien 护的是 Esme | 通过 |
| `Adam si è già fatto cadere all’indietro della scogliera`；原文没有四人推他，也未写谁击中他 | :967–:979，块 15 | 成立 | 通过 |
| 四人呆立约十分钟；Ava 自认本可救他，却与 Nathan 选择保护 Damien；是否真会开枪不得而知 | :991、:994、:997，块 15 读者提示 | 成立 | 通过 |
| Damien 先说 `Tutto questo non è mai successo`，Esme、Nathan 依次重复，Ava 最后附和；结尾 `I cattivi hanno vinto` 与循环疑问 | :1030、:1039、:1045、:1060、:1090、:1096，块 15＋读者提示 | 成立 | 通过 |
| Osborn 把 Ellie 举报的霸凌说成玩笑，Adam 去报警也被打发；这两句只在块 12 读者提示，不是引语块片段 | :463、:472，块 12 读者提示 | 成立（需区分层次） | 通过 |
| 终稿 15 块 / 31 片段，词数 59/32/65/58/49/59/36/40/38/37/33/41/42/31/35，全 30–70；每块 3 句；`chapter.sh --json` verdict ok | `review/ch26/2-machine.json` | 成立 | 通过 |

## 已核实为正确（防误修）

1. `25 dicembre, 23:00` 是此夜；`È Adam.` 是确认而非问句，兜帽已推到脑后；Nathan 握手并在 :67 把 Ava 挡到身后，不是 Adam 此刻才出现。
2. 报纸不是现实：Adam 明言它们只是“若不改变”的未来（:220、:265），Ava 也在 :304 知道是 `finzione`。Esme 的纵火、Nathan 的受贿和“前妻”、Damien 的死、Ava 的自杀全是假想，不能用条件式 `avrebbe`／`sarebbe` 当已发生事实。
3. `da due anni, in segreto` 是 Adam 与 Ellie；`primo piano` 保留原词义范围。`studiava teatro` 与想当演员是 Ellie 的梦想；`voi le avete strappato via` 是 Adam 对四人的指控。
4. `Vigilia di Natale` 的留言是两条话，原文未称“遗书”；`primo traghetto` 是 Adam 收到留言后搭的第一班渡轮。`Lei era già morta` 在 :487 的后续，未进引语块，只在块 8 读者提示。
5. `L’avete spinta voi` 是 Adam 的指控；他随后自己说 `Magari non l’avete spinta voi dal tetto`，并把重点转为 `siete stati voi a gettare il corpo di Ellie in mare`。Esme 的 `In mare! È in mare`（:637）在块 10 读者提示，不是块 10 的引语句。
6. `un anno` 是筹划复仇的时间；`La bufera di neve` 是意外好运，不在计划内（原文 :727 更说 Adam 无法预知它）。Scott／Ray／Sophia 的具体角色、Gavin 被灭口、礼拜堂假中枪、剪线、Osborn 与报警，均在块 12 读者提示，不冒充引语。
7. 第 13 块的两句按原文次序：先开枪朝天空（`verso il cielo`），再说去警察局；Ava 答应在 :865，Adam 的不信任在 :877，指向 Esme 在 :892，`Uccidi me` 在 :898。勿把后发生的枪口指向 Esme 读作块 13 的原文。
8. 第 14 块仅说 `Un colpo di pistola parte all’improvviso`，未在这句点名开枪者；`Damien si butta su Esme`，不是护 Adam；`entrambi cadono a terra` 后 :952 明说无人受伤；Nathan 在 :946 夺枪。`Giochiamo a palle di neve?` 是暗号，`Ci sto` 与抓雪细节在读者提示。
9. 第 15 块的主语是 Adam：`si è già fatto cadere all’indietro`，即他自行仰面跌下；原文没有写四人推他或击中他。`Avrei potuto salvarlo...`（:994）是 Ava 的自责；`Adam avrebbe davvero sparato...?` 的疑问她自己说 `non lo sapremo mai`（:997）。
10. 否认次序：Damien 先（:1030），Esme（:1039），Nathan（:1045），Ava 最后（:1060）。`I cattivi hanno vinto.`（:1090）与 `Qui finisce la nostra storia.`（:1093）在块 15 读者提示；末句的 `O forse... ripetersi` 才是开放结尾。
11. 15 块是建议 13–15 的上限，不是偏离；词数全部 30–70，句数每块 3，全部引语 ≤100 词。旧 3–7、10、12–15 退场是块数上限与三句规则下的取舍，原文没有删除，不可称原文无那些情节。
12. 引语 3、4、5、6 的 ` … ` 只省略原句段，保留原文词形与标点；块 8 的 ` … ` 也只介于同段原句之间。新增的 Osborn／报警与 Nathan 护身两句只在读者提示，是分析层，不是新引语片段。
