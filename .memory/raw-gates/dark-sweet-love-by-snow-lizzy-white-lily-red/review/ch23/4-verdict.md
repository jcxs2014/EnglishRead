# ch23 · T3 判定表

- 章：`23. Capitolo 21 — Un dolce Natale`（`ch23 a sweet christmas.md`），4,325 词。**15 块 / 26 片段**，ch.23 `1-suread.json` 8 facts / 9 relationships / 35 numbers。`block_target` 建议 8–14，15 块在硬限 2–15 内；全部块 30–70 词、按句末标点 1–3 句。
- R1：独立子代理只读 `text/ch23_capitolo_21_un_dolce_natale.txt`，列 8 条（`review/ch23/1-suread.json`）；主会话逐条回源。旧 12 块缺 facts 2（纸条后半）、5（请校长取消楼层隔等）、6（Ava 坚定重复第一次是 Nathan）、7（Nathan 八年告白）、8（结尾 rango 与头衔之悟）。新增块 3、13、14、15（其中 13–15 为 R1-5、7、8），并把 12 接上 `:724`，把 7 调为 3 句 31 词；修后 **8/8** 有块内原文证据（见 `3-diff.md`）。
- R2：`bash scripts/chapter.sh "<ch23 md>" --json > review/ch23/2-machine.json` 重生成：`verdict ok`，blocks 15 / segments 26 / segment_miss 0；`quote_long 0`、`struct_bad 0`、`empty_quote 0`、`keyword_bad 0`、`cjk_low 0`、`template 0`、`keyword_long 0`、`hole 0`、`block_count 0`。
- 块词数：**40 / 35 / 41 / 53 / 61 / 38 / 31 / 32 / 43 / 52 / 34 / 45 / 39 / 32 / 37**（全 30–70；全部引语 ≤100 词）。按原句句末标点计（省略号不另计）15 块句数：**3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 2 / 2 / 3 / 3 / 3 / 3**。
- 形态偏离：**块数 15 比 `block_target` 上限 14 多 1 块**，是补 5 个 R1 缺口的取舍；仍在硬限 2–15 内，机器 `block_count` 0。旧 1 Scrooge 引文块让位（导航的叙事手法仍说明其作用，原文未删）。H1、5 项导航、4 子项、三档词汇未改；所有新增引语都是原文子串（非创句）。

## R4 逐块对应

| 块 | 词 | 引语要点（text 行） | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 40 | `L’inserviente è morto...`，Nathan 原以 Gavin 是主使；四人刚搜过 Gavin 房间（:31） | Nathan 宣布／Gavin 死亡 | 通过 |
| 2 | 35 | 出门发现 Gavin 尸体从屋顶坠落；只敢说“我们这样推测”，不知为何在屋顶或是否被推（:34） | 四人发现／未知推手 | 通过 |
| 3 | 41 | 纸条：被揭穿只是最容易一部分，世界知道前还有更糟；`Ore 23:00, 25 dicembre.`；`Dove il suono del mare...`（:52、:55、:58） | 纸条威胁／四人受威胁 | 通过 |
| 4 | 53 | 大家一致同意把尸体锁进地下室，只有怕再停电的人得下去陪尸体是叙述者的黑幽默（:76） | 众人决定／尸体 | 通过 |
| 5 | 61 | Nathan 记不起谁推他，只记得滚下楼梯撞木栏（:79） | 他被袭／脸未知 | 通过 |
| 6 | 38 | Ava 想进警局当 detective；过去还犹豫，现在坚定，Nathan 骄傲（:124） | Ava 立志／Nathan 评价 | 通过 |
| 7 | 31 | `Era sconvolto, Nate. Mi ha detto di scappare... lui stava arrivando…».` 加 `A quella dichiarazione... un brivido...`（:160、:163） | Ava 转述 Gavin／Nathan 寒意 | 通过 |
| 8 | 32 | Ava 的狠话让 Nathan 恶心，但他知道那些只是愤怒（:220） | Nathan 的感受与信任 | 通过 |
| 9 | 43 | 众人会追问怎么办；他不想背责任，只想当 Nathan、Ava 的男友（:457） | Nathan 想卸下代表身份 | 通过 |
| 10 | 52 | 为做 Clootie Dumpling，等大家睡、带 Ava/Jamie 找到的配方、拍照，溜进三楼私人厨师厨房（:538） | 两人偷溜／厨师厨房 | 通过 |
| 11 | 34 | Ava 几乎能习惯三楼，却知校长不可能废掉 `divisione sociale`，哪怕国王求情（:556） | Ava 的清醒／阶级隔阂 | 通过 |
| 12 | 45 | `Un brivido... prima volta... mi agito.` 接 `«Voglio che sia tu la mia prima volta», ripeto, convinta.`（:679、:724） | Ava 紧张后坚定表达 | 通过 |
| 13 | 39 | `«Vorrei chiedergli di eliminare la suddivisione in piani».`，Ava `stomaco va sottosopra`，想起他几天前说 `modernizzare`（:592、:595、:598） | Nathan 请求／Ava 惊讶 | 通过 |
| 14 | 32 | Nathan 凑近、她心跳加快；`«Io ti amo, raggio di sole», confessa. «In realtà, ti amo da otto lunghissimi anni».`（:727、:730） | Nathan 告白八年之爱 | 通过 |
| 15 | 37 | Ava 明白 Nathan 从不在意她的 `rango sociale`，也不在意她没有 `titolo nobiliare`；`A Nathan è sempre importato di me.`（:754、:757） | Ava 领悟／Nathan 在乎她 | 通过 |

## R5 判定表

| 断言 | 原文证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| `25 dicembre, mezzanotte.` 是 Nathan 视角的时间定位，先于死讯；`L’inserviente è morto.` 是 Nathan 陈述，不是直接引语里别人说的 | :28、:31，块 1 | 成立 | 通过 |
| `Una volta usciti...` 之后是四人对坠楼的“推测”：`o almeno così supponiamo tutti noi`；原文没有断定有人推，`se qualcuno lo abbia spinto di proposito` 仍是未定 | :34，块 2 | 成立 | 通过 |
| 纸条的“被揭穿最轻”仅指 `Essere scoperti sarà...`；`Ore 23:00, 25 dicembre.` 是纸上时间，`Dove il suono del mare...` 是地点谜面，不可写成“在海边” | :52、:55、:58，块 3 | 成立 | 通过 |
| `sotterranei` 是复数地下室，`l’unico posto tranquillo` 是叙述者的反讽；`non salti di nuovo la luce` 是怕再停电，不能写成“已经停电” | :76，块 4 | 成立 | 通过 |
| `non sono più sicuro di nulla` 不是也失忆；Nathan 明确记得自己跌下楼梯、撞木栏杆，只是记不起 `volto`，也不能断定没时间只是“不觉得有时间” | :79，块 5 | 成立 | 通过 |
| `Ava mi ha parlato...` 是 Nathan 回想；`Ava` 自己说 `Voglio provarci`；`specializzarsi poi come detective` 是她的计划，不是已成功 | :118、:124，块 6 | 成立 | 通过 |
| 新 7 的 `Era sconvolto, Nate.` 是 Ava 的转述句子（`Nate` 称呼 Nathan），不是 Gavin 对 Nate 的称呼句；`Mi ha detto di scappare` 的主语是 Gavin，`lui stava arrivando` 的 lui 无名字 | :160、:163，块 7 | 成立 | 通过 |
| `Dette da lei... mi hanno fatto salire il voltastomaco` 是 Nathan 承认受伤；`Non ho mai creduto` 是“不信她本意”，“in cuor mio”是他早有的信任，不是替她开脱的旁白 | :214、:220，块 8 | 成立 | 通过 |
| `Tutti comincerebbero...` 是假设；`Non voglio avere questa responsabilità, almeno non adesso` 是此刻；`solo comportarmi come Nathan, il ragazzo di Ava` 不是他已正式向她告白身份 | :457，块 9 | 成立 | 通过 |
| 做 Clootie Dumpling 的厨房是 `cuoco privato del terzo piano`；`ricetta... al piano terra` 是食谱书所在，`io e Jamie` 找到、Ava 拍照 | :538，块 10 | 成立 | 通过 |
| `terzo piano` 是 Nathan 住的三楼（Ava 在此留宿），不是 Ava/Jamie 的房间；`divisione sociale` 是阶级隔阂，`preside non potrebbe mai...` 是 Ava 的悲观判断，“五十多年的传统”在下文是她对改革的阻力 | :556、:631，块 11 | 成立 | 通过 |
| 新 12 `mi agito` 是 Ava 的紧张，不是拒绝；`rivolto a lei` 后引的 `Voglio che sia tu la mia prima volta` 是 Ava 说（`ripeto, convinta`）；不是 Nathan 的命令 | :679、:724，块 12 | 成立 | 通过 |
| `«Vorrei chiedergli...»` 是 Nathan，`A quelle parole` 的 stomach 是 Ava；`Nathan me ne aveva già parlato` 的 `ne` 是此前他提过的“modernizzare”，不是他已经向校长提过 | :592、:595、:598，块 13 | 成立 | 通过 |
| `Sorride e si avvicina...` 是 Nathan；`Io ti amo, raggio di sole` 是 Nathan；`In realtà, ti amo da otto lunghissimi anni` 是补充“其实”，不是“不爱”改口 | :727、:730，块 14 | 成立 | 通过 |
| 新 15 的 `Ma ora ho capito...` 是 Ava 的内心；`non è mai fregato nulla` 是“从不在意社会身份”，`non possedessi alcun titolo nobiliare` 是否定她有贵族头衔；不表示他没有爱 | :754、:757，块 15 | 成立 | 通过 |
| `da otto lunghissimi anni` 是 Nathan 的告白（:730），后文 `Anche io ti amo... Da otto lunghissimi anni` 是 Ava 回应；`otto lunghissimi anni` 数词与词形以 text 为准 | :730、:745 | 成立 | 通过 |
| `23:00, 25 dicembre` 不是章首 `25 dicembre, mezzanotte.`（:28）的重复，是纸条上未来时刻；`piano terra` 是地面层，`terzo piano` 是三楼 | :52、:55、:538、:556 | 成立 | 通过 |
| `chapter.sh --json` 重生成：verdict ok；blocks 15 / segments 26 / segment_miss 0 / words 4325 / block_target 8–14；无 quote_long、struct_bad、empty_quote、keyword_bad、cjk_low、template、keyword_long、hole、block_count；块词数全 30–70 | `review/ch23/2-machine.json` | 成立 | 通过 |
| 全部 15 块 26 片段逐字回查 `text/`；15 块句数 3/3/3/3/3/3/3/3/3/2/2/3/3/3/3，全部 1–3；H1、5 导航、4 子项、词汇表未改；旧 1 Scrooge 引文让位仍保留导航说明，未伪造新引语 | `review/ch23/2-machine.json`、`3-diff.md` | 成立 | 通过 |

## 已核实为正确（防误修）

1. 新 3 的 `Essere scoperti...`、`Ore 23:00, 25 dicembre.`、`Dove il suono del mare...` 是同一张纸条上的三处（:52、:55、:58）；原文没有在 `Dove...` 处给出具体地点，不要替它补“海边”。
2. 新 7 的 `Era sconvolto, Nate.` 仍指 Gavin；`Nate` 是 Ava 对 Nathan 的称呼，不是“Gavin 对 Nate 说”。`lui stava arrivando` 的 `lui` 原文没有点名。旧 7 的 `Quando sono venuta a cercarti...` 在原文 :160 仍在，只是这次 30–70 词的截取从 `Era` 开始；中文层交代了“Ava 来找 Nathan 时遇见 Gavin”。
3. 旧 12 的 `Un brivido... mi agito` 两句加 `«Voglio che sia tu la mia prima volta», ripeto, convinta.` 一共 3 句 45 词；`ripeto, convinta` 说明这是 Ava 的重复，而不是 Nathan 替她说。中间两句同意式问答应照原读，不因本块省略而说“没问过”。
4. 新 13 的 `eliminare la suddivisione in piani` 是取消按楼层等级制度；`modernizzare un po’ la scuola` 是 Ava 回忆他几天前提过的说法。`A quelle parole, il mio stomaco va sottosopra.` 是 Ava 的生理反应；他不是在要求“不上三楼”。
5. 新 14 的 `In realtà` 是“其实/坦白地说”，不是自我否定；`otto lunghissimi anni` 要照原文保留，不可改作 `8 anni`。`Sorride e si avvicina...` 的主语是 Nathan。Ava 的回应在 :745，不能把这段写成单方面告白。
6. 新 15 的 `Ma ora ho capito...` 主语是 Ava；`rango sociale` 是社会阶层，不是学业排名；`titolo nobiliare` 是贵族头衔。`non è mai fregato nulla` 与 `è sempre importato di me` 的对比是“不在意身份、在乎我”，不是“不在意我”。
7. 旧 1 Scrooge 块是从 `## 精读` 撤下，不是把 Dickens 引文或导航里的叙事说明删掉：正文 :13 与 :14 导航仍在，H1 不变。旧 2、3→新 1、2，旧 4–11→新 4–11，旧 12→新 12；新 3、13、14、15 的点号与词形均按 text 子串逐字保留，`…` 不是原文省略号。
