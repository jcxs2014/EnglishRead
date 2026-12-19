# ch26 · T3 深审差分

- 章：`26. Capitolo 24 — Lo Spettro del Natale futuro`（`ch26 spectre of christmas future.md`）；text `text/ch26_capitolo_24_lo_spettro_del_natale_futuro.txt`（1,096 行 / 7,255 词）。
- 修前：**15 块 / 17 片段**；旧词数 59 / 32 / 33 / 38 / 35 / 33 / 55 / 37 / 33 / 38 / 41 / 57 / 33 / 33 / 67。旧 1–2 是认出 Adam 与“未来圣诞幽灵”自称；旧 3 是“不改变的未来”说明，旧 4 是 Damien 撕报纸，旧 5 是 Ava 决定说真话，旧 6 是 Adam 拿枪微笑，旧 7 是 Osborn 把霸凌说成玩笑，旧 8–9 是尸体下落与“你们抛尸”，旧 10 是拿枪威胁 Ava，旧 11 是“花一年复仇”，旧 12 是“你们根本不打算说真话”，旧 13–15 是 Ava 的雪球主意、三人盯着她与火堆旁的沉默。旧稿缺四份报纸各自的内容、两年秘密恋情、平安夜来信与第一班渡轮、一年计划的逐项自白、要求报警／ Ava 先答应又反悔、雪球+枪响+夺枪的完整动作链，以及坠崖后的约十分钟和三人先否认、Ava 最后跟上的次序。
- R1：独立子代理只读 `text/`，得 **8 facts / 10 relationships / 24 numbers**（`review/ch26/1-suread.json`）。8 条分别落到：1→导航起句＋块 1；2→块 3–6；3→块 7；4→块 8（`ero arrivato...` 以下用读者提示补）；5→块 9–11；6→块 12（Scott、Ray、Sophia、Gavin、假中枪、剪网络线及 Osborn／报警被打发在读者提示补）；7→块 13–14；8→块 15（约十分钟、可以救他、会不会真开枪在读者提示补）。`Uccidi me`、`Ci sto` 等短句回引在分析层，不另占块。
- 改法：**15 块 / 31 片段**。全部引语是原文逐字子串；` … ` 只标记被省略的原文片段，不添词、不改写。旧 1、2 保留且仍为新 1、2；旧 8→新 10，旧 9→新 11，旧 11→新 12；旧 3–7、10、12–15 让位给报纸、恋情、来信、抛尸逼问、计划、报警要求、雪球／枪响与坠崖后的新组合。旧 8 的后文 `Anche se Ellie si fosse buttata... dove si trova adesso il suo corpo?` 另立新 9；块 10 仍以 `dove si trova...corpo` 问句作结。
- 总览版式未改：H1、5 项导航、4 子项、`## 本章词汇` 三档；只重写导航与 `## 精读` 的引语和子项文字。块 1、12 的读者提示另补回 R1 里的肢体位置与 Osborn／报警两句，不新增引语。

## 旧 → 新

| 旧 | 新 | 处理 |
|---|---|---|
| 1 | 1 | `Lo squilibrato...` 三句保留 |
| 2 | 2 | “Oh, sì, invece”／“未来之圣诞幽灵”三句保留 |
| 3 | — | “不改变的未来”说明由导航与新 3–6 四份报纸承担；旧句不再单占块 |
| 4 | — | Damien 撕报纸动作在新 5 的读者提示回指，不再单占块 |
| 5 | — | Ava 决定说真话由新 13、14 的行动与导航承担；旧句不再单占块 |
| 6 | — | Adam 拿枪微笑的威吓退场；新 13 用枪朝天的原句写威胁 |
| 7 | — | Osborn 的“玩笑”回答与报警被打发在新 12 的读者提示回指，不再单占块 |
| 8 | 10 | 尸体在哪里的问句保留，仍以该问句作结 |
| 9 | 11 | “也许不是你们推的…但尸体是你们扔的”保留 |
| 10 | — | 枪口对 Ava 的威胁退场；新 13 移到对 Esme 的真正上膛 |
| 11 | 12 | “花一年…暴风雪是走运”保留 |
| 12 | — | “你们毫无坦白之意”退场；新 13–14 用报警要求与雪球动作推进 |
| 13 | — | 旧 13 的 Ava 内心雪球谋划退场；新 14 用暗号—掷中—枪响三个原句节拍 |
| 14 | — | “三人看着 Ava”退场；新 15 用反复否认与结尾悬念承担选择 |
| 15 | — | 火堆旁等待与学校阴暗退场；新 15 用坠崖后约十分钟的省略接“这一切从未发生” |

## R1 → 新块内证据

| R1 | 新块 | text 行 | 引语要点 |
|---|---:|---|---|
| 1 时间地点＋身份揭露 | 导航＋1 | 22、28、34、49、67 | `25 dicembre, 23:00`／`È Adam.`／`Lo squilibrato...`；Nathan 握手、挡在 Ava 身后见读者提示 |
| 2 四份“未来报纸” | 3、4、5、6 | 238、256、280、295 | Esme 入院／“红眼”；Nathan 总理／受贿；Damien 继承／酒精与抗抑郁药；Ava 尸体／负罪自杀 |
| 3 两年秘密恋情与演员梦 | 7 | 457 | `da due anni, in segreto`／`primo piano`／`studiava teatro`／梦想被夺走 |
| 4 平安夜来信、第一班渡轮 | 8 | 487 | `Vigilia di Natale`／`Mi dispiace tanto...`／`primo traghetto`；到校后见坠落见读者提示 |
| 5 逼问尸体、抛尸罪 | 9、10、11 | 496、610、652 | 屋顶“是你们推的”／`dove si trova...corpo?`／`gettare il corpo...in mare`／`vi ho visti quella notte` |
| 6 一年计划与真正执行者 | 12（＋13） | 724、463、472、766–817、850、853 | `un anno`／`colpo di fortuna`；Scott、Ray、Sophia、Gavin、礼拜堂、网络线与 Osborn／报警见读者提示 |
| 7 报警要求、Esme 被指、雪球夺枪 | 13、14 | 850、853、892、898、916、940、943、946 | `Dovete dire la verità`／`Uccidi me`见提示／`Giochiamo a palle di neve?`／雪球／枪响／Damien 护 Esme |
| 8 坠崖、十分钟、集体否认与循环 | 15 | 979、991、994、997、1030、1039、1045、1060、1090、1096 | `si è già fatto cadere`／`non è mai successo`／`destinata a ripetersi`；十分钟、可以救他、是否真开枪见提示 |

## 防误读

1. `25 dicembre, 23:00` 是崖上此刻；`È Adam.` 是 Ava 的确认，不是问句。兜帽已在脑后（`cappuccio dietro la testa`），四人围观、Adam 持枪；Nathan 握 Ava 的手并挡到她身前。不要写成四人被弄晕或 Adam 此刻才掏枪。
2. “未来之圣诞幽灵”是 Adam 给自己套的狄更斯式称号，不是真鬼；报纸是他编的“若不改变就会发生”的未来（:220、:265、:304），不是事实、预言或验尸报告。条件式 `avrebbe`／`sarebbero`／`si sarebbe` 不可读成已发生。
3. 四份报纸各有边界：Esme 报道说“差点纵火”后又写 `avrebbe acceso` 与“红眼致疯”，是假想与传闻；Nathan 文中 `ex moglie... ex detective` 与“总理”都是未来设定，不是 Ava 现在已与他离婚；Damien 的“最大财富”与死因也是报纸；Ava 的尸体与 `si sarebbe tolta la vita` 是“未来”报道，不是她此刻已死。
4. Adam 与 Ellie `da due anni, in segreto`；`primo piano` 是原文的楼层说法，指他与 Ellie 所属的群体，别改成“同一班”。Ellie 学戏剧、想当演员是她自己的愿望；`voi le avete strappato via` 是 Adam 对四人的指控，不是叙述者判定四人亲手毁掉她梦想。
5. 平安夜来信是 `Mi dispiace tanto. Ricordati che ti amo, Adam`，原文没有称它为“遗书”；Adam 说 `Ho capito subito` 是他的解释。`primo traghetto` 是他收到消息后搭的第一班渡轮；他到校后看见坠落，走近时 `lei era già morta`；这段在块 8 读者提示，不在引语里。
6. `L’avete spinta voi` 与 `Se fossi rimasto...` 都是 Adam 的话；他一会儿指控推人、一会儿自责，并非旁白事实。随后他说 `Magari non l’avete spinta voi dal tetto`，把重点转到 `siete stati voi a gettare il corpo... in mare`。即杀害与否仍争，抛尸已是他们承认过的罪。
7. `un anno` 指 Ellie 死后约一年；`Tutto è andato secondo i piani` 后紧接着承认 `La bufera... è stato... colpo di fortuna`，暴风雪不在计划内。Scott、Ray、Sophia、Gavin 的具体角色、假中枪、剪线在块 12 读者提示；Gavin 之死被 Adam 称为 `terribile incidente`，不是意外免责。
8. 第 13 块里朝 `verso il cielo` 开枪的是 Adam；要求是去警察局、说真话。Ava 在 :865 先答 `D’accordo, lo faremo`，Adam 随后在 :877 不信她、在 :892 转而把枪指向 Esme，Damien 说 `Uccidi me`；顺序不能倒成“Damien 先挡枪，所以 Ava 才答应”。
9. `Giochiamo a palle di neve?` 是给 Nathan 的暗号，不是真玩游戏；他先皱眉、数秒后领会并答 `Ci sto`。Ava 扔中 Adam、Adam 向后踉跄；枪响（原文只说 `Un colpo di pistola parte all’improvviso`）后 Damien 扑到 Esme 身前，两人倒地均未受伤，Nathan 夺下枪。Damien 护的是 Esme，不是 Adam；别写成“Damien 替 Adam 挡枪”。
10. 块 15 的主语是 `Adam si è già fatto cadere all’indietro`：他后退、自行仰面跌下；原文没写四人推他、也没写谁开枪击中他。Nathan 夺枪后曾把枪指着 Adam，Adam 一步步后退；是否本来能救、Adam 是否真会开枪，Ava 说 `non lo sapremo mai`。能救而选择保护 Damien 的自白在块 15 读者提示。
11. 集体否认的次序是 Damien 先、Esme 再、Nathan 再、Ava 最后（:1030、:1039、:1045、:1060）。`Tutto questo non è mai successo` 是 Damien 的提议；Ava 的加入才是本章弧线的落点。`I cattivi hanno vinto.` 与 `Qui finisce la nostra storia.` 在 :1090、:1093；`O forse... ripetersi` 是末句，别省成“故事真正结束”。
12. 块 12 读者提示补的 Osborn／报警两事来自 :463、:472：校长把 Ellie 举报的霸凌说成玩笑，Adam 去第一家警局也被打发；这段不是引语片段，只是分析层回指。旧 3–7、10、12–15 的删除是 15 块上限与每块三句的取舍，原文未删，不得据此称原书没有那些细节。

## 门禁

- `bash scripts/chapter.sh "<ch26 md>"` **rc=0**：15 块 / 31 片段 / 查无 0；本章 7,255 词，`block_target` 13–15、硬限 2–15；全部引语 ≤100 词。15 块在建议区间内，无形态偏离。
- `bash scripts/chapter.sh "<ch26 md>" --json > review/ch26/2-machine.json`：verdict **ok**；counts = blocks 15 / segments 31 / segment_miss 0 / quote_long 0 / struct_bad 0 / empty_quote 0 / keyword_bad 0 / cjk_low 0 / template 0 / keyword_long 0 / hole 0 / block_count 0 / words 7255 / block_target [13,15]。
- 终稿每块词数 **59 / 32 / 65 / 58 / 49 / 59 / 36 / 40 / 38 / 37 / 33 / 41 / 42 / 31 / 35**，全部 30–70；按原句句末标点计每块均 **3 句**（省略号不另计），全部 1–3 句。

## 门禁后补记

- 初版重写已通过 `chapter.sh` 单章；在补写这两处分析层回指（块 1 的 Nathan 握手护身、块 12 的 Osborn／报警）后重跑单章仍 **rc=0**，再跑整书 `gate.sh` 存 `review/2026-12-19-T3-gate-ch26.txt`；未再改任何引语或关键词。
