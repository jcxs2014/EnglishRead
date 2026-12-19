# ch22 · T3 三对账（修前 → 修后）

- 章：`22. Capitolo 20 — Dicevano: il Natale più tranquillo di sempre`（`ch22 the quietest christmas ever.md`）；2,438 词，text 295 行。
- 修前：**8 块 / 9 片段**，块词数 32 / 37 / 55 / 39 / 44 / 51 / 42 / 40，`block_target` 4–8；旧 `chapter.sh` 通过。旧 8 块依次是 Esme 惊问、Ellie 复仇推断、厨房找酒、红笔旧书、巨响、雪中认出 Gavin、纸条开头三句、Damien 的校园凶手结论。
- 修后：**8 块 / 9 片段**，块词数与块号均不变（全部 30–70 词、全部 ≤100 词）。本章 `block_target` 4–8，已在上限的 8 块不新增；**只补中文分析层，不改引语、H1、导航或词汇表**。修改后的 `chapter.sh` rc=0、verdict ok。
- R1：独立子代理只读 `text/ch22_capitolo_20_dicevano_il_natale_pi_tranqu.txt` 得 8 条（`review/ch22/1-suread.json`，10 relationships / 15 numbers），主会话逐条回源。旧 8 块的主干在，但“先进一楼 Ava 房没人”“百分之百确定／最后一次在一楼食堂”“雪里先误认垃圾袋再辨四肢”“Nathan 抓腕、两指颈动脉、Ava 说 È morto”“Ava 看见口袋、Esme 抽湿纸、纸条约会时间地点”“Nathan 说有人推、一楼学生涌出、逐脸扫视”等**未在 `## 精读` 落地**；修后 8/8 有原文证据（其中新增句子用 inline 原文或中文承载，见下表 text 行）。
- 本表不重写引语；旧块与新块编号一一对应。原文引用位置行号是 `text/` 行号。

## 旧 → 新编号表

| 旧块 | 修前引语要点（text 行） | 新块 | 处置 |
|---|---|---|---|
| 旧 1 | Esme 惊问连 Nathan、Ava 也经历这些（:31） | 新 1 | 引语原样不动；`为什么这样写` 补 `24 dicembre, 20:00` 的时间定位（:25） |
| 旧 2 | Damien 说不论是谁，必与 Ellie 去年圣诞有关（:34） | 新 2 | 引语原样不动 |
| 旧 3 | 路过厨房 Damien 翻柜找酒、找不到，后用“看有没有水”遮掩（:64、:70） | 新 3 | 引语原样不动；`读者视角提示` 前补两人先去一楼 Ava 房间、Damien 只说 `«Qui non c’è»` 就关门（:55、:61） |
| 旧 4 | 书属于 inserviente，红笔划线与四人的纸条相似（:124） | 新 4 | 引语原样不动；`读者视角提示` 补 `cento per cento` 追问、`«Sì, sicuro»` 的回答及 Gavin 朝 `mensa del primo piano` 走（:139、:142、:148） |
| 旧 5 | 可怕巨响、墙震、东西坠地、旁人脸白（:157） | 新 5 | 引语原样不动；`读者视角提示` 补 `Gavin Murray – Non entrare` 的门、Nathan 与 Ava 已在翻找、雪里由 `sacco dell’immondizia` 的误认到分辨腿／臂／工作夹克（:79、:91、:172） |
| 旧 6 | 雪灌鞋、冲下台阶、一秒认出毁容的 Gavin（:190） | 新 6 | 引语原样不动；`读者视角提示` 补 Nathan 按住 `polso`、Damien 用 `due dita` 探 `carotide` 却 `non trovo alcun battito`、Ava 替他说 `«È morto»`（:202、:208、:211） |
| 旧 7 | 纸条开头三句：“将来之影”、做过的事不可改变、藏久必被找到（:265） | 新 7 | 引语原样不动；`读者视角提示` 补 Ava 先见 `tasca dell’inserviente` 有东西、Esme 从 `giacca da lavoro` 外袋抽湿纸朗读；并引信的后半 `Vi sbagliavate...` 至 `Ore 23:00, 25 dicembre. Dove il suono del mare...`（:256、:259、:265） |
| 旧 8 | Damien 低语可能是任何人，凶手就在学校、是被困的同学之一（:295） | 新 8 | 引语原样不动；`读者视角提示` 补 Nathan 退一步说 `Qualcuno lo ha spinto. Qualcuno lo ha scaraventato giù`、Damien 接话“同一追猎者”、一楼学生涌出、他逐脸扫视后才说 `Potrebbe essere stato chiunque`（:271、:274、:286、:292） |

**无新增或删并引语块**：旧 1–8 → 新 1–8；`原句 n` 连续，9 个片段的原文字符串未改。新增内容全部是中文层（必要处附逐字 inline 原文），不冒充引语。

## R1 八条 → 新块

| # | 素读事实（简） | 新块 | 本块中的证据（text 行） |
|---|---|---|---|
| 1 | 12 月 24 日 20:00，Esme 随 Damien 下楼，惊问谁会如此恨他们四人；Damien 说对方知道去年圣诞 Ellie 的事 | 1、2 | `24 dicembre, 20:00`（:25）；`Esme mi segue giù per le scale... Chi può avercela così tanto con noi quattro?`（:31）；Ellie 与复仇推断（:34） |
| 2 | 两人先查一楼 Ava 房间没人；路过厨房 Damien 翻找酒精未果，事后向 Esme 谎称在看有没有留下的水瓶 | 3 | `Qui non c’è` 关门（:55、:61）；`Quando passiamo davanti alle cucine...` 找酒与 `bottiglietta d’acqua` 谎言（:64、:70） |
| 3 | 重物碎裂般巨响后，两人到一楼走廊尽头 `Gavin Murray – Non entrare` 的门，Damien 不敲门推开；Nathan 与 Ava 正在翻找 | 5（引语；补叙见 4） | 巨响声（:73、:157）；门牌与“没敲就推开”（:79、:85，中文补入块 5）；`Nathan e Ava frugare`（:91） |
| 4 | Nathan 出示清洁工的《Un canto di Natale》，红笔划线似四人纸条；Ava 断言是他；Damien 追问是否 `cento per cento` 确定，Nathan 答 `Sì, sicuro`，说最后见他正去一楼食堂 | 4 | 书与划线（:121、:124）；Ava 的 `Deve esserci lui dietro`（:127）；`Sei sicuro al cento per cento...` → `Sì, sicuro`（:139、:142）；`mensa del primo piano`（:148） |
| 5 | 走廊巨响后四人冲出正门，暴风雪里先误认黑色轮廓为垃圾袋，细看分辨腿、臂、工作夹克 | 5 | `portone d’ingresso`、`sacco dell’immondizia`、`una gamba, di un braccio e di una giacca da lavoro`（:169、:172） |
| 6 | Damien 跪下认出毁容的 Gavin；Nathan 按住他的手腕阻止翻动；Damien 两指按颈动脉无脉搏，Ava 替他说“他死了” | 6 | `un solo secondo per riconoscerlo`（:190）；`mi blocca il polso` 与 `«Non toccarlo...»`（:202）；`due dita sulla carotide`、`non trovo alcun battito`（:208）；`«È morto», dice Ava`（:211） |
| 7 | Ava 看见清洁工口袋有东西；Esme 从外袋抽出折起湿纸并读信：被揭穿只是容易部分、`Ore 23:00, 25 dicembre`、海声被罪托起之处 | 7、8 | `tasca dell’inserviente`（:256）；`dalla tasca esterna un pezzo di carta ripiegato`（:259）；纸条全文从 `Queste sono le ombre...` 到 `...avete fatto`（:265） |
| 8 | Nathan 说 Gavin 是被推下、不是自己跳；Damien 认为是同一迫害者灭口；一楼学生涌出，Damien 逐脸扫视后认定凶手在校园 | 8 | `Qualcuno lo ha spinto...`（:271）；`la stessa persona che ci sta perseguitando`（:274）；`Gli altri studenti del primo piano`（:286）；`I miei occhi scivolano su ciascuno...`（:292）；结尾块引语（:295） |

## 引语与防误读（逐字、施事、词义）

- `24 dicembre, 20:00` 与 `Un giorno al Natale` 是原独立的日期／章节定位行（:25、:28），不是人物台词，不能加引号说成 Esme 说的；`Esme mi segue...` 的 “mi” 是 Damien。`Chiunque ci sia dietro...` 是 Damien 对 Esme 说的推断，`sa` 的宾语是 Ellie 那件事与他们扮演的角色。
- 旧 3 `Quando passiamo davanti alle cucine` 的 “我们”是 Damien 与 Esme；先看 Ava 房没人是块外的 :55–61，不能把 `Qui non c’è` 说成 Ava 的台词。`scatto d’istinto` 的主语是 Damien；`bottiglietta d’acqua` 是他对 Esme 的谎，不是真在找水。`non trovo nulla` 的主语是 Damien。
- 旧 4 `sfoglia...`、`Guardate qui` 都是 Nathan；`Deve esserci lui dietro` 是 Ava 的推断，不是旁白定论。`cento per cento` 是 Damien 问 Nathan 是否百分百确定，`Sì, sicuro` 是 Nathan 的答；`L’ultima volta...` 也是 Nathan 说，`mensa del primo piano` 是一楼食堂，不是“一楼学生食堂”。`Gavin Murray – Non entrare` 是门上的牌子。
- 旧 5 `Un suono orribile...`、`Qualcosa precipita...` 是听见／看见，不是先看见尸体；`non è stata una mia allucinazione` 是 Damien 看同伴的脸后的话。`Nathan e Ava frugare` 是 Damien 推门后的发现。雪中 `sacco dell’immondizia` 是 Damien 的**最初误认**，后文才辨出 `una gamba, di un braccio e di una giacca da lavoro`；`portone d’ingresso` 的“门口”不是教室门。
- 旧 6 `Con la neve...` 的主语是 Damien；`mi basta un solo secondo per riconoscerlo` 的 `lo` 是 Gavin。抓手腕的是 Nathan（`mi blocca il polso`），不是 Damien 抓 Nathan；检查颈动脉的是 Damien（`gli appoggio due dita sulla carotide`），`non trovo alcun battito` 是他；`«È morto», dice Ava` 是 Ava 见他失语后替他说出，不能写成 Nathan 宣布。
- 旧 7 `Queste sono le ombre...` 是 Esme 读出的信；`Vi sbagliavate` 起至 `...avete fatto` 的原句是同一张纸条的后半，不是旁白，也不要从别处补字。`Ore 23:00, 25 dicembre` 是纸条给的时间；`Dove il suono del mare è cullato dal peccato di ciò che avete fatto` 是地点谜面，原文未说具体地点、也不等于“海边”；`tasca dell’inserviente` 是 Ava 先看见的；`dalla tasca esterna` 抽出的是 Esme。
- 旧 8 `Potrebbe essere stato chiunque` 是 Damien 压低声的独白；`L’assassino è in questa scuola` 是他脑中越来越清楚的念头。`Qualcuno lo ha spinto. Qualcuno lo ha scaraventato giù` 是 Nathan 退一步后说的推断，不是旁白事实；`la stessa persona` 是 Damien 接话的推断，`Gavin ... messo a tacere` 是他“知道太多”的猜测（:283），本章没有证人证实。`del primo piano` 是“一楼的学生”（:286），不是“一年级”；`compagni rimasti bloccati` 与暴雪停航相连（:223）。
- 原句逐字、重音与标点按 `text/` 照录：`un sacco dell’immondizia`、`due dita sulla carotide`、`non trovo alcun battito`、`È morto`。新增 inline 原文只放在中文说明里，不是新引语，不改变 `原句` 编号；没有把块外上下文塞进引号冒充原句。

## 修后门禁

`bash scripts/chapter.sh "<ch22 md>"` **rc=0**：**8 块 / 9 片段 / 查无 0**；2,438 词；`block_target` 4–8，8 块在建议内（硬限 2–15）；块词数 32/37/55/39/44/51/42/40 全 30–70，全部引语 ≤100 词；`--json` 重生成 `review/ch22/2-machine.json` verdict ok（blocks 8 / segments 9 / segment_miss 0 / quote_long 0 / struct_bad 0 / empty_quote 0 / keyword_bad 0 / cjk_low 0 / template 0 / keyword_long 0 / hole 0 / block_count 0）。H1、5 项导航、4 子项、三档词汇未改；`review/ch22/4-verdict.md` 已写。
