# ch27 · T3 判定表

- 章：`27. Epilogo 1`（`ch27 epilogue one.md`）；text `text/ch27_epilogo_1.txt`（219 行 / 1,729 词）。终稿 **15 块 / 19 片段**。
- R1 素读：独立子代理只读 `text/`，得 **8 facts / 10 relationships / 23 numbers**（`review/ch27/1-suread.json`）。8 条分别落到导航与块 1–3、块 4、块 9 读者提示＋导航、块 6、块 7、块 9 读者提示＋导航、块 13、块 15；Aiden 邀约与拒绝在块 10–12，读者提示补回每日至少五次来电等。旧 5 块只覆盖白化病、坦白、鬼魂、Aiden 消息与读信，缺一年后家庭反应、圣诞安排、承诺、小屋、敲门—捡纸顺序；终稿已补。详见 `3-diff.md`。
- R2/R3 机器值：`bash scripts/chapter.sh "<ch27 md>" --json > review/ch27/2-machine.json` 的 `verdict` 为 **ok**；blocks 15 / segments 19 / segment_miss 0 / quote_long 0 / struct_bad 0 / empty_quote 0 / keyword_bad 0 / cjk_low 0 / template 0 / keyword_long 0 / hole 0 / block_count 0 / words 1729 / block_target [3,5]。纯文本跑 `chapter.sh` **rc=0**：15 块 / 19 片段 / 查无 0；全部引语 ≤100 词。H1、导航 5 项、4 子项、`## 本章词汇` 三档完整。
- 形态：本章 1,729 词，`block_target` 建议 3–5、硬限 2–15；终稿 15 块与本书中位 15 相同，`block_count 0`。每块词数 **66 / 52 / 41 / 39 / 61 / 50 / 45 / 40 / 39 / 37 / 34 / 41 / 37 / 42 / 30** 全 30–70；按原句句末标点计句数 **3 / 3 / 2 / 3 / 3 / 3 / 3 / 3 / 2 / 2 / 3 / 1 / 3 / 2 / 2**，全 1–3。
- 门禁：单章 `chapter.sh` rc=0；整书 `bash scripts/gate.sh "<书目录>"` **GATE_RC=0**、**0 条阻断型**，全文 `review/2026-12-19-T3-gate-ch27.txt`。`review/ch27/3-diff.md`、`4-verdict.md` 已写，`review/2026-12-19-复核与修复指令.md` 的 ch27 段已追加。

## R4 逐块对应

| 块 | 词 | 引语要点（text 行） | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 66 | 一年后恋情公开；两种相反反应；母亲因 Monroe 成最快乐的人（:24、:27） | Esme 叙事；母亲兴奋，父亲一方待下块 | 通过 |
| 2 | 52 | 父亲不热情；Damien 与父断交；Esme 在旁支持每个决定（:27、:30） | 父亲冷淡；Damien 断交；Esme 支持 | 通过 |
| 3 | 41 | 母亲恢复旧习、施压；想照自己模子塑造；Monroe 让要求飙升（:33） | 母亲施压；Esme 受 | 通过 |
| 4 | 39 | 白化病是定义非判罚／缺陷；与周围不同；如月亮（:45） | Esme 自述身体与自我 | 通过 |
| 5 | 61 | 二楼房间逗 Luna；George Ariot 禁动物；大母猫整日游林、深夜归（:54） | Damien 陪猫玩；Esme 述 | 通过 |
| 6 | 50 | Damien 承诺不再发生、无人再敢伤害；Sophia 与 Logan 离开、转学、不再属于他们生活（:93） | Damien 许诺；Esme 听 | 通过 |
| 7 | 45 | 世界以为 Adam 失踪，她说他结束生命；Ellie 真相无人知；谎言吞噬她（:96） | Esme 向 Damien 坦白 | 通过 |
| 8 | 40 | 最初几个月不觉重；以为抛在身后；圣诞将至一切涌回（:102） | Esme 自述、避开目光 | 通过 |
| 9 | 39 | 这里满是鬼魂、此时更甚；留校会数日子、回想（:120） | Damien 对 Esme 说；提离开 | 通过 |
| 10 | 37 | Aiden 约玩捉迷藏；家境不好；Esme 说或许也想来（:162） | Aiden 发消息；Esme 转述、试探 | 通过 |
| 11 | 34 | 旅行是浪漫出逃、零戏剧；带 Aiden 会把小屋变成爱哭鬼收容所（:171、:174） | Damien 拒绝；Esme 听 | 通过 |
| 12 | 41 | “每两分钟”被打断；随时吻她的夸张玩笑（:177） | Damien 调笑；Esme 被弄倒、被挠 | 通过 |
| 13 | 37 | 门外走廊空的；关门半途停；弯腰捡折叠纸；心思已远（:201、:204） | Damien 拾纸；Esme 看见 | 通过 |
| 14 | 42 | 手失控颤抖；展开对折的纸；心撞肋骨；恶心（:216） | Esme 身体反应、动作 | 通过 |
| 15 | 30 | 艰难吞回感觉；大声读出印刷体：“去年圣诞…我还在这里，杀人犯”（:219） | Esme 读；信未署名 | 通过 |

## R5 判定

| 断言 | 原文证据（text 行） | 结论 | 档位 |
|---|---|---|---|
| 一年后（`Un anno dopo…`）恋情尽人皆知；母亲因 Monroe 姓氏“最快乐”；父亲一方冷淡 | :21、:24、:27，导航＋块 1–2 | 成立；母亲那半是 Esme 的观察 | 通过 |
| 母亲恢复施压，要求“每时每刻完美”；Esme 说她已失去对自己的权力 | :33、:36、:39，块 3＋读者提示 | 成立 | 通过 |
| 父亲不接受；Damien `tagliare del tutto i ponti`；Esme 在旁支持 | :27、:30，块 2＋导航 | 成立；父亲反对原因无原文 | 通过 |
| 白化病是 `ciò che mi definisce`，非 `condanna`／`difetto da mascherare`；喻为星海中的月亮 | :45，块 4 | 成立 | 通过 |
| Luna 是猫，Esme 在二楼房间；校规 `gli animali non sono ammessi alla George Ariot`；猫成长、林间游荡、深夜归 | :54，块 5＋读者提示 | 成立；不是学校许可 | 通过 |
| 圣诞：Esme 拒绝回自家；Damien 说留这儿、自己绝不回家；母亲至少每天五次来电，他不接；不会与父同住哪怕受酷刑 | :60、:63、:66、:72，导航＋块 9 读者提示 | 成立 | 通过 |
| Damien 保证去年的事不再发生、无人敢伤她、将来也如此；Sophia 与 Logan 已离开、转学、不再属于他们的生活 | :93，块 6 | 成立；是 Damien 的承诺 | 通过 |
| Esme 说外间只当 Adam 消失，她说他结束生命（`si è tolto la vita`），Ellie 真相无人知，谎言`mi stanno divorando` | :96，块 7 | 成立；应有归属，不是全知旁白 | 通过 |
| 最初几个月无重感、以为已背过；圣诞临近记忆重新浮起；`tutti e quattro` 都曾承诺 | :102、:105，块 8＋读者提示 | 成立 | 通过 |
| Damien 说学校满是鬼魂；留校 Esme 会数日子、回想；提议 `Andiamo via... Solo noi due`，再提山里 chalet | :120、:126，块 9＋读者提示 | 成立；`Troviamo` 是提议，木屋未订 | 通过 |
| Aiden 发消息约“我们”玩捉迷藏，并透露家中情况不好；Esme 说 `Magari` 想带他；Damien 连说 `No, no e poi no`，拒绝 | :162、:165、:168、:171，块 10–12 | 成立；Aiden 未同行 | 通过 |
| “fuga romantica”、`zero drammi`；`ogni due minuti` 是夸张玩笑；之后他与 Esme 嬉闹、挠痒 | :171、:177、:180–:186，块 11–12＋读者提示 | 成立；不是计时或正式邀请 | 通过 |
| 敲门后开门，走廊空；关门半途停住；弯腰捡折叠纸；关门时心思已远 | :201、:204，块 13 | 成立；无人入室，纸在门外 | 通过 |
| 纸 `ripiegata in due`；`spiego la carta` 是展开；手抖、恶心先于读；`stampatello`；读出：“So cos’è successo il Natale scorso. Io sono ancora qui, assassini.” | :216、:219，块 14–15 | 成立；作者未署名，不补“大写字母”或寄信人 | 通过 |
| 开篇题词来自狄更斯《圣诞颂歌》，是 Scrooge 说活在 Past／Present／Future 三位精灵里，不是“过去之灵”的结尾题词 | :12，导航＋`Un anno dopo…` | 成立；旧导航误写已改 | 通过 |
| 终稿 15 块 / 19 片段，词数 66/52/41/39/61/50/45/40/39/37/34/41/37/42/30 全 30–70；句数 3/3/2/3/3/3/3/3/2/2/3/1/3/2/2 全 1–3；`chapter.sh --json` verdict ok | `review/ch27/2-machine.json` | 成立 | 通过 |

## 已核实为正确（防误修）

1. `Un anno dopo…` 是章首时间跳跃；块 1 为三句上限把它放在 `为什么这样写`（分析层仍引），未删原意。母亲“最快乐的人”用的是 `sembra`，父亲那半在下句，不是两段矛盾。
2. `il padre di Damien` 反对恋情，`tagliare del tutto i ponti` 是 Damien 做的决定；`A detta sua... molto tempo prima` 在他看来早就该断交。原文未说父亲为何反对。
3. 白化病句是 Esme 第一人称的自我定义，不是医学诊断；`la luna` 同时是星海明喻与她被叫的 Luna；猫后来叫 Luna／Lunetta，两处别混。
4. Esme 对她母亲的权力是 `ha perso quel potere su di me`，不是母亲不再施压；`Pretende che io sia perfetta in ogni momento` 仍在。三档词表与 H1、导航、4 子项未改。
5. 圣诞安排与电话在导航／块 9 读者提示：Esme 说 `Neanche per sogno`；Damien 说 `Allora resteremo qui. Di certo io a casa non ci torno.`；母亲至少每天五通，他不接，不能同父住哪怕受酷刑。不要补成她同意回家。
6. `Troviamo uno chalet in montagna...` 是仍在提议中的计划；没有到达小屋，也没有 Aiden 同行。`Lunetta` 是猫。`zero drammi` 与“每两分钟”是 Damien 的玩笑，不可写成实际计时。
7. Sophia 与 Logan 的边界只在 `se ne sono andati, hanno cambiato scuola e non fanno più parte della nostra vita`；不添加“永远消失”。`Tutti e quattro l’abbiamo promesso` 在 :105 的下一段，未进块 8 引语，只在读者提示；不要把谁的承诺归成旁白确认。
8. Esme 的坦白包含 `abbiamo solo sotterrato tutto`（:96，见块 6 读者提示）；`si è tolto la vita` 是她的用词，原书上一章是 Adam 自己仰面跌下。请勿把它改成“书里证实他自杀”。`nessuno ha la minima idea` 是 Ellie 的真相，不是 Adam 的。
9. Aiden 消息只是邀请；`Magari...` 是 Esme 的试探，`Mi ha confidato` 是她转述 Aiden 的话；Damien 的拒绝是原话 `No, no e poi no. Non ho alcuna intenzione di portarmi dietro Aiden`。他家境不好不是 Damien 拒绝的原因陈述，只是 Esme 的不忍。
10. 敲门的是谁未写；开门后 `il corridoio è deserto`。Damien 在门外弯腰捡纸，`mente già altrove`；`spiego la carta` = 展开，`ripiegata in due` = 对折；读信在块 15，`assassini` 是信里的称呼，不是旁白判决，也不可断定寄信人。
11. 旧导航误语“过去之灵的结尾题词”“两个女孩都决定不回家”“城堡与钟声”已删/改正；原文没有这些说法。导航现在只写有据内容。
12. 15 块与本书中位 15 一致、硬限内；15 块低于每千词 2–4 的泛建议（1729 词→约 3–7 块），但本书 28 章取中位 15 的同类书判据优先；`chapter.sh` 的 `block_target [3,5]` 只作提示、无 `block_count` 阻断。不得为压到 3–5 而删 R1 八条。
