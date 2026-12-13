# ch12 判定表

| 断言 | 证据（章:行+逐字） | 结论 | 档位 |
|---|---|---|---|
| Dave 只说周一来、不给时间，两人定 9:00 neutral ground、7:00 起（块1） | text/ch12_chapter_eleven.txt:14 "Dave tells us to come in on Monday, but doesn't give a time or any other details. Alex and I decide 9:00 a.m. is neutral ground, so we get up at 7:00 a.m. so we're not rushed." | 一致（「献媚/失礼」无据已删，提示已修） | 提示已修 |
| 电梯开门 sea of dudes、绿幕女孩被 spotlight 照、两摄像+提词器（块2） | text/ch12_chapter_eleven.txt:17 "The elevator opens up to a sea of dudes. There's one girl sitting in front of a green screen illuminated by a huge spotlight, directed by two cameramen and a teleprompter." | 一致（重字「开开」已改） | 提示已修 |
| room stare、对视怕、低头怕显弱（块3） | text/ch12_chapter_eleven.txt:23 "I feel the room stare. It's too scary to make eye contact with anyone, even the dudes glued to their laptops with giant headphones on, but I also don't want to look down and appear weak." | 一致 | 阻断0 |
| Alex 不说出格话但把一切放大、maaaybe 配转肩甩发（块4） | text/ch12_chapter_eleven.txt:56 "she's making everything about her bigger. Her smile, her laugh, her volume, her hand motions… even a word like maaaybe, pairing it with a little shoulder roll and hair flip." | 原「耸肩」与 shoulder roll 不符，已改「转肩」 | 阻断已修 |
| 金发镜头更浅、脸被打亮、自问是否跟做与不好看被开除（块5） | text/ch12_chapter_eleven.txt:59 "Her blond hair looks lighter on camera. Her whole face, actually, is lit up. Am I supposed to be doing the same thing? What is this? Do I, like, get fired if I'm not entertaining to watch?" | 一致（可质疑处已标推测） | 阻断0 |
| 无座：椅子沙发不空、地板背靠墙、连空墙也不剩（块6） | text/ch12_chapter_eleven.txt:128 "Not a single chair or sofa is empty. Other guys are sitting on the floor with their backs against the wall. There's not even any more open wall to lean on." | 原「后墙」方位无据、「老员工」身份外推，已改 | 提示已修 |
| Erika 令 Gaz 下楼找位、第二圈后令 Tommy Smokes 挪位（块7） | text/ch12_chapter_eleven.txt:141 "She instructs Gaz to take us back downstairs and find us a place to work. After circling around for the second time, Gaz tells a kid named Tommy Smokes to move over and make room for us." | 一致（「小孩」直译改「小伙子」） | 提示已修 |
| 开笔记本不好意思问 Wi-Fi 密码、聊下期、听见 Amy Schumer roasting Tom Brady（块8） | text/ch12_chapter_eleven.txt:153 "We open our laptops, but are too shy to ask for the Wi-Fi password, so we start talking about the content for next week's episode. I hear a kid near us say something about Amy Schumer roasting Tom Brady." | 一致 | 阻断0 |
| 唯一正式事务签艺人协议、接受露骨言行条款（块9） | text/ch12_chapter_eleven.txt:177 "The only official matter we tend to for the rest of the day is signing a talent employment agreement stating we're down to \"be exposed to conduct and speech that openly and explicitly relates to sex, gender, race and other sensitive and protected topics." | 一致 | 阻断0 |
| 采访盘问 finance/学校/Utah/Mormon 家人、soaking 短答、注意力回 Dave | text/ch12_chapter_eleven.txt:65 finance、:80 "The University of Utah."、:95 "No, but my family is."、:113 "But no, I'm not Mormon. I'm not into soaking."、:116 "the attention's back on Dave now" | 一致（原「补 only 说」残词已改） | 提示已修 |
| 行话清单 brick by brick / content brain、两 Pat 一 gay、Spider/Gay Pat | text/ch12_chapter_eleven.txt:159 "We hear other crazy names like \"Spider\" and \"Gay Pat.\" Apparently there are two Pats, and one of them is actually gay… like brick by brick or this plays or viva or content brain." | 一致（证据表转述，未切块） | 阻断0 |
| 草草签名收尾 Bring it on, I guess | text/ch12_chapter_eleven.txt:180 "Without time to really think, I pen a sloppy signature. Bring it on, I guess." | 一致 | 阻断0 |

取证命令：/usr/bin/grep -n "neutral ground\|sea of dudes\|room stare\|bigger\|entertaining to watch\|not a single chair\|Tommy Smokes\|Wi-Fi password\|talent employment agreement\|sloppy signature\|Spider\|Gay Pat\|Amy Schumer\|soak\|Mormon" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch12_chapter_eleven.txt" → :14/:17/:23/:56/:59/:92/:113/:128/:141/:153/:159/:177/:180 命中，退出码 0；字符真值 python len=6,222 split=1,100。

逐字：9 块 segment_miss 0（2-machine.json verdict ok）。对应：9/9 块「是」在讲本块引语，动词主语/受事与原文一致。形态：non-fiction 画像合（H1「12. Chapter Eleven」、9 块在本书 [5,12] 内、子项同众数，本章 1,100 词篇幅档建议 2–4 块属对话碎段例外，概览已明示取舍理由）。断言：阻断 1 条（shoulder roll 译「耸肩」，3 处文字）已修；提示 9 项（空墙「后」字、字数约数 2 处、献媚失礼无据、开开重字、only 残词、代替病句、老员工外推、小孩直译 2 处）已修；未决项 0。

## 已核实为正确
- 「room stare」作 Sofia 感受、房间作动作发出者（原文 :23 "I feel the room stare"，md 块3 已点明拧法），不得改成「全屋直视她」物理事实或把主语改成他人。
- 「entertaining to watch」译「不好看」在块5语境成立且原文 :59 自问句式为 "if I'm not entertaining to watch"，md 可质疑处2 已标为 Sofia 推测非制度；不得改回字面「不好娱乐」或补写高层评价。
- 「承接上一章定名并完成两场录音后」系跨章承接语，本章 :11 "The first day as employees at the Barstool office" 坐实首日入职；不得删承接或把两场录音写成本章事件。
- 「suspended at our first mark」悬置意象（:128）与词汇表 suspended「悬停地、被搁置地」释义对应原文 standing still，正确；不得改直译「被吊起」。
- 字数真值：len=6,222、split=1,100（python 实测）；概览现写 6,222（text/ 提取件，1,100 词）正确。
