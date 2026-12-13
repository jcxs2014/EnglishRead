# ch07 判定表

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 借住 Fabiana、人可留包进对街仓库 | text/ch07_chapter_six.txt:14 "crash at my aunt Fabiana's Hell's Kitchen apartment… several suitcases… Manhattan Mini Storage… across the street… welcome to stay… but my bags are not" | 一致 | 阻断0 |
| $300 最小库位、Drew 犹他 promoter 私信 | text/ch07_chapter_six.txt:17 "hand over $300… smallest storage unit"；:26 "promoter I barely know from Utah named Drew DMs me" | 一致 | 阻断0 |
| Drew 仰慕 Morgan Stanley、Vega 卖桌、bump后断片 | text/ch07_chapter_six.txt:38 "impressed when I tell him I work at Morgan Stanley… makes way more money selling tables… in Vegas… bump of coke… Then everything goes black" | 一致 | 阻断0 |
| 空房间无手机无包、丁字裤穿反 | text/ch07_chapter_six.txt:45 "my thong's inside out. So we did fuck"（块4 empty 同段前行） | 一致 | 阻断0 |
| TAO长队硬闯、跳车逃单认地标 | text/ch07_chapter_six.txt:102 "Ride and dash… Spring Street subway station and my late-night 7-Eleven… swing open the door and run" | 一致 | 阻断0 |
| 两月后334 E.53rd $1,875、地下室投票回敬 | text/ch07_chapter_six.txt:112 "After two months at Fabiana's… 334 E. 53rd Street… $1,875"；:115 "Most Likely to Live in My Parents' Basement… Suck my dick" | 一致 | 阻断0 |
| 远程六月后纽约总部$55,000、plaque认领、glorified assistant | text/ch07_chapter_six.txt:118 "$55,000"；:121 "Forbes TOP WOMEN WEALTH ADVISORS plaque… This is the New York I signed up for"；:125 "glorified assistant" | 一致 | 阻断0 |
| Ben赞美触碰刷屏、堵电梯守洗手间、翻抽屉换名片、掀桌拒表、经理推回、Bill沉默 | text/ch07_chapter_six.txt:131 "beelining to the elevator… women's restroom"；:134 "replace the Diet Coke"；:137 "take it up with Ben directly… personal number… reachable at all times"；:161 "throw papers off my desk… refuses" | 一致 | 阻断0 |

取证命令：/usr/bin/grep -n "Mini Storage\|hand over \$300\|Drew DMs\|work at Morgan Stanley\|thong.*inside out\|334 E. 53rd\|six months working remotely\|Cheetos\|throw papers off" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch07_chapter_six.txt" → :14/:17/:26/:38/:45/:112/:118/:134/:161 全部命中，退出码 0。

逐字：11 块 segment_miss 0。对应：11/11。形态：non-fiction 画像合（H1「07. Chapter Six」、块数 11 在 [5,12] 内、子项同众数）。断言：阻断 0；提示 2（字数约数不实、头发重字）已修。

## 已核实为正确
- 「行李命令者是 Fabiana」原文 :14 "she announces I need to move…"，md 块1 与证据行正确，不得改成 Sofia 自行决定寄存。
- 「Drew 仰慕源于 Morgan Stanley 头衔」原文 :38，块2 正确；不得把 prosecco 写成 Drew 的事后补偿——原文是到场前备酒。
- 「Ben 骚扰链时序」原文 :125 入职→:131 堵电梯/洗手间→:134 翻抽屉→:137 经理推回/索号码→:161 掀桌，md 证据行与论证脉络同序，不得把掀桌提前到入职首周。
- 字数真值：text/ch07_chapter_six.txt len=9,090、split=1,714；概览现写 9,090（1,714词）正确。
