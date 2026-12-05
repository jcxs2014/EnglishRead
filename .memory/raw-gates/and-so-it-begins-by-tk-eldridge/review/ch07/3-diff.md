# ch07 · R3 漏/编/错对账

- 语料：`text/ch07_chapter_7.txt`（12,646 字符）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0（6 块全命中）；`gate.sh` EXIT=0

## 漏（原文有、精读未收）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 调查已两年多仍无进展 | `text/ch07_chapter_7.txt:19`「over two years」 | 提示（细节）：Aisha 的开场抱怨，块 1 只取礼服/装备 | 不修 |
| L2 | 阿迪勒大使是阿伊莎母亲的表亲，她从小叫他「叔叔」 | `text/ch07_chapter_7.txt:29`「He’s my mother’s first cousin」 | 提示（关系）：这是入场的家族通道；原稿未收，已补进导航「借大使家族关系」 | 已补导航 |
| L3 | 乔是 Wilder Institute 主管、阿伊莎的上司 | `text/ch07_chapter_7.txt:39`「Director of The Wilder Institute and my boss」 | 提示（关系）：介绍词细节，导航已标明乔的身份 | 不修 |
| L4 | 乔约 207 岁 | `text/ch07_chapter_7.txt:51`「two hundred and seven years old」 | 提示（数字）：人物年龄，块 2 只取公爵外形 | 不修 |
| L5 | 约一百名 AfCFTA 成员国宾客 | `text/ch07_chapter_7.txt:35`「approximately one hundred guests」 | 提示（细节）：场面规模 | 不修 |
| L6 | 威廉·哈林顿与新婚妻子 Alyssa Cartier Harrington 在场 | `text/ch07_chapter_7.txt:51` | 提示（群像）：招待会宾客，块 2 只取公爵；威廉线由 ch08 承接 | 不修 |
| L7 | 阿什顿把餐巾摔在盘子上、起身离席 | `text/ch07_chapter_7.txt:119`「tossed his napkin onto his plate」 | 提示（动作衔接）：块 5 收辱骂、块 6 收门厅威胁，离席动作居中未引 | 不修 |

## 编（原文没有、精读加了）

- 未发现。R4 另记 4 处块外/泛指表述（块 2「后文 Ash」、块 3「后文每次靠近」、块 4「生物材料 vs 脏弹」与「后来多条战线」、块 6「知道他会改变人生」），已改为引语内或标章号。

## 错（原文有、精读说错）

- 未发现。2023（标题行）、公爵双头衔（`:63`）、乔拒握手（`:67`）、公开辱骂（`:107`）、门厅威胁（`:143`）均与原文一致。

## 跨章/数字核对

- ch09 指认：块 2 读者提示「ch09 以 Ash 出现」——ch09 `:33`「Ash arched one dark brow」，章号正确；原写「后文」无章号，已补。
- 家族关系：阿伊莎称阿迪勒为「Uncle Adil」，但原文明确「technically a cousin, not an uncle」（`:29`）；导航用「家族关系」，未写成父女/叔侄实亲。
- 数字：2023、两年多、207、一百名——逐条回原文；两年多/207/一百名未入块，列 L1/L4/L5。
- 威廉/Alyssa：本章 `:51` 明写「his new wife」，与 ch08 的「Alyssa 怀孕」线时间一致；md 未复述，不构成跨章错误。
