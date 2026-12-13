# ch16 R3 对账

素读 8 条复验全命中：1-suread.json 8 条 anchor[start:end]==anchor 逐条 True（start 97/228/626/1500/1215/2480/2652/3119）。逐条对 md：

- S1 回公寓向 Alex 复述经过（text/ch16_chapter_fifteen.txt:11 "giving Alex the rundown—where we went, what we did, what was said"）→ 论证结构首行「回公寓汇报全程并以疏离证明无变化」＋论证脉络引入段。一致（施事：Sofia 汇报、Alex 接收，md「先向 Alex 汇报全程」归属正确）。
- S2 仍是 28 岁（:11 "I’m still twenty-eight"）→ 原句1。一致。
- S3 Sami 曾是瑜伽教练、正因创始人/老板性骚扰起诉公司（:17 "Sami, and she was a yoga instructor at a studio but is suing the company for sexual harassment because of the founder—or maybe it was her boss? IDK"）→ 章节定位「以 Sami 为首的前任线索」＋可质疑处1「前任身份只经 Peter 转述」。一致（三层转述链 Peter→Sofia→Alex，信源不确定词 "or maybe it was her boss? IDK" 原文在场，md 未写成确证，正确）。
- S4 从未正式约会、只勾搭几个月（:47 "they ‘never dated, just hooked up for a couple months,’ and that she was ‘crazy’"）→ 可质疑处1「疯批标签单方叙述」＋论证脉络素材转化段。一致（施事链：Sofia 问 Peter 多久、Peter 回答二人之事；md 正确）。
- S5 转述短信「祝你和新女友好运、迟早会回来」（:35 "Good luck with your new girl, assuming that’s why you ghosted me, you’ll be back soon enough."）→ 证据表农贸市场行＋原句3 前置语境。一致。
- S6 等到情人节节目才公开化名（:75 "We wait for our Valentine’s Day episode to hard-launch his alias"）→ 证据表情人节行＋论证脉络＋总结。一致（施事：We 二人共等、情人节为公开节点；md「由排期决定」正确）。
- S7 节目中 Alex 说 Sofia 在 dating app 认识 Suitman（:78 "So Sofia met SUITMAN on a dating app"—Alex tees me up）→ 证据表盐湖城行＋总结「推出 Suitman」。一致（说话人 Alex、被介绍者 Sofia；md 正确）。
- S8 Peter 邀她去 upstate 共度周末、第一次同行（:88 "When Peter invites me to spend the weekend with him upstate"；:88 续 "It’ll be our first-ever trip together, which is big."）→ 证据表收行李行＋原句4。一致（邀请者 Peter、出行者二人；upstate 译「州北部」在 :88 "I don’t actually know what going upstate entails" 语境下成立，非编造方位）。

- 漏：无阻断。块外关键情节均已账面化，经论证结构/词汇表转述：:14-17 Sami 姓名追问与性骚扰起诉、:23-29 农贸市场索看与 Peter 先抗拒后出示（"He tried not to at first but knew that wasn’t an option."）、:41-44 Sofia 要找 Sami、Alex 上 burner account（"I’m getting on my burner account," she squeals.）、:53 Diplo 派对短信原文、:59 嫉妒环节提议（"We HAVE to make that a segment"）、:65 MacBook 记题三问、:75 dresses so nicely 定名依据（"he’s the first guy I’ve dated who dresses so nicely."）、:81 盐湖城沙发自述、:88 Taylor「too crazy」与 Melody 来访两例。概览块数取舍已明示五拍取舍；5 块覆盖全章骨架，未切块者均为对话碎段，证据表已转述，不构成无账面漏项。
- 编：①章节定位「Part II 续篇」——/usr/bin/grep -rn "Part II" 全部 text/*.txt 退出码 1 零命中，本章 text 内亦无（本章 grep 退出码 1）；该短语仅为编辑定位语、无原文逐字依据，标「未核」不改（无反证不判阻断）。②章节定位「紧接上一章在 Raya 遇见 Peter 之后」系跨章承接语，ch15 text:11 "I match with a guy named Peter on Raya over the holidays." 退出码 0 命中为据，不得删（与样例承接语判定同口径）。③时序复核：汇报（:11）→追问 Sami（:14-17）→农贸市场索看（:23-29）→短信宣读（:35）→找人钩子（:41-47）→嫉妒环节（:53-65）→改名定案（:71）→情人节推出与 Suitman 开场（:75-84）→周末邀约与愧疚（:88）→程序总判（:91-94），与原文叙述序同向，md 论证脉络同序，不倒置因果。
- 错：逐块主语/施事复核（详见 R4），无归属反转。两处措辞与原文不完全贴合，本轮按「真缺陷就地改、拿不准标未核不改」处置如下：③字数：原概览 :13「约 4,215（text/ 提取件，约 765 词）」、:15「本章约 765 词」带约数且与真值 split=766 不符（机检 counts.words=765，差 1 来自 :23 行尾孤立引号 token "”"，纯标点 token 只此一个）、len=4,215，已统一改精确值（:13、:15 各一处；:15 原文「各块 32–47 词」误写，原句3 为 48 词（机检 block words [42,40,48,32,47]），一并改「32–48 词」）。④词汇：删进阶 Valentine/character/anonymous 三条普通词注水（创建卡「分档不注水」）；mentioned 由进阶降至基础保留；underwear 释义「内衣」改「内裤」（:88 "fill it with underwear and socks" 与袜并列、装行李袋语境，指内裤）；基础栏 guy jealous 置顶（:65 例句含此短语）、show 次之。剩余两处提示级含糊未改：证据表「盐湖城沙发遇见往事被念成开场白」——原文 :81 为节目内回溯盐湖城处境作开场，:78 Alex 提词、:81 Sofia 自述、:84 "And I’m off to the races"，「遇见往事」四字含糊但实质（私人回溯为节目供稿）成立，标提示·未改，不凭印象改写；论证脉络「先想如何对 Alex 交代」中「交代」略重于 :88 telling，标提示·未改。

修正（就地已改，均有逐字依据，与 git diff 一致）：
1. 概览字数：原 :13「约 4,215（text/ 提取件，约 765 词）」、:15「本章约 765 词…各块 32–47 词合规，且不跨段缝合」→ 现 :13「4,215（text/ 提取件，766 词）」、:15「本章 766 词…各块 32–48 词合规，且原句 3 三处省略均为同段内连续省略」（真值 len=4,215、split=766，python 实测；机检 765 差 1 因 :23 孤立引号 token，证据文件双口径并记）；提示级，已修。
2. 词汇表进阶栏收尾：删 Valentine/character/anonymous 三条普通词注水；underwear 释义「内衣」→「内裤」（:88 依据）——提示级，已修。现进阶 7 条：assuming/thoughts/cringiest/verbatim/underwear/together/business，与原序一致。
3. 词汇表基础栏补缺降档：guy jealous 置顶（:65 依据），show 次之；mentioned 由进阶降至基础保留（:14 依据）——提示级，已修。词条总数 27→24（删 3 条）。
4. 无阻断级误读需改（施事归属、时序、承接语经核均正确）。

R4：5 块逐块人判（追问每动词主语/受事、归属回 by/to/from/of）——
- 块1（:11 原句1）：主语 I / Alex and I、受事 Peter 及三项抽象名词，动词 revert/investigating/searching 主语均为二人，md「回到侦查老本行、翻查残片」与原文一致。是，在讲本块引语。
- 块2（:23 原句2）：外层叙述者 Sofia、内层 Peter 被引（he just said）、再内层 Sofia 回话（was like），三层主语分明；md「坦白在公共场合先发生，索看紧随其后」与 :23 一致。是。
- 块3（:71 原句3）：主语 I / We、动作 tell/read/change/say，宾语 texts 及三组改名对象（her name→Becky、Diplo’s name→Drake、Peter→a guy I’m seeing），md「内容全留、名头全换」与 :71 一致；省略号三处均为同段连续省略，机检四段全命中。是。
- 块4（:88 原句4）：主语 I、宾语 Alex（telling 的对象）、abandoning/bailing 的受事 her 与 pact，md「为要告诉 Alex 而焦虑、背弃默契」与 :88 一致。是。
- 块5（:91 原句5）：主语 we（make…joke）、boys、they，判定对象 boys，md「男生只剩可疑与扁平两项、贬义梯度」与 :91 一致。是。

结论：阻断 0；提示 6 项已修 3 类（字数 2 处、注水三条删除＋underwear 释义、mentioned 降档＋guy jealous 置顶）；未核 2 项（Part II 短语、证据表含糊措辞＋「交代」近义问题，合并记未核不改）——细目以 4-verdict 断言表为准。改后 bash scripts/chapter.sh EXIT=0，verdict ok。
