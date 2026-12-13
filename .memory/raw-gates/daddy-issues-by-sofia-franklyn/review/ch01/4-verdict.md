# ch01 判定表

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 航班一小时后起飞、行李半包 | text/ch01_prologue.txt:20 "My flight is in an hour" | 一致 | 阻断0 |
| Matt 原话经经纪人纠正为 Alex 起诉 | text/ch01_prologue.txt:32 "What he actually said was Alex is going to sue you" | 一致 | 阻断0 |
| Matt 与 Alex 读提案并指控撒谎 | text/ch01_prologue.txt:41 "he and Alex read it. That I am a liar" | 一致 | 阻断0 |
| 六年断联、丈夫代言 | text/ch01_prologue.txt:44 "in six years… her husband, Matt, talking for her" | 一致 | 阻断0 |
| 机构支持、Sofia 拒律师 | text/ch01_prologue.txt:53 "we are standing by you"；:59 "I don't need counsel" | 一致 | 阻断0 |
| 表达方式错字「nothing 大写化的」 | ch01 md:58（原文 :38 "DEFAMATION" 全大写，非 nothing） | 已修为「全大写化的」 | 提示 |

取证命令：/usr/bin/grep -n "Alex is going to sue\|he and Alex read it\|That I am a liar\|in six years\|her husband, Matt\|standing by you" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch01_prologue.txt" → :20/:32/:41/:44/:53 全部命中，退出码 0。

逐字：6 块 7 片段全命中（machine verdict ok，segment_miss 0）。对应：6/6。形态：non-fiction 画像合（H1「01. Prologue」、块数 6 在 [5,12] 内、子项同众数）。断言：阻断 0；提示 1（已修）。

## 已核实为正确
- 「He's threatening to sue」是经纪人第一句转述、「Alex is going to sue you」才是纠正后的原话（text/ch01_prologue.txt:32），md 块2 区分正确，后续不得改合并。
- scoreboard 句原文 "On the scoreboard of Alex vs. Sofia, Alex won"（:47），md 记为 Alex 赢，正确。
