# ch11 判定表

| 断言 | 证据（章:行 + 逐字） | 结论 | 档位 |
|---|---|---|---|
| 母亲惊慌来电、删帖与封人、只封 Utah | text/ch11_chapter_ten.txt:11 "My mom calls me in a panic."；:32 "You need to delete it right now."；:44 "Well, you need to block everyone."；:80 "Okay, well, just block everybody from Utah." | 一致（块外已账面化） | 阻断0 |
| 第三期后三倍增长、Alex 更积极追广告、Podbean 登录卡点 | text/ch11_chapter_ten.txt:84 "Our listenership and Instagram engagement triple when episode three goes live, which makes Alex even more bullish in her pursuit of advertisers."；:87 "I don’t get why Mike won’t give us the login to Podbean, Alex texts me while I’m at work." | 一致；「第一次点名」已删（无唯一性据） | 阻断0 |
| Mike 合同无金额、只有百分比、已看未签 | text/ch11_chapter_ten.txt:96 "I have, but I’m not completely ready to sign. Unlike any Morgan Stanley contract I’ve filed for the financial advisors, Mike’s is full of hypotheticals and variables with no dollar amounts listed, only percentage splits." | 一致 | 阻断0 |
| 九页 Influencer Agreement 两帖/月八期 | text/ch11_chapter_ten.txt:96 后半 "nine-page “Influencer Agreement” stipulating we post podcast promotion on our various “social media channels” twice a week, maintaining an eight-episode-per-month cadence." | 一致（块外，论证结构已引） | 阻断0 |
| Dave Portnoy 私信、Barstool 面谈、面试次序晚 Alex 数日 | text/ch11_chapter_ten.txt:115 "DAVE PORTNOY FROM BARSTOOL JUST SENT ME A MESSAGE ON INSTAGRAM"；:196 "twenty minutes late for my interview (several days after Alex has already done hers)"；:265 "you will be famous" | 一致（块外已标） | 阻断0 |
| 尖叫时序：面谈后 outside 释放、正式 offer 在其后、签约在其后 | text/ch11_chapter_ten.txt:278 "as we walk into the elevator."；:284 "We keep our cool until we make it outside."；:291 "The next day we officially get offered a three-year deal with Barstool."；:360 "As soon as I hit Send on the Docusign" | 原 md「签字后电梯里尖叫」「电梯尖叫收束」倒置，已改；证据链成立 | 阻断（已修） |
| Barstool 三年薪资与下载奖金、对比 Podible/Mike Lappin | text/ch11_chapter_ten.txt:291 "Unlike the Podible contract with Mike Lappin, here there’s a clear pay structure—year 1: $75,000; year 2: $85,000; year 3: $100,000 with $2,500 bonuses for every 10 percent increase in downloads." | 数据一致；「表演越多」已改「下载涨」 | 阻断0 |
| 律师只挑 IP、无分成、Barstool 全拿、正在处理 | text/ch11_chapter_ten.txt:321 "Alex’s attorney friend is down to review it for free."；:324 "He said everything was fine but the IP part." No split, Barstool owns CHD 100 percent. “He’s working on it.” | 一致（「本章唯一」经取证成立，见下） | 阻断0 |
| 工资差价为一万到一万五千下限+上限、Ben 骚扰留职账、母亲许可、Sofia 不兜售 offer | text/ch11_chapter_ten.txt:342 "Keep working at Morgan Stanley while Ben harasses me all day? … NOT TO MENTION for ten, fifteen K less?"；:345 "what if another company … offers you even more"；:348 "Alex already talked with her parents and is ready to sign it like today."；:357 "Yes, if you’re making more money, then go for it." | 原概览/总结只取上限已改；原句 6「对方」已明文母亲并补 Sofia 反驳链 | 阻断（已修） |
| HR 拖延与辞职 | text/ch11_chapter_ten.txt:183 "It’s just a really long process"；:363 "claim that I “don’t behave like a girl who’s being harassed.”"；:366 "I swiftly send Morgan Stanley my resignation letter." | 一致；「感谢流程」已改「等流程」 | 阻断0 |
| 字符数与词数真值 | python len=13,239、split=2,333（text/ch11_chapter_ten.txt）；2-machine.json counts.words=2333 | 原「约 2,339 词」不符，已改精确值 | 提示（已修） |
| 核心论点 datum 残句、母亲让步点 | text/ch11_chapter_ten.txt:84（triple）；:65 "Really good, like way better than we expected this early."；:80 "just block everybody from Utah" | 原「datum」残句已改「数据」；「先让」顺叙已立 | 阻断（已修） |

取证命令：/usr/bin/grep -n "listenership.*triple\|hypotheticals.*percentage splits\|We keep our cool\|three-year deal with Barstool\|owns CHD 100 percent\|ten, fifteen K less\|hit Send on the Docusign\|resignation letter" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch11_chapter_ten.txt" > /tmp/ch11-evidence.txt 2>&1; echo EXIT=$? → 命中 8 行（:84/:96/:284/:291/:324/:342/:360/:366），退出码 0。另：律师唯一性取证 /usr/bin/grep -n "everything was fine\|IP part\|working on it" 同文件 → :324 单行命中「everything was fine but the IP part」，退出码 0（「本章唯一被律师点名」据此成立，不改）。

逐字：6 块、8 segments、miss 0（2-machine.json）。对应：6/6（原句 1–6 逐块答「是」，见 3-diff R4；主语/受事逐块追问通过）。形态：6 块在 [4,7] 建议内、H1「11. Chapter Ten」、非虚构 5 子项众数一致（profile_subitems，2-machine.json form）。断言：阻断 5 条已就地修（时序 2 处合并计 1 类、工资差下限、原句 6 转折与说话人、datum 残句），其余 4 行阻断 0；提示 8 类已修；「未核」0。机检：改后 `bash scripts/chapter.sh "<md>" --json > 2-machine.json` EXIT=0，verdict ok、words 2333。

## 已核实为正确
- 「本章唯一被律师点名反对的条款」：text/ch11_chapter_ten.txt:324 "He said everything was fine but the IP part." 除 IP 外无第二例外条款，不得删「唯一」或改漫无据。
- 「全章的第一笔数字」：三倍句在 :84，为母亲来电之后、合同僵局之前的全章首笔数字；:65 的「way better than we expected」无数字，不得改成「非第一笔」。
- 「Barstool owns CHD 100 percent」归属：:324 原文主语 Barstool、动词 owns、受事 CHD；md「Barstool 拥有 CHD 百分之百」正确，不得写成 Sofia 保留分成或律师已解决。
- 「Podible contract with Mike Lappin」对比对象：:291 Unlike 短语指向 Mike Lappin 的合同，与薪资表同句对照；不得把 Podible 写成 Barstool 旗下或收款方。
- 「走出大楼后尖叫、电梯只是过场」：:278 "as we walk into the elevator" 与 :284 "until we make it outside" 分属两步，释放点为 outside；不得把尖叫改回「电梯里尖叫」或放到签约之后。
- 「Alex 已备好今天签字、Sofia 不兜售 offer」：:348 "ready to sign it like today" 与「not gonna go around shopping it」同段；md 原句 6 现写正确，不得简化回「对方追问后应允」或把反驳归给母亲。
- 字数真值：len=13,239、split=2,333；概览现写「13,239（text/ 提取件，2,333 词）」正确，不得改回约数。
