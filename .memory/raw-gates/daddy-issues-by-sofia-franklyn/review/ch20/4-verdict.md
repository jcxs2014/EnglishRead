# ch20 判定表

| 断言 | 证据（章:行+逐字） | 结论 | 档位 |
|---|---|---|---|
| Alex 要求单独代理、Bruce 称联合代理改聘常致不适（块1） | text/ch20_chapter_nineteen.txt:14 “Alex is requesting separate representation,” Bruce says.；:26 “when there’s joint representation and one person decides to seek separate counsel, sometimes people feel it’s… uncomfortable or unfair to use a person they once shared.” | 一致（仍可选继续由 Sofia 定，:32 “it’s up to you if you want to continue”） | 阻断0 |
| Bruce 复核 Alex 合同、问更高薪酬依据（块2） | text/ch20_chapter_nineteen.txt:41 “I reviewed Alex’s contract. Remember you guys told me you had the same agreement, so I was just working off yours, but what was the basis for her higher compensation?” | 一致 | 阻断0 |
| 同住共乘并肩共餐证友情（块3） | text/ch20_chapter_nineteen.txt:71 “I live in her apartment. … I take the train to work with her, and then I sit next to her at work, and then I take the train home with her. Together. And then we go to Bubby’s and order pancakes if we feel like it.” | 一致 | 阻断0 |
| 六个月为公平薪酬并肩、追问加薪起点（块4） | text/ch20_chapter_nineteen.txt:80 “When did she start making more money? Why wouldn’t she just tell me about it? Not just as a friend, but while we’re sitting in meetings and calls for six months fighting for fair pay.” | 一致 | 阻断0 |
| 信任已破仍信有解释、不愿先犯 treason（块5） | text/ch20_chapter_nineteen.txt:98 “Our trust is broken, but there must be a reason she lied. There will be an explanation, and I don’t want to commit treason in the process of finding it out. But I can’t live with this mindfuck for another minute without answers.” | 一致 | 阻断0 |
| 向 Muji 道歉、自划 third wheel、欠他的是 Alex（块6） | text/ch20_chapter_nineteen.txt:122 “I’m sorry, but Alex is the one who owed you something. I was the third wheel. You and Alex worked on the show long before you and I even met.”；:86 “Alex is the one who fired him.” | 一致（「认识我很久之前」指代含糊已改「在我认识你们之前很久」，提示已修） | 提示已修 |
| 圣诞派对后开除计划、劝阻、条件加钱成交（块7） | text/ch20_chapter_nineteen.txt:221 “After the Christmas party she called the meeting with Dave and Erika. Her plan was to go and tell them what an issue you were. I was the one trying to talk her out of it. Dave and Erika also thought it was bullshit, but she was like, ‘If I have to put up with her, I need more money,’ so she got the raise.” | 一致（因果单源 Muji，已在可质疑处1标明） | 阻断0 |
| 早期台词被拿走/删光、双人往返更有趣（块8） | text/ch20_chapter_nineteen.txt:233 “Even at the beginning she would take the lines I wrote for you, or just cut all of yours. I’d be like, ‘Bro, it’s funnier with two people going back and forth.’” | 一致 | 阻断0 |
| Bruce 盒子/不适归属（块外） | text/ch20_chapter_nineteen.txt:65 “Bruce’s unwavering neutrality is off-putting now. … But I am putting it in a box for later. I’ll think about it then.” | 原「建议推给 Sofia」施事外推（动作主语 I=Sofia），已改正 | 提示已修 |
| 概览字符数/词数 | 真值 len=8,556、split=1,596（python 实测）；原文 text/ch20_chapter_nineteen.txt 全文 242 行首尾 :8 “NINETEEN” 至 :242 “throwing my phone at the wall as hard as I can.” | 原「约 8,556（约 1,595 词）」已改精确值 8,556（1,596 词） | 提示已修 |
| Sofia 问 Muji 的 twenty K 数字（块外） | text/ch20_chapter_nineteen.txt:173 “Did you know about her raise? Like twenty K more than me?” | md 未写数字、仅写「更高薪酬/加薪」；属口语约数非事件漏读，不补 | 提示（未决·不改） |
| 核心论点「荒唐条件」缩略 | text/ch20_chapter_nineteen.txt:221 “Dave and Erika also thought it was bullshit” 后接 “‘If I have to put up with her, I need more money,’ so she got the raise.” | bullshit 指开除提议、非加薪条件本身；line 19 缩略为「荒唐条件」略夸大，不下阻断 | 提示（未决·不改） |

取证命令：/usr/bin/grep -n "joint representation\|higher compensation\|putting it in a box\|fired him\|long before you and I even met\|twenty K\|vengeful ex\|thought it was bullshit\|throwing my phone" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch20_chapter_nineteen.txt" → :26/:41/:65/:86/:122/:173/:203/:221/:242 命中，退出码 0；字符真值 python len=8,556 split=1,596 lines=242。

逐字：8 块 segment_miss 0（2-machine.json verdict ok，9 segments 全 ok）。对应：8/8 块「是」在讲本块引语，动词主语/受事（decides/feel/use、reviewed/told、take/sit、making/tell、lied/commit、owed、plan/talk/got、take/cut）与原文一致。形态：non-fiction 画像合（H1「20. Chapter Nineteen」、块数 8 在本书 [5,12] 内、子项同众数，概览已明示 8 块取舍理由）。断言：阻断 0；提示 3 已修（字数约数+词数、盒子施事外推、块6指代）；提示未决 2（twenty K 未入 md、荒唐条件缩略）不改，理由见表末两行；未核 0。

## 已核实为正确
- 「Alex 是解雇 Muji 者、Sofia 只是 third wheel」原文 :86 “Alex is the one who fired him.” 与 :122 “Alex is the one who owed you something. I was the third wheel.”，md 归属正确；不得改成 Sofia 解雇或欠款人。
- 「Dave 与 Erika 也认为 bullshit」系 Muji 转述且对象为开除提议（原文 :221），md 可质疑处1 已标单源；不得补写 Dave/Erika 直接文本或把 bullshit 落在加薪上。
- 「盒子动作属 Sofia」原文 :65 “But I am putting it in a box for later.” 与 “I’ll think about it then.”，已按此改正；不得改回 Bruce 建议说。
- 「早期台词删改」施事 Alex、来源 Muji 为 Sofia 写（原文 :233 “she would take the lines I wrote for you, or just cut all of yours”），md 正确；不得把 take 的主语改成 Muji 或受事改成 Alex 自有台词。
- 字数真值：len=8,556、split=1,596（python 实测）；概览现写 8,556（text/ 提取件，1,596 词）正确（机检 counts.words=1,595 为分词口径差异，不以机检数改概览）。
