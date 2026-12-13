# ch28 判定表

| 断言 | 证据（text/ch28_chapter_twenty_seven.txt 行+逐字） | 结论 | 档位 |
|---|---|---|---|
| 私教 Zoom 九成治疗一成深蹲、竹子五年地上无进展地下长根（块1） | :14 "who treats our Zoom workout sessions as 90 percent therapy, 10 percent squats. One day he comes in with a banger of a metaphor about bamboo: For five years, bamboo shows no visible progress above ground. Yet, during that time, an extensive root system is forming" | 一致（prophet 只在可质疑处标为单方顿悟） | 阻断0 |
| 导演制片人令贴 "I love you" 便利贴于镜、晨刷牙大声读（块2） | :20 "On a call with one of the producers, she tells me to write “I love you” on a Post-it note and hang it on my bathroom mirror."；:23 "When you go to brush your teeth in the morning, make sure to say it out loud even if it feels silly," | 一致（原「意想不到」译反 expect，已改「最会预想到」） | 阻断已修 |
| Grenada 同行后纽约重病、norovirus 暴发于住地（块3） | :39 "I’m violently ill in New York after a trip to Grenada I took with my mom. After googling what foods do you eat in Grenada that could cause heartburn, I discover there’s an active norovirus outbreak in the area where we stayed." | 一致 | 阻断0 |
| 两天不受控呕吐、妈妈给穿鞋带去 CVS（块外证据表行） | :42 "I uncontrollably vomit like I’m on that show Monsters Inside Me for two days until my mom insists we get some fresh air. She puts my shoes on for me and leads us to CVS" | 原「酒店周边/妈妈穿鞋」与 :39/:42 不符，已改「住宿地区/给她穿好鞋」 | 阻断已修 |
| CVS 清单抓取、视线越过预定 Gatorade 见另一饮料（块4） | :69 "I grab Cup Noodles, SweeTarts, Cherry Ropes, a Sprite, and an electrolyte drink. Before my eyes land on my yellow Gatorade of choice, I see a different beverage. Is that… an Unwell drink?" | 一致 | 阻断0 |
| 研究标签找 "Love, Alex"、怕被拍把 Unwell Kiwi Pineapple 留货架（块5） | :75 "I study it intensely… But I leave it on the shelf, too afraid… standing in the middle of CVS, vomit in my hair, holding an Unwell Kiwi Pineapple." | 一致（短语「不敢拿」已收紧为「把饮料留在货架上」） | 提示已修 |
| 妈妈一笑、她感激不急着安慰（块6） | :165 "My mom laughs, which I appreciate, because for once she’s not jumping to make me feel better. Part of the reason I never bring up Alex to anyone is because people rush to comfort me, which only makes me feel worse." | 一致 | 阻断0 |
| 胆汁空腹自问是否 Alex 说的那个人、走不出她的阴影（块7） | :174 "Standing in this CVS with nothing but bile in my stomach, I feel like the sad mess the world thinks I am. What if I am who Alex says I am? A submissive, lazy, greedy, loser girl who can’t get out of her shadow?" | 一致（「那种人/对方/四个形容词」已收紧为「那个人/Alex/四个词」） | 提示已修 |
| Grace 追问 ghost dad Joaquin、只见两次未追求、要感受不要剧情（块8） | :190 "When she asks about my ghost dad, Joaquin, I tell her there’s not much to say. That he was never in the picture. That I had only met him twice but never pursued a relationship. She pushes me to tell her the feelings rather than the plot." | 一致 | 阻断0 |
| 权力之爱：对的词无真意、选有权力的爱、在权力中安全（块9） | :208 "I use the right words but they have no real meaning to me. I choose love that makes me feel powerful, not love that is real and complicated and scary. In power, I feel safe." | 一致 | 阻断0 |
| Alex 擦掉痕迹、Sofia 反向留数百自拍视频（块10） | :221 "Every trace of me has long been scrubbed from her Instagram, but I’ve kept some pictures with her up… hundreds of selfies, Snapchat videos from our early days in the apartment and our first days at Barstool, everything we made in Photo Booth on my 2015 MacBook Pro." | 一致（方向：scrubbed 源 her、kept 主语 I） | 阻断0 |
| 删除 Alex 姓名联系、邮件数万照相册、表亲法医清理胶卷（块11） | :236 "I delete her name and contact from all my devices, along with our emails and our shared albums containing tens of thousands of photos. I have my cousin Alex do a forensic deep dive into my camera roll, purging anything I might’ve missed." | 一致（使动 have：I→cousin Alex do） | 阻断0 |
| 核心论点「十一美元都买不到的失控」 | text 全章无 $ 金额；:159 仅 "99-cent plastic CVS bag"，:105 "My voice is raised now" | 无据数字，已改「失控大叫的狼狈」 | 提示已修 |
| 概览字符/词约数 | python 实测 len=9,688、split=1,796 | 原「约 9,688/约 1,796」已改精确值 | 提示已修 |

取证命令：`/usr/bin/grep -n -E "exactly where you|puts my shoes|norovirus outbreak|Gatorade of choice|leave it on the shelf|which I appreciate|who Alex says|ghost dad|In power, I feel safe|scrubbed from her Instagram|I delete her name|cousin Alex" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch28_chapter_twenty_seven.txt" > /tmp/ch28_grep.txt 2>&1; echo $?` → :14/:20/:39/:42/:69/:75/:165/:174/:190/:208/:221/:236 命中，退出码 0；字符真值 python len=9,688 split=1,796。

逐字：11 块 segment_miss 0（2-machine.json verdict ok，12 segments）。对应：11/11 块「是」在讲本块引语，动词主语/受事经 R4 追问（treats/tells/discover/grab/leave/laughs/appreciate/asks/pushes/choose/delete/have…do）与原文一致。形态：non-fiction 画像合（H1「28. Chapter Twenty-Seven」、11 块在本書 [5,12] 内、子项中文理解/关键词/为什么/句子结构/表达方式同众数，块数取舍已在概览说明对话碎段未入选理由）。断言：阻断 2 条（证据表「酒店/妈妈穿鞋」地点+施事、块2 exactly 方向译反）已修；提示 5 类（字数约数 2 处+「只取」重字、十一美元无据、研究饮料措辞 4 处、标签归属措辞 3 处）已修；未决项 0。

## 已核实为正确
- 「恰恰出现在你最会预想到的地方」已按 :20 "exactly where you’d expect" 直译收束：expect 为「正如你预料」，落点 Summer House 的反讽在先合答案后掀开，不得改回「最意想不到」或写成意外揭盅。
- 「妈妈给她穿好鞋带她去 CVS」施事链 :42 "She puts my shoes on for me and leads us to CVS"（she=mom，for me=Sofia），不得改成 Sofia 自穿或妈妈只「带」不「穿」。
- 「住宿地区诺如病毒暴发」原文 :39 "the area where we stayed"，不得补「酒店」宾语（hotel 全章未出现）。
- 「走不出 Alex 的阴影」「Alex 说的那个人」归属 :174 "who Alex says I am?… can’t get out of her shadow"，her=Alex、who 从句定语为 Alex 之说法，不得写「对方的阴影」泛指或把主语改成 Sofia 自我定义。
- 「研究标签又把饮料留在货架上」动词 leave :75 主语 I、宾语 it=Unwell 饮料，与块5中文理解「把饮料留在货架上」同向，不得改回泛化「不敢拿」。
- 字数真值：len=9,688、split=1,796（python 实测）；概览现写 9,688（text/ 提取件，1,796 词）正确。
