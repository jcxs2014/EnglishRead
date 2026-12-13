# ch02 判定表

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 三姨妈抢镜子 | text/ch02_chapter_one.txt:11 "fight over the bathroom mirror" | 一致 | 阻断0 |
| Mia 教系衬衫露肚子 | text/ch02_chapter_one.txt:17 "tying up my shirt so it shows my belly" | 一致（块外，证据表已写） | 提示 |
| 妈妈给假名、Sofia 为妈妈哭 | text/ch02_chapter_one.txt:35 "what seems like a fake name… How can I miss something that I've never had" | 一致 | 阻断0 |
| 妈妈移民阿根廷/20岁旧金山怀孕 | text/ch02_chapter_one.txt:39 "emigrated from Argentina… twenty and living in San Francisco… pregnant with me" | 一致 | 阻断0 |
| 庇护所夜「男人若想进来就由他去」 | text/ch02_chapter_one.txt:57 全段无 izin 类许可语，仅 "while my mom stays on guard at the front door. Men are scary" | md 原文虚构，已删 | 阻断（已修） |
| 二年级转天主教学校、外公发怒 | text/ch02_chapter_one.txt:64 "transferred… in second grade… devout Mormon, was irate… puts me in Catholic school" | 一致 | 阻断0 |
| Tom 手持泵充气自报 | text/ch02_chapter_one.txt:73 "blows it up with a handheld pump and introduces himself as Tom" | 一致 | 阻断0 |

取证命令：/usr/bin/grep -n "fight over the bathroom mirror\|tying up my shirt\|fake name\|emigrated from Argentina\|stays on guard\|transferred to St. Vincent" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch02_chapter_one.txt" → :11/:17/:35/:39/:57/:64 全部命中，退出码 0。

逐字：6 块 segment_miss 0。对应：6/6。形态：non-fiction 画像合（H1「02. Chapter One」、块数 6 在 [5,12] 内、子项同众数）。断言：阻断 1（编「就由他去」）已修，余阻断 0。

## 已核实为正确
- 「How can I miss something that I've never had?」原文在 :35 句末，md 块2 引语以省略号跳过中间查名过程、标点句界保留，正确，不得改成连续句。
- block4 省略号两侧均在同段（text :57），按句界 … 两侧空格合规；跳过三句的中文已补入中文理解，句子结构已写明，不再误读为原文连续。
- Choices/避孕套/家暴小组细节在 text :44-46 确有交代（class named Choices… colorful condoms… session for women dealing with domestic violence），md 现写「块外保留」属实，年份档案未核已标。
