# ch08 判定表

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 地铁誓言失败改乘 Via（八人） | text/ch08_chapter_seven.txt:11 "vow… take the subway to work… panic, running late… Via… up to eight people at a time" | 一致 | 阻断0 |
| Taylor 迟到四十五分、HR 与 Daily Mail 诉讼头条 | text/ch08_chapter_seven.txt:65 "forty-five minutes late"；:68 "stuck talking to HR"；:77 "Daily Mail about a sexual harassment lawsuit at a big investment bank" | 一致（未读成 Taylor 本人涉案） | 阻断0 |
| $1,875 房租 vs $55,000 年薪、crave a friend | text/ch08_chapter_seven.txt:83 "$1,875 studio rent… $55,000 salary"；:89 "I crave a friend" | 一致 | 阻断0 |
| Taylor 介绍 Alex、两周互发三场看房、157 Suffolk 定房、第二小带窗 | text/ch08_chapter_seven.txt:105 "alex is looking for a third roommate"；:130 "two weeks of spamming… three in-person showings"；:166 "lock eyes… 157 Suffolk Street"；:175 "second-smallest room… slightly bigger than Alex's and has a window" | 一致 | 阻断0 |
| 搬家床垫垃圾袋、五楼锁门、Alex回PA、侧门死栓破局 | text/ch08_chapter_seven.txt:194 ":book a slot/matress… two garbage bags… door is locked… Pennsylvania hometown"；:233 "cracked open… bolted shut… undo the deadbolt" | 一致 | 阻断0 |
| Alex Gotham 与 Sofia Morgan Stanley 时间表相似、The 301 | text/ch08_chapter_seven.txt:252 "similar schedules, her at Gotham magazine while I'm still at Morgan Stanley"；:246 "group chat 'The 301'… bedroom doors stay open" | 一致 | 阻断0 |
| Alex 父母提前三十分钟、antidote to homesickness | text/ch08_chapter_seven.txt:237 "rushing them to leave thirty minutes before I'm home"；:240 "antidote to my homesickness… shared center" | 一致（Alex 主观推断已在可质疑处标） | 阻断0 |

取证命令：/usr/bin/grep -n "forty-five minutes late\|55,000 salary\|third roommate\|two weeks of spamming\|157 Suffolk\|second-smallest room\|bed frame\|Gotham magazine" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch08_chapter_seven.txt" → :65/:83/:105/:130/:166/:175/:194/:252 全部命中，退出码 0。

逐字：9 块 segment_miss 0。对应：9/9。形态：non-fiction 画像合（H1「08. Chapter Seven」、块数 9 在 [5,12] 内、子项同众数）。断言：阻断 0；提示 1（字数约数）已修。

## 已核实为正确
- 「Taylor 掏屏给 Sofia 看 Daily Mail 头条」原文 :77 施事为 Taylor（"Taylor pulls out her phone and shows me her screen"），md 可质疑处1 与论证结构正确，不得改成 Sofia 搜到或 Taylor 本人被告。
- 「Alex 父母提前离场系 Sofia 判断」原文 :237 "it feels like Alex is intentionally making sure we don't cross paths"，md 已在可质疑处标单方叙述，不得写成既定事实「Alex 故意隔离」无限定语。
- 「第二小带窗房略大于 Alex 的、最大房给未见面 Lauren」原文 :175，块7 正确，不得改成 Sofia 拿最大房。
