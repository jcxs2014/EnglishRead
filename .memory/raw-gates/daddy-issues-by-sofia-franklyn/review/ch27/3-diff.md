# ch27 R3 对账

素读 8 条复验（anchor 区间，1-suread.json check 通过）。逐条对 md（改前行号为修复前，改后见修正清单）：

- S1 五十七楼公寓收到 ping、评论被 Fox News 报道（text/ch27_chapter_twenty_six.txt:11 "Up in the literal clouds on the fifty-seventh floor in my apartment, I get a ping that a comment I made on a podcast made it to Fox News."）→ 原句1 + 证据表第1行。一致（施事：Fox News 报道她在播客的发言；改前核心论点「被听众与 Fox News 抓住」听众一侧原文无据，已收至提示类删除，见编单）。
- S2 与 Alex 同家 talent agency、六万美元半年定金请名人（:23 "I hire a talent booking agency (the same one Alex uses) that charges $60,000 for a six-month retainer to get “celebrities” on my podcast."）→ 原句3。一致（付款方 Sofia 付 agency，Alex 只是共用同一家）。
- S3 Aidan 收签名餐巾、拖进纹身店 insist 第一位有空 artist 纹签名（:32 续 "Aidan pockets it, and a few hours later he drags me into a tattoo shop insisting that the first artist available ink my signature."）→ 概览/论证结构纹身段（块外转述）+ 词汇 insisting/available/signature 例句。一致。
- S4 两条线意味着怀孕、抵达 Planned Parenthood 开门前与 Aidan 道别、Aidan 不得入内（:63 "Yeah, two of them means you are."；:70 "I get to Planned Parenthood five minutes before they open and say bye to Aidan. No visitors allowed."）→ 论证结构机构确认。一致。
- S5 次日 10 点手术、妈妈与哥哥飞纽约途中、Amalfi 全家行第一站（:82 "They’re able to squeeze me in the following morning at 10:00 a.m. while my mom and brother are on a flight to New York, the first stop in an incredible, nonrefundable, family-only trip to the Amalfi Coast for my birthday."）→ 证据表第5行。一致。
- S6 妈妈 21 岁怀她、她 30 岁 48 小时内处理掉而内疚（:89 "once a twenty-one-year-old pregnant with me, I feel guilty for being thirty and getting rid of it within forty-eight hours"）→ 原句5。一致。
- S7 回美后 Alex launch Unwell、十图泳装轮播配文 “I’m well”（:93 "Alex is launching a new media company called Unwell."；:105 "a ten-image roundup of me in a bikini on various boats and in hotel lobbies."；:108 "We post the carousel to the grid with the caption “I’m well.”"）→ 证据表第7行。一致（经理）建议不直接回应（:99 "My manager comes over and says we have to say something about it but not directly."）与改前 md 已标一致性，正确）。
- S8 巴哈马 day three 结束关系（:130 "On day three I end it with him."）→ 原句6 前置 + 证据表第8行。一致。

- 漏：无阻断。块外保留均已账面化：洛杉矶 bloated 与 Chinatown 版 Plan B（:45）、纹身餐巾（:32 续）、验孕对话与 :67 三小时独自查证（:51-67）、Planned Parenthood 验血尿检（:70）、Positano post-procedure belly 五周（:86）、绿幕标记/eclipsed 清单（:96/:111）、火烈鸟游行四十余自拍后加入（:157 "After I’ve taken my fiftieth flamingo selfie"）均在概览与论证结构转述，第15行取舍已明示（假条目见错单）。
- 编：①三小时对象编 — 改前「验孕棒两条线引发三小时争执」「争执三小时」两处（改后「她独自花三小时比对盒子说明书…」）；②酒店大堂方位编 — 改前「在酒店大堂边哭边刷」3 处+「大堂哭」1 处（:133 无地点，hotel lobbies 仅 :105 意大利轮播）；③「分手短信」取舍条目虚构 — 全章 text 一词仅 :142 "I text the concierge right away."，分手为 day three 口头结束（:130）、之前 :124 来电撒谎；④「犹他停摆」跨章承接无源 — 全章 Utah 0 命中（grep 已留痕）；⑤「一周两次夜生活」频次编 — :32 仅 Thursdays 一晚连三店 + Fri–Sun 恢复；⑥听众施事、私信媒介均为无据外推（:11 仅 ping/Fox News，:23 仅 flirt with）。
- 错：①数字施事 — 改前把 :67 "I spend the next three hours scrambling to prove the test wrong" 的 I 独自验证误挂为两人「争执三小时」（两条线对话在 :51-63 另成）；②块4主语 — 改前「她们每周四去…她们周五到周日」把 :32 "We do Thursdays…" / "We spend Friday through Sunday…" 的 Sofia+Aidan 误作女性复数「她们」；③第15行取舍账面 — 第6块列为「Alex 挪梗回应」实为块外段，实际第6块是分手后的 :133 哭刷视频，清单与_actual_六块不符；④「藏匿验证」无据 — :67 为比对说明书/googling false positives，非藏匿。

R4：6 块逐块人判——块1 bank account（asked 主语 I、受事 three dudes）、块2 disconnect 三连、块3 interview/flirt/hire（施事 I、agency 收费、Alex 共用）、块4 We 主语（改前错）、块5 内疚对照、块6 crying/brushing（主语 I、对象 self-help video），均「是」在讲本块引语，追问动词主语/受事除块4外与原文一致，块4 已修。

修正（就地已改，均为原文有据）：
1. 概览字数：改前「约 7,963（text/ 提取件，约 1,456 词）」+取舍「约 1,456 词」→ 改后「7,963（text/ 提取件，1,457 词）」+「1,457 词」（真值 len=7,963、split=1,457，python 实测；机检口径 1,456 差 1 按 split）。提示级，已修。
2. 三小时争执：概览下证据表、核心论点、论证脉络、一句话总结共 4 处「三小时争执/争执三小时」→ 改为「她独自花三小时比对盒子说明书…/三小时独自查证」（:67）。阻断级，已修。
3. 块4主语：改前「她们每周四去…她们周五到周日…亲热」→ 改后「她和 Aidan 每周四去…他们周五到周日…做爱」（:32 We）。阻断级，已修。
4. 酒店大堂：核心论点、证据表第8行、论证脉络、总结共 4 处「酒店大堂/大堂哭」→ 改为「分手后数小时边哭边刷」（:133 无地点）。阻断级，已修。
5. 取舍账面：「分手短信」虚构条目删除；第6块名「Alex 挪梗回应」改为「分手后哭刷视频」，Alex 挪梗整段移入未入选清单（:93-111 块外转述仍在论证结构）。阻断级，已修。
6. 无据词条：删「犹他停摆」承接；「一周两次的夜生活与周末恢复把身体交给 Aidan 照料」改为「每周四晚的夜生活与周五到周日的恢复作息，由 Aidan 牵手陪…」（:32）；「滑向藏匿验证」改为「滑向独自查证验证」（:67）；「被听众与 Fox News 抓住」改为「被 Fox News 抓住」（:11）；「私信调情/发私信」5 处改为「调情/对名人调情」（:23 flirt with）；块5病句「都不过值得留下的生活」→「都过着不值得留下的生活」；词汇 ordering 释义「点单、 ordering」→「点单」；总结「自己不过值得」同步改为「自己过着不值得」。余为提示级，已修。

结论：阻断 5 条（编：三小时对象、大堂方位、犹他承接、频次虚构；错：块4人称主语、取舍账面实为同一句群的两种表述拆开计）；提示 9 项（字数约数、听众施事、私信媒介、藏匿无据、块5病句、ordering 残词、身体交接夸大措辞、翻箱本人生活短语、总结不过值得）。改后重跑 bash scripts/chapter.sh EXIT=0。
