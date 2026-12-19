# ch23 · T3 三对账（修前 → 修后）

- 章：`23. Capitolo 21 — Un dolce Natale`（`ch23 a sweet christmas.md`）；4,325 词，text 766 行。
- 修前：**12 块 / 15 片段**，块词数 33 / 40 / 35 / 53 / 61 / 38 / 22 / 32 / 43 / 52 / 34 / 34，旧 7 只有 22 词；旧 `chapter.sh` 通过。旧 12 块依次是 Scrooge 引文、Nathan 宣布杂役死讯、Gavin 尸体从屋顶坠落、把尸体锁进地下室、Nathan 记不起袭击者、Ava 想进警队、Gavin 叫 Ava 快逃、Nathan 仍信 Ava 气话非本意、Nathan 不想当学生代表、两人溜进三楼厨房做 Clootie Dumpling、三楼奢华与 `divisione sociale`、Ava 的“第一次”战栗。
- 修后：**15 块 / 26 片段**，块词数 **40 / 35 / 41 / 53 / 61 / 38 / 31 / 32 / 43 / 52 / 34 / 45 / 39 / 32 / 37**（全部 30–70 词；全部 ≤100 词）；`chapter.sh` rc=0、`2-machine.json` verdict ok。15 块在硬限 2–15 内；`block_target` 建议 8–14，本章为补 R1 事实多出 1 块（见下），机器 `block_count 0`。
- 改法：旧 1 Scrooge 引文让位（导航 `叙事手法` 仍说明其与威胁纸条互文的开篇作用）；旧 2、3 顺延为 1、2；旧 4–11 编号不变；新增 3（R1-2 纸条后半）、12（R1-5 请校长取消楼层隔等）、14（R1-7 八年告白）、15（R1-8 不在乎社会等级）；旧 7 改换截取的引语（补 `A quella dichiarazione...` 且控制为 3 句）、旧 12 扩为 13（补引 Ava 的 `Voglio che sia tu la mia prima volta`）。
- R1：独立子代理只读 `text/ch23_capitolo_21_un_dolce_natale.txt` 得 8 条（`review/ch23/1-suread.json`，9 relationships / 35 numbers），主会话逐条回源。旧 12 块缺 facts 2、5、6、7、8（纸条后半、请校长取消floor division、坚定重复 desire、八年告白、结尾 social rank 领悟）在 `## 精读` 的中文层/引语；修后 8/8 有块内证据。H1、5 项导航、4 子项、三档词汇未改。
- 说明：旧 1 的 Scrooge 引文仍有 H1 前的 `叙事手法` 说明，仍属原文正文；此次只把它从 `## 精读` 的编号块中撤下，为 15 块硬限腾位。旧 7 原来只见 `«Quando...` 至 `...arrivando…».` 22 词；新 7 的引语从 `Era sconvolto, Nate.` 开始（原句的开头引号在更前），中文层交代“Ava 来说遇见 Gavin”，并在三句内补上 `A quella dichiarazione...` 的寒意。

## 旧 → 新编号表

| 旧块 | 修前引语要点（text 行） | 新块 | 处置 |
|---|---|---|---|
| 旧 1 | Scrooge 问“将来之影”与“可能之影”（:13） | — | 让位；导航叙事手法仍说明其与纸条的互文，原文未删 |
| 旧 2 | `L’inserviente è morto...`，Nathan 原以为是 Gavin 主使（:31） | 新 1 | 引语原样不动 |
| 旧 3 | Gavin 尸体从屋顶坠落，不知为何在屋顶／是否被推（:34） | 新 2 | 引语原样不动 |
| — | 新增 R1-2 纸条后半 | 新 3 | 引 `:52`、`:55`、`:58` 三段：`Essere scoperti...`、`Ore 23:00, 25 dicembre.`、`Dove il suono del mare...` |
| 旧 4 | 大家同意把尸体锁进地下室（:76） | 新 4 | 引语原样不动 |
| 旧 5 | Nathan 记不起推他的人的脸（:79） | 新 5 | 引语原样不动 |
| 旧 6 | Ava 想进警队、当 detective（:124） | 新 6 | 引语原样不动 |
| 旧 7 | Gavin 叫 Ava 快逃、“lui stava arrivando”（:160） | 新 7 | 引语改截 `Era sconvolto, Nate.` 至 `arrivando…».` + `:163` 的寒意；3 句 31 词（原 22 词） |
| 旧 8 | Nathan 相信她的狠话只是气话（:220） | 新 8 | 引语原样不动 |
| 旧 9 | Nathan 不想扛学生代表的责任，只想当 Ava 的男友（:457） | 新 9 | 引语原样不动 |
| 旧 10 | 等到大家睡下，两人偷溜进三楼私人厨师的厨房做 Clootie Dumpling（:538） | 新 10 | 引语原样不动 |
| 旧 11 | 三楼奢华但校长不可能废除社会隔阂（:556） | 新 11 | 引语原样不动 |
| 旧 12 | Ava 想到“第一次”一阵战栗（:679） | 新 13 | 引语加 `:724`：`«Voglio che sia tu la mia prima volta», ripeto, convinta.`；3 句 45 词 |
| — | 新增 R1-5 请校长取消按楼层的等级制 | 新 12 | 引 `:592`、`:595`、`:598` 的第一句；3 句 39 词 |
| — | 新增 R1-7 Nathan 告白已爱八年 | 新 14 | 引 `:727` 的后一句、`:730`；3 句 32 词 |
| — | 新增 R1-8 Ava 懂他不在乎等级与贵族头衔 | 新 15 | 引 `:754`、`:757`；3 句 37 词 |

**形态：** 15 块全部 30–70 词、全部 1–3 句（按原句句末标点计，省略号不另计）。4 个新增块与 2 个改换引语块都取自原文逐字子串，` … ` 只连接原文分段；不是改写引语。其余旧块引语原样保留；全部原句编号 1–15 连续、26 个片段逐字核过。

## R1 八条 → 新块

| # | 素读事实（简） | 新块 | 本块中的证据（text 行） |
|---|---|---|---|
| 1 | 四人离开 Gavin 房后见其尸体从屋顶坠落；只知道在屋顶，不知是否有人故意推 | 2 | `Una volta usciti...`、`Il corpo di Gavin è precipitato dal tetto`、`non sappiamo perché era lì...`（:34） |
| 2 | 从 Gavin 衣袋里找到的皱纸写“被揭穿只是最容易的一部分”，且预告世界知道前还有更糟 | 3 | `Essere scoperti...`、`Ore 23:00, 25 dicembre.`、`Dove il suono del mare...`（:52、:55、:58） |
| 3 | Ava 说她来找 Nathan 时遇见慌乱的 Gavin；他催她逃，还说“他正在来” | 7 | `Era sconvolto, Nate. Mi ha detto di scappare, ha detto che lui stava arrivando…».`；`A quella dichiarazione da parte di Ava...`（:160、:163）；中文层明说 Gavin 是她先前遇见的对象 |
| 4 | 为做 Clootie Dumpling，两人等众人睡了，带 Ava/Jamie 在一楼食谱书找到、由 Ava 拍照的配方，溜进三楼私人厨师厨房 | 10 | `La cucina di Nathan...`、`abbiamo aspettato che tutti andassero a letto per sgattaiolare...`、`ricetta che io e Jamie... al piano terra e che io ho fotografato`（:538） |
| 5 | Nathan 的请求：请校长取消按楼层划分的等级制度 | 12 | `«Vorrei chiedergli di eliminare la suddivisione in piani».`、`il mio stomaco va sottosopra`、`modernizzare un po’ la scuola`（:592、:595、:598） |
| 6 | Ava 坚定重复，她希望自己的第一次是 Nathan | 13 | `«Voglio che sia tu la mia prima volta», ripeto, convinta.`（:724） |
| 7 | Nathan 告白他爱她，并说其实已爱了整整八年 | 14 | `«Io ti amo, raggio di sole», confessa. «In realtà, ti amo da otto lunghissimi anni».`（:730）；前句写他凑近、她的心加快（:727） |
| 8 | 结尾 Ava 明白 Nathan 从不在意她的社会等级，也从未在意她没有贵族头衔 | 15 | `Ma ora ho capito... rango sociale.`、`A lui non è mai importato... alcun titolo nobiliare.`、`A Nathan è sempre importato di me.`（:754、:757） |

## 引语与防误读（逐字、施事、词义）

- 新 3 的 `Essere scoperti...`、`Ore 23:00, 25 dicembre.`、`Dove il suono del mare...` 都是 Gavin 口袋里那张纸的字；不是旁白，也不是 Esme 或 Damien 的台词。`23:00, 25 dicembre` 是**纸条给的时间**（由 `Ore` 起），不是人物说“今晚 23 点”。地点仍是谜面，不能写成“海边已经确定”。
- 新 7 的 `Era sconvolto, Nate.` 是 Ava 对 Nathan 的转述（`Nate` 是称呼，不是主语）；`Mi ha detto di scappare` 的“他”指 Gavin。`lui stava arrivando` 的 `lui` 仍没有名字，不能替原文点名。为把旧块补到 30–70 词并保持 1–3 句，引语从 `Era` 开始；`Quando sono venuta a cercarti...` 留在同段前文、中文层已交代。`A quella dichiarazione...` 的主语是 Nathan 的寒意。
- 旧 12 → 新 13：`Un brivido... mi agito.` 是 Ava 的感受；随后 `«Voglio che sia tu la mia prima volta», ripeto, convinta.` 是 Ava 自己重复，不是 Nathan 的请求。中间原文 `Mi fermo, se non vuoi...` / `Non fermarti, ti prego` 的同意仍在下一段，且本块 `读者视角提示` 已提示；`prima volta in assoluto` 是她人生第一次，不是“第一次来三楼”。
- 新 12：`«Vorrei chiedergli...»` 是 Nathan 的请求，`A quelle parole` 是 Ava 的胃；`Nathan me ne aveva già parlato...` 是 Ava 的叙述，`modernizzare un po’ la scuola` 是他的先前说法。`eliminare la suddivisione in piani` 是取消按楼层等级，不是物理拆楼；下文 `il preside Osborn` 与“五十多年传统”说明并未实现。
- 新 14：`Sorride e si avvicina...` 写的是 Nathan；`«Io ti amo, raggio di sole»` 也是 Nathan 的告白，`raggio di sole` 是他给 Ava 的昵称，不是旁白。`In realtà, ti amo da otto lunghissimi anni` 不是改口，而是揭示早已存在的爱；后文 `Anche io ti amo...` / `Da otto lunghissimi anni` 是 Ava 回应的同一时间数，别写成 Nathan 单方面。
- 新 15：`Ma ora ho capito...` 的主语是 Ava；`rango sociale` 是社会等级，`titolo nobiliare` 是贵族头衔。`A Nathan è sempre importato di me` 是“他在乎我”不是“他不在乎”；preceding “non è mai fregato” 是“从不在意她的等级”，两句不能合起来读成“他什么都不在意”。
- 时间和空间：`25 dicembre, mezzanotte` 是章首 Nathan 段的定位（:28），`piano terra` 是地面层/一楼（:538），`terzo piano` 是三楼；`sotterranei` 是复数地下室。原文拼写按 `text/` 照录，`…` 只作分段标志，未添字。H1/导航保留的 Scrooge 行与 `## 本章词汇` 未改。

## 修后门禁

`bash scripts/chapter.sh "<ch23 md>"` **rc=0**：**15 块 / 26 片段 / 查无 0**；4,325 词；`block_target` 8–14（硬限 2–15，15 块在硬限内、比建议多 1）；块词数 40/35/41/53/61/38/31/32/43/52/34/39/45/32/37 全 30–70、全部引语 ≤100 词；15 块按句末标点计 3/3/3/3/3/3/3/3/3/2/2/3/3/3/3 句；`--json` 重生成 `review/ch23/2-machine.json` verdict ok（blocks 15 / segments 26 / segment_miss 0 / quote_long 0 / struct_bad 0 / empty_quote 0 / keyword_bad 0 / cjk_low 0 / template 0 / keyword_long 0 / hole 0 / block_count 0）。`review/ch23/4-verdict.md` 已写。

**块序更正**：`structure.py order` 首查报原句 13（:592 的 `Vorrei chiedergli...`）在原文里先于原句 12（:679 的 `Un brivido...`）。已把新 12（请求）与新 13（战栗）连同四子项整块互换并逐块重编号，内容未改；本文件上表、R1 表与防误读的“新 12 = 请求 / 新 13 = 战栗”为更正后编号。

第一次全书 gate 的文本层揪出原句 14 的关键词 `prima volta` 不在该块引语内（只在中文层），已把关键词改成引语内的 `in realtà`；重跑 `chapter.sh --json` 后 `bash scripts/gate.sh` GATE_RC=0，全文输出存 `review/2026-12-19-T3-gate-ch23.txt`。
