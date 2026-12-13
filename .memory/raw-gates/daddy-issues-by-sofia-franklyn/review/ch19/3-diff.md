# ch19 R3 对账

素读 8 条复核通过（1-suread.json，anchor[start:end]==anchor）。逐条对 text/ 与 md 复验：

- S1 十点发送数月草稿（text/ch19_chapter_eighteen.txt:17 "We press Send at 10:00 a.m. the next morning on the draft we’ve been crafting for months."）→ 论证脉络「数月打磨草稿后按下发送」+ 词汇 crafting 例句（md:168）。一致。
- S2 每人每年保底 $1M（text:60 "Minimum guarantee—$1M each, per year"）→ md 论证脉络原只写「保底」无数字，已补「每人每年 100 万美元保底」（md:30）。已修（提示口径，但取证已闭环）。
- S3 Dave 拒绝接洽仅直播点名（text:44 "Dave refuses to engage, save for a mention of us on his live radio show"）→ 论证脉络「Dave 只在直播里点名表收到不批准」。一致；信号义「request was received and not granted」（text:44 续句）在脉络以「表收到不批准」概括，不构成漏。
- S4 五五分成被数周无视（text:57 "50/50 split of all revenue derived from Barstool’s exploitation of the property"；text:51 "Dave and Erika spend weeks refusing to set up a negotiation meeting"）→ 块2 + 脉络「五五分成」并列。一致。
- S5 Alex 母亲算出至少 $3.8m（text:73 "at least $3.8 million in 2018 alone"；"Alex’s mom … helps us calculate exactly"）→ 块3。一致（施事：母亲 helps us calculate；对象：we’ve made the company）。
- S6 五月无回应（text:73 "Five months after sending our initial email, and there’s still no sign of cooperation or recognition from Barstool."）→ 块3。一致。
- S7 理想离场全部 IP 与账号（text:86 "we get all IP including episode catalog AND all CHD social media accounts"；text:89 "no threat of defamation upon departure from either side"；text:83 "This would be our ideal departure"）→ 核心论点与证据表「节目资产与社交账号归两人、双方互不以诽谤相胁」。一致（either side 双边义已核，见 4-verdict「已核实为正确」）。
- S8 Dave 低价 50 万无酒类永久权（text:115 "a lowball offer—$500,000 each with no alcohol ownership rights in perpetuity."）→ 块5。一致；另 text:115 续 "We’ll get the IP after staying another year" 为「再留一年才给」，非「多年才谈」（见编·阻断2）。

- 漏：无阻断。9 块（原句1–9）+ 论证结构覆盖谈判主链；块外保留均已账面化：回城短信与 trenches 表白（text:11、:14）、Dave 直播点名与 Erika cosplay good cop 避谈要点（text:44、:47）、Penn 收购推断（text:67 "about to get bought by Penn Entertainment"）、couch epicenter（text:70）、Kesha outro 与 go dark（text:99、:102）、helmet 玩笑（text:109 "tell him to bring a helmet"）、鱼缸公寓与 Alex panicky 坚持留下（text:112、:118）、2 DEALS 2 GIRLS 文档（text:133）、Sonja/Bethenny 日常（text:148）、unwell 重建（块8）、Instagrams 宝宝之争（text:163）、FaceTime 收束（块9）。原唯一数字缺口 $1M 已补（md:30）。
- 编·阻断 2：
  1. 「续约后多年才谈资产」与原文不符——text:115 "We’ll get the IP after staying another year"、text:127 "own our IP after a year"，为一年而非多年；核心论点原「一年后才谈节目资产」把 get 软化为谈。已改（md:19「再留一年才给节目资产」；md:27「再留一年才给资产」；md:193「高楼公寓」同步）。
  2. 「八位数级收入」位数错——text:73 "$3.8 million" = 380 万美元，为七位数。已改 md:30 为「仅 2018 年至少三百八十万美元收入」。
- 编·提示 13（均已修）：
  1. 概览约数三处→精确值：md:13「9,922（text/ 提取件，1,756 词）」、md:15「本章 1,756 词」（真值 len=9922、split=1756，python 实测）。
  2. md:193「凌晨」→「前一晚…次日上午十点」（text:14 "the night before we send our email"、text:17 "10:00 a.m. the next morning"）。
  3. 公寓缺 high-rise：text:109 "his Meatpacking District high-rise" → md:12/:19/:27/:193 补「高楼公寓」（原仅「公寓」）。
  4. 块5「顶层」→「天台」（text:115 "rooftop"）；「永久有效的酒类所有权」→「永久期限内的酒类所有权」。
  5. 块5为什么「永不给酒类权利」→「酒类权利永久不归」（text:115 "no alcohol ownership rights in perpetuity"，语序贴原文）。
  6. 核心论点「被无限期搁置」无据→「被搁置」（text:67 律师称 "renegotiate before our term is up"，无无限期语）。
  7. 「互相证明对方在证明自己」乱序→「互不相让地各自证明己方观点」（text:172 "trying to prove ourselves on diametrically opposed points"，主语双方各自 prove ourselves）。
  8. 脉络「Peter 六小时会议」漏 nearly→「近六小时会议中 Peter 收声」（text:136 "It’s nearly a six-hour meeting, but Peter stays mostly quiet"）。
  9. 「谈判成为三人的日常独白」归属错→「谈判成为 Sofia 头脑中的日常独白」（text:148 "Deal points are a never-ending monologue in my head all day"，my = Sofia）。
  10. 脉络「多好的代表本可避免走样」→「若当年更有经验的代表本可避免走样」（text:23 "had had the benefit of more experienced representation … we would have done things very differently"）。
  11. 块4为什么「生理反应」无据外推→「停更的念头由此被推到台前」（text:96 反问 "Why are we contributing quality content … to an IP we have no ownership over?" 无生理语）。
  12. 块8句子结构「名词从句作主语」语法误标→「名词短语作主语」（text:157 "Any phrases we popularize … we will re-create"，Any phrases… 为名词短语主语）。
  13. 块9表达方式「拒绝被写成不倒下」roll over 误译附加→删（text:175 "I just don’t want to roll over on all the points"，roll over = 屈服让步，无身体不倒义）。
- 错：无施事反转。逐块追问动词主语/受事（R4）：块1 we proudly feel / would have done（text:23）；块2 Dave&Erika spend weeks refusing / they hitting us up / we send（text:51）；块3 mom helps us calculate / we’ve made company（text:73）；块4 we make fraction / we contributing to IP we have no ownership（text:96）；块5 he(Dave) makes comment to Alex / I don’t process / Dave starts meeting（text:115）；块6 Bruce confirms / He(Sofia) sees what I do / Barstool continues to collect（text:127）；块7 I(Sofia) need his(Peter) support / he agreed / he said（text:142）；块8 I think / we popularize / we will re-create（text:157）；块9 I ask Alex / I tell her we can stay（text:175）。全一致。块5「她还没来得及细想」指叙述者 Sofia（I），与 Alex 上下文略歧但宾语正确，不单列阻断。
- 黑块第一人称复数 we 作施事，md 中性化「两人/她们」无反转；律师转述方向（text:67 "maintains that … we want to renegotiate before our term is up"）md「律师只谈期限未到」正确。

R4：9 块逐块人判——块1 发信定性、块2 拖延索取、块3 五月数据、块4 为无所有权节目供稿、块5 公寓低价条件、块6 所有权解码、块7 伴侣划界、块8 重建论、块9 留守让步，均「是」在讲本块引语，动词主语/受事归属与原文一致。

结论：阻断 2 已修；提示 13 已修（另 $1M 数字补写计入改动清单，不另计提示，以保 3-diff 与 4-verdict 计数一致）；未决 1（Part II 定位无 ch19 内直据，靠邻章互证保留，见 4-verdict）；改后 bash scripts/chapter.sh EXIT=0。
