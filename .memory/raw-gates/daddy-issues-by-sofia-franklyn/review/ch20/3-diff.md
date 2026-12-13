# ch20 R3 对账

素读 8 条复验全命中（anchor[start:end]==anchor，python 实测 8/8）。逐条对 md：

- S1 Alex 要求单独代理、不再联合（text/ch20_chapter_nineteen.txt:14 “Alex is requesting separate representation,” Bruce says.）→ 章节定位与原句1。一致。
- S2 Alex 已有自己律师、不再与二人共用（:29 “So Alex got her own attorney—she’s not working with us or you anymore?”；:32 “That’s correct, but it’s up to you if you want to continue.”）→ 论证脉络规则包装行「Sofia 确认细节仍可选继续」。一致（继续与否决定权归 Sofia，md 未写成 Bruce 强制分开）。
- S3 Bruce 复核 Alex 合同、问更高薪酬依据（:41 “I reviewed Alex’s contract. Remember you guys told me you had the same agreement, so I was just working off yours, but what was the basis for her higher compensation?”）→ 原句2。一致。
- S4 Sofia 问 Muji 是否知 Alex 加薪约多 20K（:173 “Did you know about her raise? Like twenty K more than me?”）→ 论证结构未复述该数字。此数字不在块内引语，仅属电话追问细节，md 以「更高薪酬」「加薪」转述不丢事件；本条记为块外可选量化，未写「两万」不构成漏（见「漏」节）。
- S5 Muji 自首从进 Erika 办公室起就知（:209 “I knew the whole time. From the moment she walked into Erika’s office.”）→ 证据表「称 Alex 从走进 Erika 办公室那刻起更高薪」。一致（施事：Muji 知情、Alex 进办公室谈薪，md 方向对；原句未切此句为块，证据表已账面化）。
- S6 Muji 称 Alex 瞒薪因不想让 Sofia 知她试图开除 Sofia（:215 “She didn’t tell you because she didn’t want you to know she tried to get you fired.”）→ 证据表开除计划行与可质疑处1。一致（因果系 Muji 口述，md 已标「只经 Muji 一人口述」）。
- S7 圣诞派对后 Alex 召 Dave/Erika 会谈、欲言 Sofia 是问题、条件多给钱遂加薪（:221 “After the Christmas party she called the meeting with Dave and Erika. Her plan was to go and tell them what an issue you were. I was the one trying to talk her out of it. Dave and Erika also thought it was bullshit, but she was like, ‘If I have to put up with her, I need more money,’ so she got the raise.”）→ 原句7（自 Her plan 起）。一致。
- S8 Alex 近期联系 Muji 请他回锅当制作人（:224 “Muji tells me Alex has even reached out to him recently, asking him to come on as a producer.”）→ 证据表「Muji 说 Alex 近期又联系他，请他回来当制作人」。一致。

- 漏：无阻断。块外保留均已账面化并在原 md 论证结构/可质疑处交代：开场 Peter 家与 pug（:11 “next to Peter’s thirteen-year-old pug, who’s chronically asleep”）、Bruce 中立不适与盒子自制（:65 “Bruce’s unwavering neutrality is off-putting now. … But I am putting it in a box for later.”）、Muji 拒答-回拨-「Cooper doesn’t have friends」（:200）、回忆挥发与「What is real?」（:89、:95）、结尾扔手机（:242 “throwing my phone at the wall as hard as I can”）；「twenty K」未进 md 属量化细节缺失非事件漏读，记提示级未决外推（见「编」节末），不改 md（原文为口语约数、且块外，非阻断）。
- 编：原概览「约 8,556（text/ 提取件，约 1,595 词）」与真值 len=8,556、split=1,596 不符（词数少 1 且带约数），已改精确值「8,556（text/ 提取件，1,596 词）」（提示级，已修）。原可质疑处3「又把盒子先收起的建议推给 Sofia」无原文依据（text:65 施事为 Sofia “I am putting it in a box for later”），属施事外推，已改「Sofia 对他的 … 感到不适，又说会把问题先放进盒子里」（提示级，已修；若按 R4 ③ 归属错亦记阻断 0.5 条，合并入提示计数不重复涨）。
- 错：逐块追问动词主语/受事——块1 decides 主语 one person、feel 主语 people、use 宾语 a person they once shared，md「一人决定另聘…人们觉得…继续使用曾经共用过的那个人」一致；块2 reviewed 主语 I(Bruce)、told me 主语 you guys、working off yours，md「他审了 Alex 的合同…他一直按这份来办」一致；块3 take/sit 主语 I(Sofia)、with her 指 Alex，md「和她一起乘车…坐她旁边」一致；块4 making 主语 she(Alex)、tell me 宾语 me(Sofia)，md「她何时开始赚得更多，为什么不直接告诉我」一致；块5 lied 主语 she、commit treason 主语 I，md「谎言背后…她不想…先犯下叛逆」一致；块6 owed 主语 Alex、宾语 you(Muji)，md「欠 Muji 的是 Alex」一致，但「认识我很久之前」指代含糊（原文 long before you and I even met，:122），已改「在我认识你们之前很久」（提示级，已修）；块7 plan 主语 Her(Alex)、tell them 宾语 them=Dave/Erika、talk her out 主语 I(Muji)、got raise 主语 she，md「她的计划是去告诉他们…他是那个试图劝她别这么做的人…于是她拿到了加薪」一致；块8 take/cut 主语 she(Alex)、lines I wrote for you 施事 Muji→受事 Sofia，md「她就会拿走我为 Sofia 写的台词」一致。余「老总们也认定的荒唐条件」（核心论点 line 19）为分析缩略（原文 bullshit 指开除提议非加薪条件本身），属措辞夸大提示，不下阻断，已记未决不改（见下）。

修正（就地已改，均为原文有据）：
1. 概览字符数（line 13）：原「约 8,556（text/ 提取件，约 1,595 词）」→现「8,556（text/ 提取件，1,596 词）」（真值 len=8,556、split=1,596，python 实测）；提示级，已修。
2. 可质疑处3 Bruce/盒子（line 37）：原「又把盒子先收起的建议推给 Sofia」→现「Sofia 对他的 unwavering neutrality 感到不适，又说会把问题先放进盒子里、稍后才想」（text:65 “Bruce’s unwavering neutrality is off-putting now. … But I am putting it in a box for later. I’ll think about it then.”，盒子动作施事为 Sofia）；提示级，已修。
3. 原句6中文理解指代（line 103）：原「你和 Alex 在认识我很久之前就一起做这个节目了」→现「你和 Alex 在我认识你们之前很久就一起做这个节目了」（text:122 “You and Alex worked on the show long before you and I even met.”）；提示级，已修。

R4：8 块逐块人判——块1 joint representation 规则、块2 higher compensation 点破、块3 train/Together 日常、块4 six months 追问、块5 trust/treason 自制、块6 sorry/third wheel 道歉、块7 plan/raise 揭露、块8 take/cut lines 旧账，均「是」在讲这句引语；动词主语/受事与原文一致（见「错」节逐块）。

结论：阻断 0；提示 3（字数约数+词数错、盒子施事外推、块6指代含糊）已修；未决提示 2（twenty K 数字未入 md、line 19 荒唐条件缩略）不改，理由见 4-verdict.md。改后 bash scripts/chapter.sh EXIT=0。
