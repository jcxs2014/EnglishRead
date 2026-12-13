# ch04 判定表

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 新高中只有 Mia、lifeline | text/ch04_chapter_three.txt:11 "The only person I know going into my new high school is Mia… feels like my lifeline" | 一致 | 阻断0 |
| Henry 图书馆改词邀 prom | text/ch04_chapter_three.txt:17 "surprises me in the library and sings me 'Hey There Delilah'… asks me to be his date" | 一致 | 阻断0 |
| Miles 睡半个高年级（Jake 转述） | text/ch04_chapter_three.txt:78 "Miles has been and still is fucking like half the senior class" | 一致（单向转述已标可质疑） | 阻断0 |
| 棕酒+白面包首次喝醉 | text/ch04_chapter_three.txt:157 "using my parents' brown liquor… shoving down slices [of white bread]" | 一致（块外已标） | 阻断0 |
| 「发裸照调情」递进 | text/ch04_chapter_three.txt:163-166 "We laugh and decide it would be funny to send him pictures of our nipples, but without our faces to test him… This escalates into Mia and me getting completely naked and making out" | 一致（对象 Josh Garcia，块外已标源头） | 阻断0（已纠正误判） |
| Max 派对呕吐、回程索保证 | text/ch04_chapter_three.txt:200 "100 percent positive… puke on myself… kept my mess to myself"；:206 "after my blackout, repeatedly asking Max for reassurance" | 一致 | 阻断0 |

取证命令：/usr/bin/grep -n "lifeline\|Hey There Delilah\|fucking like half\|brown liquor\|completely naked\|100 percent positive" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch04_chapter_three.txt" → :11/:17/:78/:157/:166/:200 全部命中，退出码 0。

逐字：6 块 segment_miss 0。对应：6/6。形态：non-fiction 画像合（H1「04. Chapter Three」、块数 6 在 [5,12] 内、子项同众数）。断言：阻断 0；提示 1（证据行自指句）已修；初判「无据删」经回原文纠正为有据保留。

## 已核实为正确
- 「fucking like half the senior class」的施事是 Miles（Jake 经 Mia 转述给 Sofia），md 块4 与可质疑处2 写「单向转述、无 Miles 解释」正确，不得改成 Sofia/Mia 所为。
- 块5 原文链 "escalates into… completely naked and making out… walk a mile… undress again… going down on each other, the whole thing"（:166），md 块5 中文与原文同序，正确；「发送裸照」源头在该链前文（给 Josh Garcia 发乳头照试探），不在块5引语内但为块5链前提，证据行已标块外源头。
- AP 退课原文 "I drop all my AP courses except AP English and lit"（:176），md 只留 English 与 lit 正确，不得扩为「全退」。
