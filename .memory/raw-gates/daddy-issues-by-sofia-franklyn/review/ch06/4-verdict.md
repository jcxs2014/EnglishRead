# ch06 判定表

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 差三学分、自称 recent finance grad 群发 | text/ch06_chapter_five.txt:11 "being a recent finance grad… stretching the truth, given I fell three credits short" | 一致 | 阻断0 |
| 一小时上床、23岁对40岁 | text/ch06_chapter_five.txt:20 "Within an hour… I am twenty-three and he's forty (not great)" | 一致 | 阻断0 |
| babysitter 定义、蛋糕气球成男女友、Jack Mormons同住 | text/ch06_chapter_five.txt:78 "sheet cake and balloons… become boyfriend and girlfriend… two other Jack Mormons" | 一致 | 阻断0 |
| swinging自31岁失贞后、唯一四人局Mia/Luke | text/ch06_chapter_five.txt:81 "losing his virginity at thirty-one"；:87 "only group sex I enjoy is our one foursome with Mia and Luke" | 一致 | 阻断0 |
| 妈妈修简历LinkedIn、Morgan Stanley 7:00-3:00空心 | text/ch06_chapter_five.txt:91 "zhuzh up my résumé and create a LinkedIn"；:94 "from 7:00 a.m. to 3:00 p.m." | 一致 | 阻断0 |
| wild and oppressed、格子间come down | text/ch06_chapter_five.txt:97 "wild and oppressed, forced to come down in the sterile nothingness" | 一致 | 阻断0 |
| 晨醉争抢电脑、拽门折木、扔手机/蜡烛、锁浴室 | text/ch06_chapter_five.txt:103 "Frisbee style, chucks it"；:109 "yanks until… off the hinges… break the wood"；:112/:115/:118 | 一致 | 阻断0 |
| $20,000贷款、单程票纽约、远程获准 | text/ch06_chapter_five.txt:124 "agrees to let me work fully remotely… $20,000 loan… one-way ticket to New York" | 一致 | 阻断0 |

取证命令：/usr/bin/grep -n "three credits\|twenty-three\|sheet cake\|thirty-one\|zhuzh\|Morgan Stanley\|Frisbee\|yanks until\|one-way ticket" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch06_chapter_five.txt" → :11/:20/:78/:81/:91/:94/:103/:109/:124 全部命中，退出码 0。

逐字：8 块 segment_miss 0。对应：8/8。形态：non-fiction 画像合（H1「06. Chapter Five」、块数 8 在 [5,12] 内、子项同众数）。断言：阻断 0；提示 2（字符数7,449字节误作字符、批注「事后」无据）已修。

## 已核实为正确
- 女友闯入原文 :44 "I'm his girlfriend!!!" 与 :50 迷宫折回，md 论证结构「女友突然闯进卧室直认身份…找不到出口又绕回」正确，不得改成 Sofia 自行发现。
- 暴力链原文 :112 手机误投、:115 Yankee Candle 穿 drywall、:118 锁浴室至 Jax 开车离开，md 证据行与可质疑处「扔蜡烛穿墙、锁进浴室」正确。
- 字符数真值：text/ch06_chapter_five.txt Python len=7,287 字符、wc -w=1,363 词、wc -c=7,449 字节；概览现写 7,287（1,363词）正确，不得改回 7,449。
