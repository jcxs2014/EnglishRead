# ch03 · R3 漏/编/错对账

- 语料：`text/ch03_chapter_3.txt`（7,148 字符）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0（5 块全命中；补块后重跑）；`gate.sh` EXIT=0

## 漏（原文有、精读未收）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 进城的叔叔塞巴斯蒂安是被全家以为死于法国大革命的兄弟；艾蒂安给儿子取了叔叔的名字 | `text/ch03_chapter_3.txt:29`「Etienne had thought his brother had perished in the French Revolution… Etienne had named his son after his brother」 | **阻断**：这是本章最关键的关系揭示——「叔叔」是谁、两个塞巴斯蒂安为何同名；原稿只在块 1 读者提示里一句带过，未落块 | **已补块 2**（3 句，55 词），原 2/3/4 顺延为 3/4/5 |
| L2 | 母亲之前已失去五个未满两岁的孩子 | `text/ch03_chapter_3.txt:25`「five others that never made it past two years old」 | 提示（取舍）：家族悲剧的背景数字，非本章转折 | 不修 |
| L3 | 妹妹塞拉菲娜十四岁 | `text/ch03_chapter_3.txt:23`「Seraphine, fourteen」 | 提示（取舍）：与约瑟芬十六岁并置的家庭画像；md 只保留约瑟芬年龄 | 不修 |
| L4 | 叔叔的 sire 是 Marquis Jacques du Motier，叔叔三十岁时失去他 | `text/ch03_chapter_3.txt:50`「Her uncle’s sire, the Marquis Jacques du Motier」 | 提示（取舍）：吸血鬼谱系的背景，不影响本章主线 | 不修 |

## 编（原文没有、精读加了）

- 未发现。补块 2 的引语三句连续取自 `:29`，未跨段拼接。

## 错（原文有、精读说错）

- 未发现。1803（`:17`）、1789（`:19`）、约瑟芬十六岁（`:23`）、约七十年（`:46`）、斩首（`:64`）均与原文一致。

## 跨章/数字核对

- ch01 指认：块 5「火光也是 ch01『纸面上的叔叔』的答案」——ch01 `:21`「her uncle only existed on paper these days」与本章杀 sire 情节方向一致，章号正确。
- 数字：1803、1789、十六、十四、五个、七十年、三十岁——逐条回原文；十四、五个、Marquis 未入块，列 L2–L4。
- 家族关系：Etienne 与 Cassandra 的子女为 Guillaume、Sebastien、Seraphine、Josephine（`:19–25`）；补块 2 只陈述「兄弟」与「父子同名」，未扩展未证关系。
