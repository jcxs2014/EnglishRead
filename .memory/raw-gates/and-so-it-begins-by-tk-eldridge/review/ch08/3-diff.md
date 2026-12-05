# ch08 · R3 漏/编/错对账

- 语料：`text/ch08_chapter_8.txt`（7,444 字符）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0（5 块全命中）；`gate.sh` EXIT=0

## 漏（原文有、精读未收）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 丽莎通报杰斯来访 | `text/ch08_chapter_8.txt:21`「Jace Mellin is here to see you, Jo」 | 提示（细节）：开场动作，块 1 直接从杰斯的汇报起 | 不修 |
| L2 | 1 月 6 日叛乱案审判六月前结束，审判记录出现不一致 | `text/ch08_chapter_8.txt:31`「January 6th insurrectionists」 | 提示（背景）：Apex 线索的前史，块 1 只收「Rejects」命名 | 不修 |
| L3 | 杰斯与威廉都是 SIN 特工，只有董事会知情 | `text/ch08_chapter_8.txt:41`「you and William are both SIN agents」 | 提示（关系）：白宫线人身份是本章主线支点；原稿正文未收，已补进导航「SIN 安插在白宫的特工」 | 已补导航 |
| L4 | 威廉与 Alyssa 因他不着家而矛盾 | `text/ch08_chapter_8.txt:45`「Alyssa and William are having some trouble」 | 提示（支线）：白宫夫妻线，与 Apex 主线弱相关 | 不修 |
| L5 | 威廉在 Dupont Circle 买房、接 Alyssa 的妹妹同住 | `text/ch08_chapter_8.txt:49`「bought her a beautiful house in Dupont Circle」 | 提示（支线）：同上 | 不修 |
| L6 | 杰斯把 Apex 资料的 U 盘交给丽莎 | `text/ch08_chapter_8.txt:57`「I gave Lisa the stick drive」 | 提示（动作）：情报交付方式，导航「带来白宫线报」已概括 | 不修 |
| L7 | 阿迪勒答应把公爵数字档案专送到办公室 | `text/ch08_chapter_8.txt:73`「couriered over to your offices」 | 提示（动作）：档案获取方式，导航「调取档案」已概括；块 5 从「读完档案」起 | 不修 |

## 编（原文没有、精读加了）

- 未发现。R4 另记 4 处块外表述（块 2「影响后文正当性」、块 3「乔那句你不是被丢在外面」与「可能的内鬼」、块 4「乔态度反转的依据」），已改为引语内。

## 错（原文有、精读说错）

- 未发现。2024（标题行）、Apex 命名（`:35`）、杰斯/威廉身份（`:41`）、公爵学历（`:84`）、彼尔德伯格（`:84`）、入场券（`:86`）均与原文一致。

## 跨章/数字核对

- 公爵头衔：块 5「Duke of Richmond and Lennox」与 ch07 的「Duke of Richmond in England, and Duke of Lennox in Scotland」为同一人的两处写法，未混为两人。
- 数字：2024、1 月 6 日、两个硕士、两个博士、六月——逐条回原文；1 月 6 日/六月未入块，列 L2。
- 时间：杰斯说 Apex 资料「we’ve gathered so far」（`:57`），未夸大为完整证据；md「Apex 的线索」口径一致。
