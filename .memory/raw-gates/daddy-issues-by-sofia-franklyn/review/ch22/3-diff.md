# ch22 R3 对账

素读 8 条复验全命中（anchor[start:end]==anchor，python 实测 True）。逐条对 md：

- S1 Sofia 与 Peter 逃犹他（text/ch22_chapter_twenty_one.txt:14 "With the impending shutdown of New York, Peter and I flee to Utah."）→ 概览/论证结构。一致（「纽约封城前夕/封城空窗」系 impending shutdown 的意译，非已发生的封城事实，已改「即将停摆之际」）。
- S2 第五天 Dave 来电（:26 "My phone pings on day five in Utah. Incoming call from Dave."）→ 概览/核心论点。一致。
- S3 Alex 愿当天从宾州来录（:50 "she was willing to drive in from Pennsylvania that same day and could be in the studio in an hour"）→ 论证脉络转述。一致（施事：Alex 提出 → Dave 转述，非 Dave 本人开车）。
- S4 Barstool 50% / Alex 50%（:89 "No. If it's not both of you, then Barstool gets fifty percent and she gets the other fifty"）→ 分拆方案。一致（条件从句 if it's not both of you 为前提，已在改后文面保留「若非两人一起」；原「两人各半/各自单飞」易误读为各持一半，已改：两人各自办节目系 Sofia 单开 + Alex 经转述单飞，非对等各半）。
- S5 Daddy Speaks 十二分钟前新节目（:142 "There's a new episode as of twelve minutes ago titled "Daddy Speaks.""）→ 核心论点。一致。
- S6 Peter 转述 Scooter 愿谈（:120 "He wants to talk to you if you're open to it."；主语 He 指 Scott/Scooter，:114-117 "spoke to Scott… Scooter Braun"）→ 论证结构。一致（施事链 Peter ← Scooter，md 未误作 Dave 邀请）。
- S7 两天后 Dave 转发 Page Six（:237 "Two days later Dave retweets a Page Six press release—SCOOTER BRAUN GETS INVOLVED WITH CALL HER DADDY GIRLS."）→ 时序：转发在 Scooter 长谈（:197-233）之后、第二次 rushed 通话（:255-270）之前。一致（原脉络未倒置该时序；「撤手」系叙述者推测链，见下「错」）。
- S8 Crompton 短信已读无回（:297 "Crompton thats all im gonna say."；:303 "Read. No reply."）→ 一句话总结。一致（受事 Alex 已读、未回；施事 Sofia 发送 :291）。

- 漏：无阻断。块外保留均已账面化并在原 md 有据：Dave 投票（:50 "Who do you like more, Sofia or Alex?"）、Alex 说 Sofia 要毁约（:62 "you're never gonna sign… trying to blow up the deal"）、Sofia 否认留在节目（:71 "I wanted to leave but agreed to STAY"）、thirty-something minutes 与 gender discrimination 指控（:163/:166）、Scooter 家庭与 Taylor Swift 篇（:197-203）、Erika 泄密推测链（:264 "Scooter went to her, she went to Dave, Dave went to the press"）、Ben Davis 经纪线（:240-249），均在论证结构转述，未逐句切块（概览「块数取舍」已明示短对话不跨段缝合）。本章素读 8 条转折点（逃犹他→第五天来电→分拆→公众选边→账号锁→Scooter 劝和短信）均进核心论点/脉络，无漏转折。
- 编：① 概览字符数「约 13,256（约 2,372 词）」与真值不符：python 实测 len=12,806、split=2,372（text/ch22 全文）。已改精确值 12,806（2,372 词），块数取舍行「约 2,372 词」同改去「约」（提示级，原数值 13,256 属数字错误，按阻断口径就地改）。② 时距「次日」：原文仅有「次日 rage hangover」（:133 "I wake up with a rage hangover"）与 Daddy Speaks 的 Thursday（:139 "Call Her Daddy comes out Wednesday night and it's Thursday"），无「电话次日发节目」的明示时距；原 md 核心论点/总结「次日 Dave 的公众节目」补入了未核实的天数差。已删「次日」，改「随后」（提示级无据外推，已修）。③ 「战后第一通」：原文 :41 "one-on-one, outside of the Barstool machine, without Alex by my side" 只坐实首次一对一脱离机器，无「战后」时序词。已删「战后」，改「第一次脱离…」（提示级，已修）。余：章节定位「Part III 开篇」系书内编排标注（非本章 text 内句），属导航层承接语，不构成凭空情节；「犹他避难的停摆」等取舍语与原文 :20 无节目无发布同向，不另改。
- 错：① 五十/五十归属：原文 :89 Barstool 与 she（Alex）各 50%，条件为 if it's not both of you；原 md「两人各半/各自单飞」「Alex 单飞拿走一半」把「若非两人一起」的条件吞掉、且「两人各半」可误读为 Sofia 与 Alex 平分。已改三处：章节定位、核心论点、一句话总结均写明「若不是两人一起则 Barstool 与 Alex 各半、Sofia 可单开新节目」（阻断级数字施事错，已修）。② Scooter「撤手/调解失效」的因果链：原文 :264 "I'm assuming that's how it happened. Scooter went to her, she went to Dave, Dave went to the press." 明示 I'm assuming；原 md「迅速撤手」「外部调解失效」写成事实确定。已改「在叙述者推测链下转向/转为劝和」「在叙述者眼中撤手后」（提示级：推测写成事实，已修；md 可质疑处 3 原已标推断，保持不动）。③ 账号归因：原文 :175 "I think it's Dave's doing, not Alex's. Or at least I hope it is." 为推测+愿望并写；原 md 证据表「推测是 Dave 所为」正确，未写成事实，保留（见 4-verdict「已核实为正确」）。④ 「深夜」：原文账号发现处（:175）无时间词，前文仅 :139 "not even nighttime? Right?" 指新节目发布时间，与登录时点无关。证据表原「深夜登录」属添油时点，已删「深夜」（提示级，已修）。⑤ Dave「我信 Alex」公开选边：原文 :145 "I tend to believe Alex. And I know Peter Nelson fucking hates us." 说话人为 Dave（节目声音 :142 "It's Dave's voice over the feed"），I 为 Dave、us 指节目二人；md「当众说相信 Alex 并点名 Peter 恨他们」与原文一致，无施事反转（见 R4）。

修正（就地已改，均为原文有据）：
1. 概览字符数:13：原「约 13,256（text/ 提取件，约 2,372 词）」→现「12,806（text/ 提取件，2,372 词）」（python len=12,806 split=2,372）；块数取舍:15「约 2,372 词」→「2,372 词」。提示级约数/数字，已修。
2. 章节定位:12 / 核心论点:19 / 一句话总结:210：原「战后第一通一对一」→现「第一次脱离节目机器与 Alex 在场的一对一电话」（text:41）；原「两人各自办节目/两人各半、各自单飞/Alex 单飞拿走一半」→现「若不是两人一起则 Barstool 与 Alex 各半、Sofia 可单开新节目」（text:89）；原「纽约封城前夕/在纽约封城…后」→现「纽约即将停摆之际」（text:14）。阻断级条件/数字施事 1 条 + 提示级时序词，已修。
3. 核心论点:19「次日 Dave 的公众节目」→「随后 Dave 的公众节目」（text:139 仅 Wednesday/Thursday 对照，无次日发节目明示）；「Crompton 一语三关…最后一搏」→「Crompton,thats all im gonna say 把求和写成未获回应的收束」（text:297 逐字）；「Scooter…迅速撤手，转而劝她」→「在 Dave 转发新闻后 demeanor 转为 rushed，此后在叙述者推测链下转为劝她」（text:258/264/270）；章节定位「调解把她推向主动求和」→「由调解信号转为劝和」（text:194 幻想句 "propose buying Call Her Daddy" 为 Sofia 幻想，非 Scooter 承诺）。提示级，已修。
4. 证据表:28「深夜登录」→「登录」（text:175 无时间词）；证据表:29「Scooter 转向劝她…求和的最后一扇门关上」→「Scooter 在叙述者推测链下转向劝她…求和未获回应」（text:264 I'm assuming；:303 Read. No reply.）；论证脉络:31「封城前逃犹他/分拆方案（两人和好、或各半、或 Sofia 单开）/外援撤手（Scooter 劝和、Dave 转发新闻）」→「即将停摆逃犹他/若非两人一起则 Barstool 与 Alex 各半/外援转向（Scooter 在推测链下劝和、Dave 转发新闻置于此前）」（text:14/:89/:237）。提示级，已修。
5. 原句4中文理解:78「圣诞派对后要求开除她的请求」→「圣诞派对之后要求开除她的请求」（去「后」重字：原文 :77 "post–Christmas party request to fire me" 主语 her 指 Alex、me 指 Sofia，md「她/自己的」对应一致，仅措辞）；原句6为什么:106「， kinship」→「，kinship」（去多余空格）；原句9为什么:142「等待换回应答」→「等待回应」（去拗口重字）。提示级，已修。

R4：9 块逐块人判（只答「这段中文是不是在讲这句引语」+ 追问动词主语/受事/归属）：
- 块1 There are no episodes…（:20）：中文讲停摆清零与 nameless→fixating，主语 I/Sofia、受事 episodes/Instagrams/strategy 与原文一致。✓
- 块2 Look, it's been weeks…（:44）：中文讲 Dave 数周账单与 kicking 电球比喻，主语 Dave/I 与 you girls（Sofia+Alex）归属正确，replace you guys 受事为两人。✓
- 块3 She came to me with a plan…（:56）：中文讲 Alex 带计划、Dave 需要节目、给 Sofia 单开橄榄枝；She=Alex、I=Dave、You=Sofia，promote 受事 your own show 一致。✓
- 块4 I know you two have your own relationship…（:77）：中文讲私下关系清单；you two=Dave+Alex、I=Sofia、her request 施事 Alex、their meeting 施事 Dave+Alex，无「谁欠谁」反转；hopes he is on-air 中 he=Dave 一致。✓
- 块5 I fill my mom in…（:108）：中文讲转述升调与母亲合火；I=Sofia、she（matches my fire/concludes）=mom，devil's advocate 缺席归属正确。✓
- 块6 It's impossible not to think about Alex…（:142）：中文讲同类感 kinship；I=Sofia、Dave's radio voice 施事 Dave、our baby 指节目，will 对 Alex 的同感推测（must be feeling/thinking）与原文 must 模态一致。✓
- 块7 On impulse I pull up…（:175）：中文讲冲动登录与密码全改、归因为推测；I=Sofia、passwords 施事被动（changed by 未明示）未误指认，Dave's doing 标「以为」与 I think … hope 一致。✓
- 块8 He mentions he knows Erika…（:206）：中文讲不笑与 name-dropped；He=Scooter（上下文 :191 "Hey, it's Scott"）、I=Sofia、Erika name-dropped him（him=Scooter）方向正确，无反转。✓
- 块9 This is not me begging…（:291）：中文讲求和短信否认乞求与互欠对话；This=本条短信、I=Sofia、you=Alex（上下文短信线程），People fuck up 施事泛指未误指 Alex，owe it to each other 双向归属正确。✓
形态：章节定位/核心论点/证据表/脉络中的「Scooter 转向」在改后均带推测限定语，未把I'm assuming句写成事实（块内未选该句，归属靠脉络层限定），与块8主语 He 打通一致。

结论：阻断 1 条（概览字符数 13,256 与真值 12,806 不符，含 2,372 词「约」字，及「两人各半」吞掉 if it's not both of you 条件——条件句误读与数字施事同条并记）；提示 9 项（「次日」时距无据、「战后」添词、「封城」已发生误读、「深夜」添时点、「迅速撤手/最后一扇门」推测写成事实、「一语三关/最后一搏」夸大意象、「结果」类微修 3 项见修正5）。改后 bash scripts/chapter.sh EXIT=0。
