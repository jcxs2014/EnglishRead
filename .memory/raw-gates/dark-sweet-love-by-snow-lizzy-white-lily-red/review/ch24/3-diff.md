# ch24 · T3 深审差分

- 章：`24. Capitolo 22 — Natale sotto la luna`（`ch24 christmas under the moon.md`）；text `text/ch24_capitolo_22_natale_sotto_la_luna.txt`（583 行 / 4,325 词）。
- 修前：**13 块 / 15 片段**；15 片段均由原句逐字。旧词数 44/37/41/41/35/32/38/67/44/36/33/36/68；旧 1–13 依次为“雾夜墓园＋纸条→三米黑斗篷镰刀→Nathan 是灵魂延伸→气阻/命运悬崖→酒是虚假救赎→Esme 插管→惊醒→违约上屋顶→屋顶拥抱→初见当晚看作两个月亮→父亲以毁她逼分手→几乎说爱/咬唇→结尾新歌”。
- R1：独立子代理只读 `text/`，得 **8 facts / 10 relationships / 27 numbers**（`review/ch24/1-suread.json`）。旧 13 块缺 R1-2 的碑文年份与“只剩两年”、R1-3 的“一年”与 `sull’orlo` 的自我判决、R1-4 的 `una e ventisette` 与手穿雾、R1-5 的学校/汗/只穿内裤、R1-6 的 Aiden 热可可、午夜屋顶、只穿内裤冲上楼与以为她死、R1-7 的自我击打/恨意/原谅、R1-8 的“整夜”和月亮的对照。
- 改法：**15 块 / 55 片段**。所有新增/改换引语均为原文逐字子串，` … ` 只连接原文分段；不译文改词。旧 1 加 `24 dicembre, 23:00 … Un giorno al Natale …`（44→53 词）；旧 2 删 `Anzi, sarebbe più esatto dire che fluttua.` 接 `Sei tu lo Spettro...`；旧 3 的“灵魂延伸”让位给碑文（新 3）；旧 4 只保留 `Non c’è bisogno... precipizio`（新 4 末尾）；旧 5 的首句扩入 `È l’alcol, vero? …`（新 5）；旧 6 的第二句扩入死亡宣告与穿雾（新 7）；旧 7 加梦醒温度与只穿内裤（新 8）；旧 8 并入 Aiden 可可（新 9）；旧 9 扩为 304 的汗、310 的拥抱、319 的“以为你死”（新 11）；旧 11 延至父亲“不是第一次”（新 13）；旧 12 只取四句刻薄话、实伤和 `Stavo per dire amore`（新 14）；旧 13 取前句与新歌/暗天（新 15）。旧 10（初见那晚看作两个月亮）与旧 3 的完整“灵魂延伸”让位；新 12（原谅提问）是新块。旧 13→15 不是机械搬块，所有中文也按新句重写。
- 总览版式未改：H1、5 项导航、4 子项、`## 本章词汇` 三档 17 词条；没有删正文源文。

## 旧 → 新

| 旧 | 新 | 处理 |
|---|---|---|
| 1 | 1 | 原文前加 `24 dicembre, 23:00 … Un giorno al Natale …`（只加时间/临晨定位），旧 44 词全部保留 |
| 2 | 2 | 删 `Anzi, sarebbe più esatto dire che fluttua.`；接 `Sei tu lo Spettro del Natale futuro?` |
| 3 | — | 旧 3 的“灵魂延伸”退场；新 3 是墓地中央＋两座碑＋只剩两年的第一问 |
| 4 | 4 末 | 只留 `Non c’è bisogno che lo spirito parli... un precipizio` |
| 5 | 5 | 旧 5 首句 + 原文 `È l’alcol, vero? … A portarmi via...` 扩出自我判决 |
| 6 | 7 | 旧 6 的 `Un tubo...` 起，补死亡宣告、穿雾手 |
| 7 | 8 | 旧 7 首句＋梦醒被汗＋只穿内裤冲去找 Esme |
| 8 | 9 | 旧 8 首句＋Aiden 热可可＋Aiden 说他已睡 |
| 9 | 11 | 旧 9 的拥抱＋“以为你死”＋304 的汗／boxer 原句 |
| 10 | — | 旧 10 的“两个月亮”退场；暗夜恋月由新 15 末句回收 |
| 11 | 13 | 旧 11 越出“不是第一次”＋他说伤人的话逼她恨 |
| 12 | 14 | 旧 12 保留四句刻薄话、实伤与 `Stavo per dire amore` |
| 13 | 15 | 旧 13 取新歌和暗天原句；前加 `Restiamo... tutta la notte` |

## R1 → 块内证据

| R1 | 新块 | text 行 | 引语要点 |
|---|---:|---|---|
| 1 | 1、2 | 46、52、55 | `24 dicembre, 23:00`、雾/纸条、巨影与幽灵提问 |
| 2 | 3 | 70、82–100 | 墓地中央、`Nathan Monroe 2009-2028`、`Nathan morirà tra soli due anni?` |
| 3 | 4、5、6 | 115–139、154、160–166 | `Damien Monroe 2009-2027`、`Io… morirò tra un anno?`、`È l’alcol, vero?`、抓空 |
| 4 | 7 | 196、211、229 | `Ora del decesso: una e ventisette`；`Allungo le mani...` 穿过 `fumo` |
| 5 | 8 | 244、253、268 | `Spalanco gli occhi...`、被子湿透、只穿 `boxer` 冲出门 |
| 6 | 9、10、11 | 283、286、289、292、304–319 | 守约未锁门、Aiden 热可可、午夜屋顶、damien 满身汗、`pensavo fossi morta` |
| 7 | 12、13 | 430、466–475、487、499 | 原谅与想听真相、`Se mi avesse solo picchiato...`、`cattiverie... odiassi` |
| 8 | 14、15 | 502–535、577、583 | `Stavo per dire amore`、`Restiamo... tutta la notte`、新歌与暗夜恋月 |

## 防误读

1. `23:00` 是条子约 Damien 的 hora，不是到墓碑的时刻；`24 dicembre, 23:00` 与 `Un giorno al Natale` 都在原文 46 前。`23:00` 后省略号连接不同原文句，不是原文本来就写在同一句。
2. 幽灵没有回答 `Sei tu lo Spettro del Natale futuro?`；下一句已是 `Ci fermiamo...`。原文只写它三米高、悬浮、黑斗篷、镰刀；Damien 的猜问不是叙述者确认。`Dalla coltre... verso di me` 的 `me` 是 Damien。
3. 两块碑相邻：Nathan `2009-2028`（“只剩两年”），Damien `2009-2027`（“一年内”）；生卒年是碑上原文，不是旁白预言已实现。`Io… morirò tra un anno?` 是 Damien 的恐惧自问，不是医生宣告。
4. `«È l’alcol, vero? … A portarmi via...` 由 Damien 自问，`L’alcol` 句是 `mentre` 意识流；`una e ventisette` 是医生宣布的死亡时间（1:27），不是 13:27。`Un tubo` 是呼吸机，`cavi... braccia` 是患者；手穿 `fumo` 是梦境的触觉。
5. `Spalanco...` 的 `io` 是 Damien：他原以为是恶梦，坐起时把呼吸机、Esme 的尸身全记住。`Le coperte... sudore` 是被子和他自己的，不是 Esme 的；`solo... boxer` 是他冲出去。
6. 先说 `sono rimasta chiusa a chiave`？原文新 9 首句是 `So bene di aver promesso a Damien che sarei rimasta chiusa a chiave nella mia stanza.` 的时间已过；前半夜其实同 Aiden 喝热可可。`Aiden` 不是 Damien；`si era già messo a letto` 是 Aiden 说 Damien，不是 Aiden 睡。
7. `cornicione del tetto` 是屋顶檐边，`coperta del piumone` 是大号羽绒被；`mezzanotte` 是刚过，不是 `23:00` 的重复。`domani ci attende l’ultima prova` 的 `ci` 是 Esme 与自己，不是已发生。
8. `Damien è a torso nudo` 是 304 行原句；`ritmi frenetici` 之后省略号接着 310 的 `Prima che possa...`，被删的 `come se avesse corso...` 只是比喻。`Pensavo fossi morta` 的 `pensavo` 是怕她死，不是她真死。
9. `Mi ha detto che se non mi fossi allontanato da te, ti avrebbe rovinata.` 的主语是 Damien 的父亲；这是条件句，不是已毁。`Se mi avesse solo picchiato...` 是“尽管他打了我”含蓄承认；`Non sarebbe stata certo la prima volta` 是旧日也有伤害。`cattiverie... odiassi` 是他故意说狠话的动机。
10. `quattro frasi crudeli` 是 Esme 对 Damien 的指责；`Mi hai fatta stare malissimo...` 是 Esme 的第一人称，`Stavo per dire amore` 也是她。`amore` 不是 `ti amo`，原文未让她把完整句子说出。
11. `Restiamo... tutta la notte` 是两人相拥整夜，不是性事描写。新歌是 `Damien inizia a canticchiare`；`un cielo oscuro... la amava...` 的 `la` 是暗夜所爱的月亮（上句原文），不是 Esme。`più di ogni altra cosa` 是暗夜对月亮而非宗教承诺。
12. 旧 1 `Un giorno al Natale`/`24 dicembre, 23:00` 是新加原文片段而非缀词；全部 55 片段已与原句逐字、原句号 1–15 连续；15 块词数 **53 / 39 / 51 / 63 / 37 / 44 / 56 / 58 / 59 / 47 / 65 / 32 / 40 / 34 / 61**，句末单位 **3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 3 / 2 / 2 / 3 / 3 / 3 / 3**（省略号不另计）。

## 门禁修复记录

- 第一次 `bash scripts/gate.sh "<书目录>"` **GATE_RC=1**，文本层唯一 ❌ 是 `⑫ structure.py anchor` 的 `凭空造词 1 处`：原句 4 关键词 `orlo di un precipizio` 的 `orlo`、原句 10 的 `ultima prova` 的 `ultima`，因为原文是 `sull’orlo` / `l’ultima`，机器按词项没锚到。**已把关键词改回原文带 apostrophe 的整串 `sull’orlo di un precipizio` 与 `l’ultima prova`**（未改引语）。
- 重跑 `bash scripts/chapter.sh "<ch24 md>" --json > review/ch24/2-machine.json` rc=0；再跑 `bash scripts/gate.sh "<书目录>"` **GATE_RC=0**，全文存 `review/2026-12-19-T3-gate-ch24.txt`。`2-machine.json` verdict ok：blocks 15 / segments 55 / words 4325 / segment_miss 0 / quote_long 0 / struct_bad 0 / empty_quote 0 / keyword_bad 0 / cjk_low 0 / template 0 / keyword_long 0 / hole 0 / block_count 0；`block_target` 8–14（硬限 2–15，15 在硬限内、比建议多 1）；`3-diff.md`/`4-verdict.md` 已写，待追加 fix-instr 并提交。
