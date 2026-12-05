# ch06 · R3 漏/编/错对账

- 语料：`text/ch06_chapter_6.txt`（14,414 字符）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0（6 块全命中）；`gate.sh` EXIT=0

## 漏（原文有、精读未收）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 丽莎嫁给猎人 Ian Sommers，有两个孩子 | `text/ch06_chapter_6.txt:33`「married to a hunter named Ian Sommers with two kids」 | 提示（背景）：疫情日常的低压插曲，块 1 只取口罩/消毒 | 不修 |
| L2 | 威廉·哈林顿是白宫幕僚长、狼形者，向 SIN 提供情报 | `text/ch06_chapter_6.txt:59`「William Harrington is the White House Chief of Staff」 | 提示（关系）：关键线人，但本章块 3/4 已收「umbrella + SIN 自我指认」的理论线；威廉身份由导航「安插杰斯进白宫」间接承接 | 不修（导航已有点） |
| L3 | Joe 介绍 Olivia Shen 接任，她从里斯本远程接入 | `text/ch06_chapter_6.txt:49`「Joe will be introducing Olivia as his replacement」 | 提示（人物介绍）：新面孔，块 3 未收她的欧洲报告 | 不修 |
| L4 | 乔经历 1918 年西班牙流感，美国数十万、全球约五千万死亡 | `text/ch06_chapter_6.txt:23` | 提示（背景）：与新冠对照的历史段，块 1 只取当下疫情 | 不修 |
| L5 | 1901 年以来二十二位总统 | `text/ch06_chapter_6.txt:95`「Twenty-two Presidents since 1901」 | 提示（数字）：Magnus 的论证细节；注意与 ch01 的 1910 存在年号张力，md 未复述 | 不修 |
| L6 | 过去三周发现若干团体行动一致 | `text/ch06_chapter_6.txt:63`「over the past three weeks」 | 提示（细节）：情报时间窗，块 3 只取「信息指向」 | 不修 |
| L7 | 瓦伦西亚有激进分子昨天烧毁一所学校 | `text/ch06_chapter_6.txt:83`「burned down a school yesterday」 | 提示（细节）：Olivia 的欧洲案例，块 4 未收 | 不修 |

## 编（原文没有、精读加了）

- 未发现。R4 另记 5 处块外/泛指表述（块 1「给后文留余地」、块 3「后续几章」、块 4「追查 Apex」、块 5「死者之口」、块 6「ch07 开始行动」），已改为引语内表述。

## 错（原文有、精读说错）

- 未发现。2021（标题行）、疫情免疫（`:19`）、本土恐怖主义（`:55`）、SIN 自我指认（`:87`）、怀尔德暴力论（`:89`）、Now she knew better（`:127`）均与原文一致。

## 跨章/数字核对

- ch07 指认：块 6 读者提示原写「ch07 知道之后的人要开始行动」——ch07 是白宫招待会，不是追查行动；已删该指认，避免把宴会误写成行动章。
- Apex 指认：块 4 原写「此后它追查 Apex」——Apex 在 ch08 才由杰斯点名；已删，避免提前引入后章专名。
- 数字：2021、1918、二十二、三周、五千万——逐条回原文；1918/二十二/三周未入块，列 L4–L6。
- 年号张力：本章 `:95`「since 1901」与 ch01 的 1910、ch02 的 1908 并存；md 不复述 1901，避免把三说并成一句断言。
