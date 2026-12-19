# ch16 · T3 判定表

- 章：Capitolo 14 — La resa dei conti di Natale（`ch16 christmas reckoning.md`），4,304 词，**15 块 / 27 片段**。
- R1：独立子代理仅读 `text/ch16_capitolo_14_la_resa_dei_conti_di_natale.txt`，8 条事实；主会话按 start:end 逐字复核，8/8 成立（`review/ch16/1-suread.json`）。
- R2：`bash scripts/chapter.sh "<ch16 md>" --json > review/ch16/2-machine.json` 重生成：`verdict: ok`，blocks 15 / segments 27 / segment_miss 0；`quote_long 0`、`struct_bad 0`、`empty_quote 0`、`keyword_bad 0`、`cjk_low 0`、`template 0`、`keyword_long 0`、`hole 0`、`block_count 0`。
- 修前：旧 13 块 / 18 片段机器全绿，但 R1 对照 **2 条（2、7）已覆盖；1、3、5 只覆盖片段；4、6、8 完全无着落**。修后 8/8 落地；块词数 [39,35,44,41,54,30,32,36,42,48,49,37,64,59,32]（均 30–70 词）。建议 8–13，15 超建议、硬限 2–15 内。
- 形态偏离：第 **7 / 9 / 12 / 13 块**分别为 **4 / 4 / 7 / 4 句**（>3 句），其余 11 块 1–3 句。原因：原文短对话/字条句读极碎，块 12 的 `Mezzanotte.`（1 词）与 `All’ingresso del bosco.`（3 词）要保证 R1-5 的时间地点；块 16 其余均 30–70 词。已按词数优先取舍，在 `3-diff.md` 记录，不伪造句数。
- 形态：H1、导航 5 项、4 子项齐、词汇三档齐（例句来自 text）、`原句 1–15` 连续。未改词汇表/导航/H1。

## R4 逐块对应

| 块 | 词 | 中文对应引语 | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 39 | ✓ 即使偶尔走过墓园这一侧，也宁愿绕远，只为不站到她的墓碑前；但 Ellie 并不真正安息在这片泥土下：她的遗体从未被找到 | 她回避／她想 | 通过 |
| 2 | 35 | ✓ “我无法给这一切一个答案。我只知我的过错将追逐我余生，尤其因为：若当时有人在她身边，Ellie 也许真的能得救。” | 她的自责 | 通过 |
| 3 | 44 | ✓ Sophia 抓起附近断枝指向小猫；Esme 立刻蹲到 Luna 旁、轻抚她的背、示意她回去；Luna 有一瞬不愿留她独自一人，随后听了她 | Sophia 做／她护猫 | 通过 |
| 4 | 41 | ✓ “别装不知道！你们俩暗地里交往了几个月。……我以为只要把你吓得够狠、让你觉得自己一文不值，你迟早会明白，并离他远点。” | Sophia 说 | 通过 |
| 5 | 54 | ✓ 她目光不由自主落在 Sophia 手腕的蓝发圈；随后想起那个把她关进箱子、扔进坑的兜帽男人：“是你……是你把我重新锁进那只箱子、把我甩进坑里……”。 | 她看/回忆/指控 | 通过 |
| 6 | 30 | ✓ “那只是个玩笑：我只想把你吓得半死，好让你离 Damien 远点！现在别演得这么夸张！我想让你害怕，让你搞清楚自己的位置！” | Sophia 辩解 | 通过 |
| 7 | 32 | ✓ “我该提醒你我能让你父亲破产吗？……那些关于你的视频呢？……真想让我给大家看？……”“你想怎样就怎样。” | Sophia 威胁／Esme 回 | 通过 |
| 8 | 36 | ✓ “我不再忍受了。我不在乎你行为背后的原因、跟 Damien 有没有关系，我不再忍受了。”第一次，是她朝 Sophia 迈出一步 | 她的决定/动作 | 通过 |
| 9 | 42 | ✓ 暴风雪结束后去警察局；控告所有伤害她的人；“你们以为我会因恐惧而沉默，因为你们让我相信我没得选，但你们错了。” | 她宣布 | 通过 |
| 10 | 48 | ✓ 心里有一种数月未有的轻盈；自由得像终于挣断了禁锢她的隐形锁链；像飞机离跑道升空的亢奋 | 她的感受 | 通过 |
| 11 | 49 | ✓ Damien 坐在床沿、前倾、极温柔地挠小猫耳朵；Luna 蹭着他的制服裤打呼噜；他的语气是 Esme 从没听他使过的 | 她看见 | 通过 |
| 12 | 37 | ✓ 她把 Luna 放回地上、拿纸片打开。「你们有过选择。你们选择视而不见。今晚你们还有一次机会。别浪费。午夜。林边入口。」 | 她读信 | 通过 |
| 13 | 64 | ✓ 她确信出门去墓园前大衣口袋是空的；回来也一直把手插在里面。唯一近身的时机……“Logan！”上楼时他撞到她，随后装作无事直走；“一定是他。” | 她推理 | 通过 |
| 14 | 59 | ✓ Logan 坐在床上，惊讶站起，还没说话，Damien 一拳打在肚子上；随后俯身，掏出纸条凑到他鼻尖问：“是你把这张纸条放进 Esme 口袋？” | Damien 打／问 | 通过 |
| 15 | 32 | ✓ “是 Sophia！”Logan 一口气招了，“是她叫我趁没人注意塞进她口袋的！”Esme 和 Damien 迅速交换眼神 | Logan 招供／两人 | 通过 |

## R5 判定表

| 断言 | 证据（text 行号） | 结论 | 档位 |
|---|---|---|---|
| 时间是 `23 dicembre` / `Due giorni al Natale`；是 Elie 墓前，不是丧礼当天 | :16（章首句） | 成立 | 通过 |
| 她对 `cimitero` 这一侧本会 `preferivo allungare il giro`（宁可绕远），不是“走错路”；`Ma Ellie non riposa davvero sotto questa terra. Il suo corpo non è mai stato trovato.` 意即她的身体从未被找到，不是“还没下葬”或“复活” | :37–:40，块1 | 成立 | 通过 |
| 她对 Ellie 的“如果当时身边有人”是自责式虚拟（`si sarebbe… potuta salvare se avesse avuto qualcuno accanto`），不是陈述已证实的事实；`Non so dare una risposta` 不是“她已经有答案” | :52–:55，块2 | 成立 | 通过 |
| Sophia 抓起断枝 `lo punta contro la gattina`；她护的是 Luna `mi accovaccio…accarezzo…le faccio cenno di rientrare`——是猫，不是人；她抚的是背（`dorso`）不是脸 | :76–:79，块3 | 成立 | 通过 |
| `Voi due siete stati insieme di nascosto per mesi` 是 Sophia 的指控；她承认的是想用恐惧让 Esme 走。`nullità` 是“废物/一文不值”，`spaventata abbastanza` 不是“被吓得不再爱我” | :124–:130，块4 | 成立 | 通过 |
| 蓝发圈是 Sophia 手腕上的（`suo polso…elastico blu…stretto attorno alla pelle`）；`Quell’uomo incappucciato che mi ha rinchiuso nella scatola e buttato nella fossa` 是回想，不是当场抓到；`Sei stata tu a richiudermi…` 是 Esme 的指认。看见发圈到指认之间没有确认到脸 | :199–:226，块5 | 成立 | 通过 |
| `Era solo uno scherzo` 是 Sophia 的自辩（“只是个玩笑”），不是旁白定性；`spaventarti a morte` 是吓坏，不是“吓到死”；`qual è il tuo posto` 是“你的位置”，不是“你当选”。 | :262–:268，块6 | 成立 | 通过 |
| `far andare in bancarotta tuo padre` 是“让你父亲破产”的威胁，还没发生；`video che ho di te` 是她持有的视频；`Fai quello che vuoi` 是 Esme 的回话，不是她同意被威胁 | :367–:373，块7 | 成立 | 通过 |
| `non subirò più` 是“不再忍”，不是“不再道歉”；`Per la prima volta, sono io a fare un passo verso di lei` 的说话者是 Esme；她第一次“朝她迈一步”不是“跑向她” | :376–:379，块8 | 成立 | 通过 |
| 报警是 **暴风雪结束后**才去（`Quando finirà questa bufera di neve`），目前只是宣言；`Denuncerò te e tutte le persone…` 是日后方向，不是已经立案；`Per mesi avete contato sulla mia paura` 的“几个月”不是几天。`vi siete sbagliati` 是“你们错了” | :379–:385，块9 | 成立 | 通过 |
| `spezzato le catene invisibili` 与飞机升空是比喻；`catene` 是看不见的恐惧，不是实物；`mi sento libera` 是她的感受，不是脱罪 | :388–:403，块10 | 成立 | 通过 |
| 撞见地点是 Damien 房内；`Damien è seduto sul bordo del letto`，`grattare…le orecchie della gattina`，`un tono che non gli ho mai sentito usare prima`。猫是 Luna，但引语块里没写名字是上下文已有；不是 Damien 在公开宠猫 | :445–:451，块11 | 成立 | 通过 |
| 是 Esme 把 Luna 放回地上并拿纸片（`Rimetto a terra Luna…lo apro`）；`Voi avete avuto la possibilità di scegliere. Avete scelto di non vedere` 是信中对“你们”的指责。`Mezzanotte.` 是午夜；`All’ingresso del bosco.` 是林边入口，不是“林子里”或“花园门口” | :520–:535，块12 | 成立 | 通过 |
| `prima di uscire…non avevo niente nelle tasche del cappotto` 是她对出门前的回忆；手一直插在兜里是保温+证明无人放物的推理。`finta di nulla` 是 Logan 装没事，`Dev’essere stato per forza lui` 是她“必定是他”的推断，不是她看见过程 | :553–:571，块13 | 成立 | 通过 |
| `pugno in pieno stomaco` 是肚子一拳，不是脸；打人的是 Damien，不是 Logan。`tirando fuori dalla tasca il pezzo di carta` 掏的是纸条；`Hai messo tu questo biglietto nella tasca di Esme?` 是问句，不是 Logan 已供认 | :604–:631，块14 | 成立 | 通过 |
| `È stata Sophia!` 是 Logan 的供词；`Mi ha detto lei…senza che se ne accorgesse` 的 `lei` 是 Sophia（不是 Ava），意思是她叫他趁没人注意塞进 Esme 口袋。`occhiata veloce` 是交换一眼，不是说话；`Sophia.` 独词句是两人共同的结论 | :646–:649，块15 | 成立 | 通过 |
| 旧 4 保留 `Voi due…di nascosto per mesi`、`…avresti capito e saresti rimasta lontana da lui` 全句；旧 9/10 的 `aereo`、`tono che non gli ho mai sentito usare prima` 均未改词。删去的旧 5/6/7/8/11/12/13 不是 R1 所需的直接事实，原文字仍在 | 见 `3-diff.md` 重组表 | 成立 | 通过 |

## 分组计数

- **逐字**：15/15 块；27/27 片段；MISS 0；`chapter.sh` rc=0；块词数全 30–70；最长 64 词（<100）。
- **对应**：R1 8/8 落地（修前 3 全无、3 半缺、2 全有）；15 块按原顺序；R5 15 项全成立；伪造 0。提示型：块数 15 高于建议 8–13（硬限 2–15）、>3 句的 4 块（7/9/12/13：4/4/7/4 句），0 项阻断。
- **形态**：H1 ✅；导航 5 项 ✅；4 子项齐 ✅；`原句 1–15` 连续；`3-diff.md` 列新/旧映射；词汇、导航、H1 未改。
- **假红／误杀**：把 `Era solo uno scherzo` 留作 Sophia 自辩而非叙事事实；`Ti denuncerò` 读作将来宣言而非已报警；`Dev’essere stato per forza lui` 是 Esme 推断而非已见；`pugno in pieno stomaco` 是肚子一拳而非脸；`finta di nulla` 是 Logan 装没事，不是 Esme 假装；旧 4 的 `Paura` 与新 5 的 `elastico` 不混淆。

## 已核实为正确（防误修）

1. `23 dicembre` / `Due giorni al Natale` 是 12 月 23 日、两天后圣诞；`Capitolo 14` 是书内章号。
2. `Persino quando…passare da questo lato del cimitero, preferivo allungare il giro`（:37）是“即使偶尔经过这一侧，也宁愿绕远”；不是“把路走长”。`Ma Ellie non riposa davvero sotto questa terra` 与 `Il suo corpo non è mai stato trovato.`（:37–:40）＝她的遗体从未找到；不能译成“她没有死”。
3. `Non so dare una risposta…` `So soltanto che il mio errore mi perseguiterà…`（:52）是自责；`se avesse avuto qualcuno accanto` 是反事实虚拟。
4. `Afferra un ramo caduto…lo punta contro la gattina`（:76）是 Sophia 拿断枝指猫；`Mi accovaccio…le accarezzo piano il dorso…faccio cenno di rientrare` 是 Esme 蹲下摸**背**让猫回；不是她打猫。
5. `Non fare finta di non saperlo!`（:124）是 Sophie 的指责，`di nascosto per mesi`＝暗中交往数月；`se ti avessi spaventata abbastanza…nullità` 是她的解释；`saresti rimasta lontana da lui` 是让 Esme 远离 Damien。原句全在，没有把“在一起”变成已证实旁白。
6. `elastico blu` 蓝发圈在 **Sophia 腕上**（:199 `sul suo polso`）；`Senza rendermene conto` =不由自主。`Quell’uomo incappucciato…scatola…fossa`（:211）是她记忆；`«Sei stata tu a richiudermi in quella scatola e a scaraventarmi nella fossa…».`（:226）是指控。底线：没看到脸，凭的是发圈。
7. `Era solo uno scherzo`（:262）是 Sophia 的“只是玩笑”的辩解，不是叙事判断；`spaventarti a morte` 是“吓得半死”，`farti capire qual è il tuo posto` 是“认清你的位置”。`Ora non fare la drammatica!` 是“别演得那么夸张”。
8. `Devo ricordarti che posso far andare in bancarotta tuo padre?`（:367）是**威胁**；`video che ho di te`（:370）＝我手里的视频；`Fai quello che vuoi`（:373）是 Esme 打断，不代表她认输。`La interrompo` 的“我”是她。
9. `Per la prima volta, sono io a fare un passo verso di lei.`（:376）是 Esme 第一次朝 Sophia 迈步；`non subirò più` 是“我不再忍受”，不是“我不再道歉”。`credere Damien`? 不涉及。
10. `Quando finirà questa bufera di neve, andrò alla polizia.`（:379）是**将来**；`Ti denuncerò` 是“我会告发你”；`Denuncerò te e tutte le persone…` 与 `Avete pensato che sarei rimasta zitta…Ma vi siete sbagliati.` 皆是她说的。`Per mesi avete contato sulla mia paura` 的“几个月”不是几天。
11. `Rimetto a terra Luna, afferro il foglietto…lo apro.`（:520）：**把 Luna 放回地上**、拿、打开；读信的是她。`Voi avete avuto la possibilità di scegliere. Avete scelto di non vedere. Questa notte avrete un’altra occasione. Non sprecatela. Mezzanotte. All’ingresso del bosco.`（:535）逐字。`Mezzanotte` 是午夜不是正午；`all’ingresso` 是入口不是深处。
12. `prima di uscire per andare al cimitero non avevo niente nelle tasche del cappotto`（:553）是她出门前口袋没东西；`per ripararmi dal freddo` 与 `tenuto le mani affondate per tutto il tempo`＝手一直插在兜里；`L’unico momento in cui qualcuno si è avvicinato tanto` 是推理，不是她当场看见。`finita addosso` 是撞到身上；`finta di nulla` 是装没事；`ha tirato dritto` 直走；`Dev’essere stato per forza lui` 只是她的必然推断。
13. `Logan è seduto sul suo letto; per la sorpresa si alza in piedi ma non fa in tempo a parlare che Damien gli sferra un pugno in pieno stomaco.`（:604）——被打的是 Logan，出手的是 Damien；`pieno stomaco` 真胃部，不是脸。`tira fuori dalla tasca il pezzo di carta e sbattendoglielo a pochi centimetri dal naso`（:625）是威胁式的物证；`Hai messo tu questo biglietto nella tasca di Esme?` 是问句。`ti conviene dire la verità` 是威胁，不是已经招了。
14. `«È stata Sophia!», confessa tutto d’un fiato`（:646）是 Logan 的招供；`Mi ha detto lei di infilarglielo in tasca senza che se ne accorgesse!`（:649）的 `lei` 是 Sophia；`infilarglielo` 塞的是 **il biglietto（这一张）**。`Io e Damien ci scambiamo un’occhiata veloce. Sophia.` 是两人的眼神与单句结论；`Lo sapevo che c’era lei dietro tutta questa storia` 不是旁白已司法定论。
15. 旧10 的 `tono che non gli ho mai sentito usare prima`（:448）仍未变；`Sembra quasi… amorevole.` 是她的评价而非定语。旧9的 `catene invisibili` 是比喻（:403）。旧 11 的 `Se deve morire…` 段与旧 12 的 `sensazione amara` 虽让位，原文保留且未被写成假引语。
