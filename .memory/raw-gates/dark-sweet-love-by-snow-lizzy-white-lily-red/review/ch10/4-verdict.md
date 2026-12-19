# ch10 · T3 判定表

- 章：Capitolo 8 — Natale al cimitero, che bel pensiero（`ch10 christmas at the cemetery.md`），3,564 词，**12 块**。
- R1：独立子代理只读 `text/ch10_capitolo_8_natale_al_cimitero_che_bel_pe.txt`，8 条；主会话复验 8/8 锚点。
- R2：修后 `review/ch10/2-machine.json` `verdict: ok`；**12 块 / 32 片段、查无 0**；`quote_long 0`、`struct_bad 0`、`empty_quote 0`、`keyword_bad 0`、`cjk_low 0`、`template 0`、`keyword_long 0`、`hole 0`。
- 覆盖：R1 的 8 条全部有漏/只覆盖一半（其中 2 条整幕缺：棺落落土、铁锹问话），**已全部修**；提示 0；假红 0。
- 词数建议 6–11 块，本块 12（>建议但 ≤15 硬限；不阻断）。

## R4 逐块对应

| 块 | 引语词数 | 中文对应引语 | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 53 | ✓ 她跑向底层墓园，被 Aiden 的絮叨与 Sophia 的威胁目光挤着、不敢退缩，蹲到够高的墓碑后躲开主楼视线 | ✓ 她跑/躲 | 通过 |
| 2 | 70 | ✓ 雾中两臂抓腰后拖，她跌进窄木棺；戴黑面罩的人俯身，小手与腕上蓝橡皮筋抓住棺盖封死 | ✓ 被拖、被封 | 通过 |
| 3 | 49 | ✓ **新增** 木棺坠入深穴撞底；她在恐慌中尖叫；重土从上方落、渗进木板缝开始覆盖她 | ✓ 棺落、她叫 | 通过（新增） |
| 4 | 45 | ✓ 恐慌涌来，她试深呼吸、气却 refuses 下肺而堵在喉咙；心跳如疯鼓盖过一切 | ✓ 她呼吸 | 通过 |
| 5 | 50 | ✓ 醒来几分钟，意识拒绝回现实、说不出一个字，像从外旁观自己的空脸，恐惧仍在 | ✓ 她解离 | 通过 |
| 6 | 47 | ✓ 她费力把眼睛从天花板移向他：他脸绷、发乱、沾泥，喘得像跑过又挖空最后一口气 | ✓ 她看他 | 通过 |
| 7 | 42 | ✓ **新增** Damien 说见蒙面人手持铁锹；她追问、他答脸完全遮住，听见他来就逃 | ✓ 他见/答 | 通过（新增） |
| 8 | 50 | ✓ Esme 低声念 Sophia；Damien 反问是不是觉得是她；又引 Logan 说 Sophia 不舒服待洗手间，并拿美甲/不弄脏鞋替她开脱 | ✓ 她疑、他转述 | 通过 |
| 9 | 68 | ✓ 她贴窗揉眼，确认外面有人；黑卫衣与兜帽遮脸，那人正站在 Ellie 墓碑前；Damien 认定是想活埋她的人，弹起冲向门口 | ✓ 她见、他追 | 通过 |
| 10 | 37 | ✓ 他转头看向她，她指灌木：枝上挂着一小片深色布料；他弯腰解下、仔细端详 | ✓ 她指、他端详 | 通过 |
| 11 | 72 | ✓ 灌木积雪下黑色瘦猫；她裹进毛衣保暖；Damien 过敏打喷嚏、绝不让它上自己楼层；她以回二楼住相争，他让步让猫留房 | ✓ 她救/他让步 | 通过 |
| 12 | 64 | ✓ 抱着取名 Luna 的黑猫回房；Damien 僵住说对方是引他们离开、腾空她房间；床上还有一张纸条＋槲寄生＋同样的红蝴蝶结 | ✓ 她回房、他推断 | 通过 |

## R5 判定表

| 断言 | 证据 | 结论 | 档位 |
|---|---|---|---|
| 拖她的手臂从雾里来、向后拖；她跌进的是“窄木棺”而不是先落坑 | text :67 `Due braccia emergono dalla nebbia… mi trascinano all’indietro… cassa di legno` | 成立 | 通过 |
| 面罩是 `passamontagna nero`；腕上 `elastico blu`；手小 | text :67 | 成立 | 通过 |
| 棺先`cade nel vuoto`→`si schianta sul fondo`，尖叫后`Zolle pesanti di terra`才从上方落 | text :97–109 | 成立 | 通过 |
| 说有铁锹蒙面人的是 Damien，不是 Esme；脸被全遮、听见他来就逃 | text :244–250 | 成立 | 通过 |
| 替 Sophia 说不在场的来源是 `Logan mi ha detto` 的转述；“一天两次指甲”是 Damien 的说法 | text :253–? `Logan mi ha detto che per tutto il tempo è stata in bagno… due volte al giorno` | 成立 | 通过 |
| 窗前人影位置是 Ellie 墓前；`scattare come una molla`冲门前是 Damien | text :397–? `davanti alla lapide di Ellie`、`scattare come una molla verso la porta` | 成立 | 通过 |
| 猫是`gatto nero, scheletrico`（后确认 gatta 雌猫）；过敏的是 Damien；她说回`secondo piano`；他最终`D’accordo! Ma resta nella tua camera` | text :583–? | 成立 | 通过 |
| `Luna` 是 Esme 起的名；纸上 `Mezzanotte, sul tetto` 与 `Il conto da pagare inizia stanotte.`；`stesso fiocco rosso`；`Voleva che lasciassimo libera la tua stanza` 是 Damien 推断 | text :643–? | 成立 | 通过 |
| 章内日期为 12 月 21 日、距圣诞四天 | text 开头 `21 dicembre`、`Quattro giorni al Natale` | 成立 | 通过 |

## 分组计数

- **逐字**：12/12 块、32/32 片段、MISS 0；`chapter.sh` rc=0。词数 53/70/49/45/50/47/42/50/68/37/72/64，无 >100 的 ⚠️。
- **对应**：补 R1 的 8 条漏（整幕缺 2 条＋半覆盖 6 条）；`3-diff` 全表；提示 0；假红 0。
- **形态**：H1 ✅、导航 5 项 ✅、子项 4 项 ✅、无模板套话；块数 12 在硬限 2–15 内、超建议 6–11（提示）。
- **断言**：阻断 0；提示 0；假红 0。

## 已核实为正确（防误修）

1. 不是“Sophia 自己承认”：是 Esme 喊她名字、Damien 反问，再转述 Logan 的话；原文并无 Logan 本章出场作证。
2. 铁锹目击者是 **Damien**，且他说的是“`volto del tutto coperto`，我不认得”，没有说“我认得是 Sophia”。
3. 猫在救起当下是“gattino”，随后 Damien 说漏 `la gatta`（雌猫）才被 Esme 意识到；不改变事实。
4. “引他们离开房间”是 **Damien 的推断**（`Lo sapevo… ci siamo cascati in pieno` / `Voleva che lasciassimo libera la tua stanza`），不是纸条原话。
5. 猫名 `Luna` 是 Esme 自取的黑猫名，不是 Sophia、也不是本书他章的角色名；纸条落款是 `Mezzanotte, sul tetto`，未署名。
