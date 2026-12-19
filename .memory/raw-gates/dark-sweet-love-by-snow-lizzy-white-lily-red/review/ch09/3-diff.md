# ch09 · R3 对账

R1：`1-suread.json`（独立子代理，只读 text，8 条；主会话复验锚点 8/8）
章：Capitolo 7 — Il prezzo del Natale（`ch09 the price of christmas.md`），text `ch09_capitolo_7_il_prezzo_del_natale.txt`

| R1 事实 | md 覆盖 | 结论 |
|---|---|---|
| 1 12 月 21 日早上 Ava 睁开眼，见 Nathan 睡在裂缝破房的地板上，明知仍吃惊 | 原句 1 | 相符 |
| 2 Ava 先答「poliziotta」再说想当侦探；Nathan 说父亲要他继承家业，他只想去普通大学、只做 Nathan | 原句 3（新增）＋原句 4 | 相符（已修） |
| 3 Nathan 捏住她的下巴逼她抬头看他的眼睛，低声说从未想「只做她的朋友」 | 原句 7（新增） | 相符（已修） |
| 4 Nathan 掀开偷窥者的兜帽，Ava 认出是 Scott Tavez | 原句 8（新增） | 相符（已修） |
| 5 Scott 掏手机：陌生号码出钱让他跟踪 Nathan Monroe 和 Ava Clark | 原句 10（新增） | 相符（已修） |
| 6 短信日期是 3 月 25 日；Scott 承认每月两千英镑，汇报行踪、习惯、交友 | 原句 10（新增） | 相符（已修） |
| 7 Nathan 呼吸急促、手抖、眼神空洞；Ava 握住他双手唤回他，他慢慢吸气后坐到床上 | 原句 12＋原句 13（新增） | 相符（已修） |
| 8 两人正要接吻，重敲门；Nathan 冲出去追；Ava 捡起门缝滑入的折纸，读到槲寄生与午夜 | 原句 14＋原句 15（新增） | 相符（已修） |

## 编造检查

未发现 md 有而原文无的情节、关系或数字。核对：`«La poliziotta»`、`vorrei diventare una detective`、`erede della sua dinastia`、`non ho mai voluto essere tuo amico`、`Scott Tavez`、`venticinque di marzo`、`Duemila sterline ogni mese`、`spostamenti, abitudini, amicizie`、`afferro entrambe le mani`、`Andrà tutto bene`、`inspira lentamente`、`Pianta di vischio`、`Mezzanotte` 均在 text 命中。

## 修法与取舍

- 原 10 块；**合并原 4（捏雪/被砸）与原 5（打滑被搂）为新 5**（押「雪仗→身体靠近」的连续性，删去重复的「点头捏雪」句，保留 `sciarpa` 与 `rete di desiderio` 两个锚）。腾出 1 名额。
- 新增 6 块：新 3（侦探梦／继承人，:196–214）、新 7（下巴与「不曾只做朋友」，:364–370）、新 8（扑倒掀兜帽→Scott，:391–400）、新 10（手机短信：跟踪／3 月 25 日／每月两千／汇报清单，:514–577）、新 13（握双手→ `Guardami`→ `Andrà tutto bene`→他慢吸后坐床，:640–655）、新 15（Nathan 夺门追人；Ava 拾折纸读 `Pianta di vischio.` / `Mezzanotte.`，:748–766）。
- 全部新块按原文句界截取，跨段用 ` … ` 桥接；核过每段均在 text 连续命中（33 片段，查无 0）。新块均 30–70 词（36/35/36/50/30/37）。
- 导航「一句话概括」把「谈过未来」改为「谈过各自想做的事（Ava 想当侦探、Nathan 想上普通大学）与童年雪仗」。
- 字数 4,153；15 块＝硬限，建议 8–13 块；无引语 >100 词 ⚠️。

## 已修结果

- `chapter.sh` rc=0：15 块 / 33 片段 / 查无 0；空引号、子项缺、关键词不成立、中文过薄、模板套话、残句缺词全 0；导航 5 项 ✅。
- 重生成 `review/ch09/2-machine.json`：verdict ok；块 15、片段 33、查无 0。
- 未删去原内容要点以外的 R1 事实；原 10 块中保留下来的 1、2、4（新号 1、2、4）、6、9、11、12、14、15? 见 4-verdict 全表。
