# ch03 判定表

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 三人同住蜜月感 | text/ch03_chapter_two.txt:6 "me, my mom, and Tom move in together"；:16 "honeymoon at first… I cling to this" | 一致 | 阻断0 |
| 餐桌规矩与摔盘子 | text/ch03_chapter_two.txt:18 "Dinner is to be eaten at the table… He nitpicks"；:20 "throws my entire plate in the garbage… breaks it in the sink" | 一致 | 阻断0 |
| 开到影院调头（非电影事） | text/ch03_chapter_two.txt:29 "gets all the way to the theater only to suddenly whip the car around"；:35 "I can tell from the back seat this isn't about the movies" | 一致 | 阻断0 |
| 母亲幸福系于 Sofia（归因） | text/ch03_chapter_two.txt:39 "My mom's never said it, but her happiness depends on me" | 一致（已标可质疑） | 阻断0 |
| 十三岁那晚「车里哭喊我会没事」 | text/ch03_chapter_two.txt TAIL "I sob on the way home… God will never test you more than you can handle… I will be okay"（回程车上母亲说、Sofia 内心接纳） | md 原写成当晚喊出，已改为回程接纳 | 阻断（已修） |
| Happy Sumo 见 Joaquin、妈妈翻译 | text/ch03_chapter_two.txt:130 "We meet at Happy Sumo… Joaquin is from Spain and speaks no English" | 一致 | 阻断0 |
| 中段拨号/买 Perfect/烂牙停手 | text/ch03_chapter_two.txt:84 "dial-up internet… search anorexia"；:87 "book called Perfect"；:108 "how it will rot my teeth… Skinny with yellow teeth isn't aspirational" | 一致（块外已标） | 提示 |

取证命令：/usr/bin/grep -n "move in together\|honeymoon at first\|throws my entire plate\|gets all the way to the theater\|never said it\|Happy Sumo\|rot my teeth" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch03_chapter_two.txt" → :6/:16/:20/:29/:39/:130/:108 全部命中，退出码 0。

逐字：8 块 segment_miss 0。对应：8/8。形态：non-fiction 画像合（H1「03. Chapter Two」、块数 8 在 [5,12] 内、子项同众数）。断言：阻断 1（主旨时序/施事）已修，余阻断 0。

## 已核实为正确
- 「I will be okay」是回程车上 Sofia 的内心接纳（"I feel like I've been shown the truth: I will be okay—despite… Tom's anger, despite my vomit, despite my mom no longer being fully mine"），不是对 Joaquin 说的、不是喊出的；md 现写「回程车上哭着接受外婆那句」正确，不得改回。
- 母亲烂牙劝阻在 :108（"how it will rot my teeth. Seeing the look on her face scares me enough"），md「以烂牙与母亲表情喊停」有据，非编。
- Letting Ana Go 段原文 "meant to show us the dangers of anorexia, only it has an adverse effect by teaching me exactly what it is and how to do it"（:82），md 块6「好意变操作指南」正确。
