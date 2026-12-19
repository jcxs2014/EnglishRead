# ch03 · R3 对账

R1：`1-suread.json`（独立子代理，只读 text，8 条；主会话复验 text[start:end]==anchor 8/8）

| # | R1 事实（text 原文） | md 侧 | 结论 |
|---|---|---|---|
| 1 | :37–43 `18 dicembre`、`Una settimana al Natale`、`Qui è morta una persona…frego i palmi sulla lastra.` | 原句1（:43）＋导航「圣诞前一周」 | 相符 |
| 2 | :82 `non c’è mai stato un cadavere…`；`:85` `Alcuni dicono che sia scappata nei boschi, altri sostengono che sia affogata in mare.`；至少每周两次上墓碑 | 原句3 有「无尸体」；人物弧线「每周仍去」；两种传言未单列块 | 相符＋提示（传言一句＝背景，不构成转折） |
| 3 | :148 `La sua famiglia è ricca da generazioni…quaranta per cento…`；`I miei genitori…`；雨中外套/友谊/柏拉图式 | 原句5（:148）、原句6（:154）完整覆盖财富、房产、佣人、园丁、厨师；雨中外套、柏拉图式未入块 | 相符＋提示（背景细节，取舍见下） |
| 4 | :322 `Il Natale scorso…scandalo…paparazzi…`；媒体风暴回不了家；与 Nathan、Damien、Esme 留校过节 | 原句7（:322）＋一句话概括 | 相符（paparazzi 一句未入块＝提示） |
| 5 | :241–266 `Non parte nessun traghetto?`…`Nemmeno uno`…`Lì fuori c’è l’inferno. Siamo costretti a stare qui, Ava. Insieme` | md 原无；**已补进导航「情感弧线位置」句** | **阻断（漏）→ 已修** |
| 6 | :439 `È saltata la corrente…generatore di emergenza`；:466 `Sei andata di nuovo alla lapide?`；:472 `Non devi andarci…`；:478 `non sei mio padre`；:490 `La mano di Nathan…si chiude attorno al mio braccio` | md 原仅「停电的楼梯间」四字；**已补进导航句** | **阻断（漏）→ 已修** |
| 7 | :517 `Hai paura che vada a spifferare tutto alla polizia?…mi hai minacciata`；:541 `L’ho fatto per noi, ricordatelo`；:547 `L’hai fatto solo per te stesso, Nathan` | 原句10（:517）＋**新增原句11（:541–547）** | **阻断（漏）→ 已修** |
| 8 | :631 `Con le mani che mi tremano…`；:646 `So cosa è successo il Natale scorso.`；:655 `C’è qualcuno lì fuori. E mi sta guardando.` | 原句14（:631）/15（:655）＋一句话总结 | 相符 |

## 编造检查

未发现 md 有而原文无的情节、关系、数字。核对：`quaranta per cento`（:148）、`oltre dieci anni`（:562）、`due metri`（:394）、`una settimana al Natale`（:40）均在原文。

## 已修（同步）

1. 导航「情感弧线位置」原句
   `转入她与 Nathan 的雪夜重逢（旧情与旧怨一起被点着），再在宿舍里摔落成恐惧。`
   → `转入她与 Nathan 的雪夜重逢（旧情与旧怨一起被点着；他说外面是地狱、两人只能“在一起”留下，她问渡轮，他答一班也没有；停电后他说要下楼启动应急发电机，又警告她别再上墓碑，她回嘴“你不是我父亲”，他抓住了她的手臂），再在宿舍里摔落成恐惧。`
   依据：R1-5、R1-6（text :241–266、:439–490）。
2. 新增 **原句 11**（`ch03 christmas does not forgive.md`，引语 :541–547，43 词）：
   `「L’ho fatto per noi, ricordatelo」…「No. L’hai fatto solo per te stesso, Nathan」`；原句 11–14 顺延为 12–15（Gavin / 宿舍 / 槲寄生 / 窗外）。中文理解、关键词、为什么这样写、读者视角提示四子项齐。
   依据：R1-7；原 md 只有警察威胁（原句10）而未收「为了我们」这条对峙落点。
3. 原句12 中文理解 `络腮胡` → `脸颊和下巴冒出一层淡胡茬`（原文 `:562` `barba accennata sulle guance e sul mento`；`络腮胡` 词义过重）。
4. 修后 `chapter.sh` rc=0（15 块、上限 15、查无 0）；`gate.sh` rc=0（0 阻断）。

## 提示（不修，取舍理由）

- R1-2 的两种传言、R1-3 的雨中外套/柏拉图式、R1-4 的狗仔段落是**背景性细节**，不改变本章「墓碑—对峙—受威胁」的推进；本章已有 15 块（硬限），不为背景塞块。R1 事实全文保留在 `1-suread.json`。
