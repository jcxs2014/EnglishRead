# ch21 R3 对账

素读 8 条复验全命中（anchor[start:end]==anchor）。逐条对 md：

- S1 Sofia 短信问 Alex 是否比自己赚钱更多（text/ch21_chapter_twenty.txt:11 "You’ve been making more money than me?"）→ 概览原无此句。**编/漏已修**：开篇短信与 Alex "Yeah" 回复（:26 "Yeah, she replies, trying to make it sound chill."）已补入概览「章节定位」，阻断级漏项已修。
- S2 Alex 打包离开去 Pennsylvania（:14 "Alex packed all her shit and left for Pennsylvania after getting the citywide text:" + :17 "NYC has declared a State of Emergency to address COVID-19."）→ 概览/论证结构开篇。一致。
- S3 Sofia 打包最大托运行李箱备飞 Utah 与 Peter 同行（:20 "I’m doing the same, shoving everything I might need in my largest checked bag before my and Peter’s flight back to Utah."）→ 概览/论证结构。一致。
- S4 Alex 回电反复问是否工作更多（:32 "She repeatedly asks me if I think she does more work than me"；:32 ""Do I do more work?" she drones on."）→ 原句1。一致（施事：Alex asks/drones，Sofia 仅 ask to clarify，md 归属正确）。
- S5 Alex 问能否拥有 UNWELL（:53 "she asks if she can have it. HAVE WHAT? The word UNWELL??"）→ 原句5。一致。
- S6 六天后短信指控十四个月隐瞒私下交易含律师（:71 "you’ve lied relentlessly for 14 months about a side deal you did behind my back with Barstool to me and others (including our own attorney)"）→ 原句6。一致（方向：Alex 隐瞒对象含 Sofia 与律师，md 未反转；"Six days later" 在 :68，md 归属六天后正确）。
- 另两条素读已核：:11 短信问收入、:29 回电排练感（"she sounds like she’s rehearsed this exact phone call."）→ 论证结构电话段。一致。

- 漏：无阻断（开篇两处已在上 S1 补记）。块外保留均已账面化：Alex "Yeah" 故作轻松（:26）、回电无应答与一分钟后回拨（:29 "No answer, but when she calls back a minute later"）、录音猜疑（:35 "She must be recording, and is the world’s worst baiter."）、"Is she being held hostage?" 与粗口（:50）、无道歉无悔意（:59 "There’s no sorry, no trying to convince me Muji is lying, no remorse"）、挂断电话（:65 "We hang up."）均在论证结构/词汇表转述，未逐句切块（概览「块数取舍」已明示只取八个连续长段）。结尾两段（:80 "I don’t care about the money. I care about the lying."、:83 "Maybe this will be the nail in the coffin for me and Alex."）未切块、已入概览与一句话总结，取舍已账面化，不作阻断。
- 编：原概览「约 3,279（text/ 提取件，约 613 词）」数值与真值 len=3,279 / split=613 一致但带「约」字，且块数取舍行再现「约 613 词」，已改精确值两处（提示级，已修）。原文 "You edit in Adobe"（:38）施事为 Alex（对方剪辑），md 原句2「你在 Adobe 里剪辑」主语正确；"My value is more than 50%."（:74）主体为 Sofia 自我价值，md 未误植为对方，正确。原「UNWELL 归两人所有」措辞把 can have it 误读为共同归属，已改「UNWELL 该归谁」（提示级，已修）。余时序（空置公寓→回电盘问→录音警觉→工作反驳→在乎硬拐→UNWELL 归属→六天后短信→价值改写→钱与谎言落点）与原文叙述序同向，无倒置。
- 错：主语/施事抽查——原句3 原「她本可以去 Genius Bar 上课」把 "I would’ve taken a class at the Genius Bar"（:41）施事 Sofia 误植为 Alex，**阻断级施事反转，已改「自己本可以去…」**；原句4 中文理解原「做过的一切一切」重字、原句5 表达方式原「UNWELL 是大写口头禅专名」原文无口头禅据、原句6 表达方式原「one after the other 是一接一个词」缺「个」字，均提示级，已修（见下修正清单）。余块施事核：repeatedly asks 主语 Alex（:32）、extract a confession 施事 Alex/侦探比喻（:32）、You edit 主语 Alex（:38）、hard left 主语 She=Alex（:44）、makes/thanks 归属（:53）、lied 主语 you=Alex（:71）、add more value 主语 I=Sofia（:74）、measure yourself 主语 you 指 Alex（:77）——md 归属除原句3 外一致，无其余反转。

修正（就地已改，均为原文有据）：
1. 原句3中文理解（md:65）：原「她本可以去 Genius Bar 上课。」→现「自己本可以去 Genius Bar 上课。」（text:41 "I would’ve taken a class at the Genius Bar." 施事 Sofia）；阻断级，已修。
2. 概览章节定位（md:12）：原「UNWELL 归两人所有」→现「UNWELL 该归谁」，并补开篇短信问收入与 Alex "Yeah" 故作轻松（text:11 "You’ve been making more money than me?"、:26 "Yeah, she replies, trying to make it sound chill."）；阻断级漏项＋提示级措辞，已修。
3. 概览字符数（md:13）与块数取舍（md:15）：原「约 3,279（text/ 提取件，约 613 词）」→现「3,279（text/ 提取件，613 词）」；原「本章约 613 词」→现「本章 613 词」（真值 len=3,279、split=613，python 实测）；提示级，已修。
4. 其余提示级顺修：原句4中文理解（md:77）原「做过的一切一切」→现「做过的一切」；原句5表达方式（md:97）原「UNWELL 是大写口头禅专名」→现「UNWELL 是大写专名」（删无据「口头禅」）；原句6表达方式（md:109）原「one after the other 是一接一个词」→现「是一个接一个词」；论证结构证据表（md:24）与论证脉络（md:30）原「imagined 听众」英文残词→现「想象中的听众」2 处。
5. 可质疑处2（md:34）原「幽默借人亦无具体节目文本支撑」保留待核，不作改动（本章无节目文本可核，标未核）。

R4：8 块逐块人判——块1 repeatedly asks/maniacal/detective、块2 You edit in Adobe/paranoid、块3 social accounts/verbatim/Genius Bar（已修正施事）、块4 hard left/toddler、块5 hundredth time/UNWELL、块6 14 months side deal/attorney、块7 creativity/combined/menial/intangible、块8 fucking joke/insecure/pathetic，均「是」在讲这句引语；逐块追问动词主语/受事（asks 主语 She=Alex、edit 主语 You=Alex、would’ve taken 主语 I=Sofia、makes a hard left 主语 She、can have it 宾语 it=UNWELL、lied 主语 you=Alex、add more value 主语 I=Sofia、measure yourself 主语 you=Alex），除原句3 已修 1 处外与原文一致。

结论：阻断 2（原句3 Genius Bar 施事误植；开篇短信+Yeah 回复漏记）；提示 6（字数约数 2 处、归属措辞、重字、口头禅无据、缺字、imagined 残词 2 处计 1 类）。改后 bash scripts/chapter.sh EXIT=0。
