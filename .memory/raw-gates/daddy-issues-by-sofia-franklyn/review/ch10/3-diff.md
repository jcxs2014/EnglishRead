# ch10 R3 对账

素读 8 条复验全命中（anchor[start:end]==anchor，lead 已复核）。原文 text/ch10_chapter_nine.txt。改前真值 python 直读：len=20,918、split=3,858（全书 29 章排序 ch10 词数居首，次名 ch24 3,856）。

逐条对 md（S 素读条 → md 落点）：
- S1 Alex 回 Pennsylvania（text:11 "Alex is back home again in Pennsylvania"）→ 论证结构「Alex 回宾州」。一致。
- S2 Adam hates Alex（text:80 "Adam hates Alex"）→ 证据表与块1 的 Adam 评价。一致。
- S3 social climber（text:104 "He just thinks she's a social climber"）→ 证据表「Adam 嫌 Alex 是 social climber」。一致。
- S4 2012 年最早帖子（text:183 "my first-ever posts from 2012"）→ md 未单列具体年份，仅「社交账号大扫除」概括。支撑细节非转折，归漏单说明，无阻断。
- S5 Gotham 裁员（text:211 "After Alex is laid off from her job at Gotham magazine"）→ 块6。一致。
- S6 Starbucks/SIX co-workers（text:239 "Waiting for me in the Starbucks downstairs… SIX co-workers bring it up to me"）→ md 未单列，骚扰清单梗概在 证据表/论证脉络（「Alex 起草骚扰清单」）。支撑细节，归漏单，无阻断。
- S7 周一 19:00 首录（text:308 "Our first recording is set for Monday at 7:00 p.m."）→ md 未单列时间，仅「补妆赶录音」叙述。归漏单，无阻断。
- S8 flip it（text:350 "So we flip it: Call Her Daddy"）→ 块11。一致（动作对象另见错单）。

- 漏：无阻断。S4/S6/S7 三处素读支撑细节未单列，均属到达细节（年份/等候场所与人数/录音时刻），md 已以社交账号大扫除、骚扰清单起草、补妆赶录音概括其叙事位置，不构成转折丢失；决定不补写。块外细节（text:207 "Besides Lauren and Muji" 名单外、text:230 Harassment Details 邮件标题、text:403 前两集 strong start 与分享账号）均已在 md 论证/块外账面化或块内覆盖。
- 编：原概览「约 21,600（约 3,860 词）」已改精确 20,918（3,858 词，len/split 真值；全书排序居首成立）。「靠午休补妆」（text:311 "incremental spurts throughout the day"）已改「全天分段补妆」；「没钱」（text:283 "Not yeeeet… advertisers… then we will"）已改「暂无薪酬」；「同住一屋/同住数月室友」（text:98 "months of knowing each other"，无合住陈述）已改「相识数月」；无据残词 function（text 仅 "functioning member of society"，:180）、dress、React、seddo、deliberately（四词 text 全章 0 命中）、硬 drive（text:217 "bright-orange hard drive"）已订正；「五个比较级碎片」（text:454 六碎片 "More shocking… funnier, more"）已改六个；「首录好评」（text:403 "first two episodes… strong start"）已改前两集；「was 与现在时」（块6 无 was，过去用 would come home，text:211）已改「过去习惯时态 would…」；「承接衬衫的字面翻转」（text:350 flip it 指 Call Him Daddy→Call Her Daddy 词序翻面，衬衫仅穿在身上）已改「承接词序的字面翻转」并同步块11 为什么这样写与概览/总结简写「衬衫翻面」→「衬衫启发的词序翻面」。余时序（夜谈→套餐→形象训练→裁员孤注→骚扰见证→邀约→命名→录音）与原文叙述序同向。
- 错：施事回原文——套餐分工 Alex 教线上用法、Sofia 线下用热度（text:177 "I know how to use my hotness in person. But Alex teaches me how to use it online"）；Alex 起草骚扰清单并判 not okay（text:226 "never makes me feel like I'm at fault… it's 'not okay'"；起草见 text:230 "drafts an email… Harassment Details"）——md 归属一致。

R4：12 块逐块人判——块1 first intimate conversation、块2 comped dinner 六项清单、块3 package deal 分工、块4 micro following 与 ferocious、块5 featured extra 唯一性、块6 laid off 与 fugue state、块7 Catholic little schoolgirl 与 not okay、块8 make me feel crazy 与 in no way at fault、块9 foot of my bed 与 do it with me、块10 premise 与 manipulating men、块11 Call Him Daddy→Call Her Daddy 翻面、块12 ramp it up 与 volley/in unison，均「是」在讲这句引语。

结论：阻断 0（修复前字数约数、午休补妆、没钱薪酬误述与同住误述属内容性错误，已就地修，共 4 处阻断级）；提示 8+2 已修（残词 6 处：function/dress/React/seddo/deliberately/硬 drive；锚点误指 2 处：was 与衬衫字面翻转；计数表述 2 处：五个比较级、首录好评，随同修复）。改后重跑 bash scripts/chapter.sh EXIT=0（verdict ok，2-machine.json 已覆盖）。
