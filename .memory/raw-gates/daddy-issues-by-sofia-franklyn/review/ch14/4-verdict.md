# ch14 判定表

| 断言 | 证据（章:行+逐字） | 结论 | 档位 |
|---|---|---|---|
| 失去安全毯、意外对上 vlog 镜头、甩看天花板（块1） | text/ch14_chapter_thirteen.txt:26 "I've lost my human safety blanket. I accidentally make eye contact with one of the vlog cameras floating around the bar. I dart my attention up to the ceiling" | 一致（块外「觉得自己难看」原译恶心已改） | 阻断已修 |
| 角落与 Rob、Spider 三人组最幸福（块2） | text/ch14_chapter_thirteen.txt:29 "I'm in a corner of the bar with Rob, who tried to edit our videos, and Spider, one of the younger, shorter kids who works at the office and who people like to systematically bully... Nothing could make me happier than this trio." | 一致（kids 直译已改小伙子） | 提示已修 |
| 不知时间、摸到还有电的手机、已正午错过首位嘉宾 Muji（块3） | text/ch14_chapter_thirteen.txt:33 "It's already noon, two hours after Alex and I were supposed to interview our very first guest, Muji." | 原「中午两点」与 noon 不符，已改正午十二点 | 阻断已修 |
| Alex 转述 Sofia 粗鲁无内容、全场追问（块4） | text/ch14_chapter_thirteen.txt:72 "You started being really rude to me, but not saying anything of substance... Every single person wanted to know what was wrong with you and was asking me why you were being so mean." | 一致 | 阻断0 |
| Alex 发名字约最早时段、Trudy 说 Adler 写（块5） | text/ch14_chapter_thirteen.txt:136 "Alex texts me the name of the psychiatrist, and I take the first appointment available... Trudy talks, while Dr. Adler scribbles notes." | 一致（「当天」无据已删） | 提示已修 |
| NFL 故事打断道歉、Dave 不在乎只提吵架（块6） | text/ch14_chapter_thirteen.txt:215 "I'm cut off by a story about the NFL preseason or postseason... He never brings it up to me again." | 一致（病句/编号已顺修） | 提示已修 |
| 两人想开除 Sofia、经 Alex 转述（概览/证据表） | text/ch14_chapter_thirteen.txt:96 "They both wanted to fire you, Sofia." | 原「把工作搭档推到开除边缘」施受错位，已改 Sofia 本人为被开者 | 阻断已修 |
| 镜头前觉得难看（论证结构两处） | text/ch14_chapter_thirteen.txt:26 "I feel ugly standing here" | 原「恶心」×3 与 ugly 不符，已改「觉得自己难看」 | 阻断已修 |
| 三次转手与周末父母家（核心论点） | text/ch14_chapter_thirteen.txt:48 "\"I'm gonna go stay with my parents this weekend\"" | 原「两次转手」「去父母家过夜」已改「三次转手」「这个周末去父母家住」 | 提示已修 |
| 纳曲酮口头半剂建议非处方（总结/论证结构） | text/ch14_chapter_thirteen.txt:145 "initial findings"（见 :151）、:163 "Start with half a dose" | 原「纳曲酮处方」夸大，已软化为口头建议/非处方记录 | 提示已修 |
| 回岗帮忙剪 Muji 集、半小时和好、坚持道歉（脉络） | text/ch14_chapter_thirteen.txt:178 "Do you need help editing the Muji episode?"、:181 "scrap the episode... thirty minutes later—bitch!!—I know we're good." | 原脉络漏述，已补「回岗修补」 | 提示已修 |
| 整夜断片无时长（可质疑处3） | text/ch14_chapter_thirteen.txt:42 "I have no memories." | 原「八小时空白」无据（grep eight 0 命中），已改整夜断片 | 提示已修 |

取证命令：/usr/bin/grep -n -E "feel ugly|already noon|stay with my parents|kinda toxic|wanted to fire|first appointment|potentially borderline|half a dose|help editing|scrap|girls got in a fight" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch14_chapter_thirteen.txt" → :26/:33/:48/:90/:96/:136/:145/:163/:178/:181/:215 命中，退出码 0；字符真值 python len=9,161 split=1,679；eight hours → 0 命中。

逐字：6 块 segment_miss 0（改后 2-machine.json verdict ok，见回执退出码）。对应：6/6 块「是」在讲本块引语，动词主语/受事与原文一致。形态：non-fiction 画像合（H1「14. Chapter Thirteen」、6 块在篇幅档 3–6 块上限内，概览已明示碎对白取舍）。断言：阻断 3 类（中午两点、开除施受、恶心×3）已修；提示 9 项（字数约数 2 处、转手计数、八小时、当天、处方夸大、toxic 方向、过夜误缩、小孩直译、回岗修补漏述，文字顺修重字/病句/编号另计）已修；未决项 0。

## 已核实为正确
- 「Part II 续篇」章节定位（ch11:12 同标 Part II 续章、ch13:12 同标续篇紧接定名后）系跨章承接语，本章 text 自身不写 Part 字样属书结构信息；不得删承接或把定名写成本章事件。
- 「觉得自己难看」对应 :26 "I feel ugly standing here"、块1 中文理解原「对视后甩看天花板」与 :26 "I accidentally make eye contact... I dart my attention up to the ceiling" 一致；不得改回「恶心」或把 ugly 写成生理不适。
- 字数真值 len=9,161、split=1,679（python 实测）；概览现写 9,161（text/ 提取件，1,679 词）正确，不得加回「约」字。
- 「口头半剂量建议」对应 :151 初步发现 + :163 "Start with half a dose" 且无处方记录；不得改回「处方」或补写已开药事实。
