# ch12 R3 对账

素读 7 条复验全命中（anchor[start:end]==anchor）。逐条对 md：

- S1 9:00 到办、7:00 起床（text/ch12_chapter_eleven.txt:14 "Alex and I decide 9:00 a.m. is neutral ground, so we get up at 7:00 a.m."）→ 原句1。一致。
- S2 Alex 介绍 Sofia 是 best friend（:41 "This is my best friend, Sofia Franklyn."）→ 论证结构现场行。一致（被拦自我介绍施事：Alex 接管介绍，:32-41 自我介绍被打断后由 Alex 说出，md「身份由同伴代报」归属正确）。
- S3 五分钟后 Dave 现身（:44 "After five minutes dipping in and out of vlogs, Dave appears with his own camera guy"）→ 论证结构入场/盘问间。一致。
- S4 Sofia 上 University of Utah（:80 "The University of Utah."）→ 论证结构盘问行。一致。
- S5 Sofia 不是 Mormon、家人是（:95 "No, but my family is."；:113 "I'm not Mormon"）→ 论证结构盘问行。一致（方向：家属是信徒、Sofia 否认自身；:92 采访者问 "are you Mormon?"，:98 追问 "Your family is?"，无反转）。
- S6 Gaz 让 Tommy Smokes 挪位（:141 "Gaz tells a kid named Tommy Smokes to move over and make room for us"）→ 原句7。一致（施事链：Erika instructs Gaz → Gaz tells Tommy；md 正确）。
- S7 两人签 talent employment agreement（:177 "signing a talent employment agreement"）→ 原句9。一致（条款原文 :177 "be exposed to conduct and speech that openly and explicitly relates to sex, gender, race and other sensitive and protected topics"；md 转述正确，续句 implicitly part :177 已进词汇表 implicitly 例句）。

- 漏：无阻断。块外保留均已账面化：入场前对镜化妆与 "WTF are we walking into?"（:14）、framed jerseys 与 Where's Dave / Is Erika even here（:23）、Dave 争议与 "fuck that guy"（:116-125）、suspended at our first mark 与怕被拍躲厕所（:128）、Gaz 拖椅与 "moving to a new office space"（:147-150）、Amy Schumer / "I didn't even call her fat!"（:153-156）、行话清单含 Spider / Gay Pat / brick by brick / content brain（:159）、Alex dab 与 duck face（:56、:62）均在论证结构证据表转述，未逐句切块（概览「块数取舍」已明示）。
- 编：原概览「约 6,222（约 1,100 词）」数值虽与真值 len=6,222 / split=1,100 一致，但带「约」字且块数取舍行再现「约 1,100 词」，已改精确值两处（提示级，已修）。章节定位「承接上一章定名…并完成两场录音后」系跨章承接语（:11 "The first day as employees" 原文成立为入职第一天，承接事实在 ch11，本章不复述），不构成凭空情节，不得改动。余时序（电梯入场→room stare→表演差→采访盘问→无座悬置→Gaz/Tommy 安顿→行话→签字）与原文叙述序同向。
- 错：主语/施事抽查——room stare 系 Sofia 感受（:23 "I feel the room stare"，md 标为她的感觉、room 被拧成动作发出者，正确）；Alex 放大体量系 Sofia 描述（:56 "she's making everything about her bigger"，md 可质疑处2 已标单方转述，正确）；entertaining to watch 系 Sofia 自问（:59 "Do I, like, get fired if I'm not entertaining to watch?"，md 写成她推测而非制度，正确）；Tommy 让位施事链见 S6，正确；签字系 Sofia 落笔（:180 "I pen a sloppy signature"，md「草草签名」正确，Bring it on, I guess 同行）。查出两处与原文不符的措辞（见下修正），无归属反转。

修正（就地已改，均为原文有据）：
1. 证据表+原句4中文理解/为什么：原「耸肩甩发」→现「转肩甩发」（text:56 "pairing it with a little shoulder roll and hair flip"，shoulder roll 为转肩动作，非 shrug 耸肩）；阻断级译法错误，已修。
2. 证据表安顿行：原「后墙也无空位」→现「连能靠的空墙也不剩」（text:128 "There's not even any more open wall to lean on"，原文无方位「后」字、对象为 open wall）；提示级措辞，已修。
3. 概览字符数：原「约 6,222（text/ 提取件，约 1,100 词）」→现「6,222（text/ 提取件，1,100 词）」；块数取舍行「约 1,100 词」→「1,100 词」（真值 len=6,222、split=1,100，python 实测）；提示级，已修。
4. 其余提示级顺修：原句1为什么「早到显献媚、迟到显失礼」原文无此说，改为「不早不晚，先避开显眼的报到时间；七点起床只为不匆忙」（:14 "so we're not rushed"）；原句2中文理解重字「电梯门开开」→「电梯门一开」；证据表「补 only 说」英文残词→「接着说」；原句5句子结构「代替」病句→「like 作插入语」；原句6为什么「老员工也坐在地上办公」原文只称 Other guys（:128），改「其他男同事也坐在地板上」；原句7/8中文理解「小孩」直译 kid 易误为未成年，改「小伙子」（词汇表 kid 释义「小孩、年轻人」保留，指向成人语境的年轻人）。

R4：9 块逐块人判——块1 neutral ground 报到时间、块2 sea of dudes 绿幕、块3 room stare 两难、块4 Alex bigger 体量、块5 entertaining 自问、块6 无座清点、块7 Gaz/Tommy 让位、块8 Wi-Fi 密码与 roasting、块9 唯一正式事务签协议，均「是」在讲这句引语；逐块追问动词主语/受事（decide 宾语 9:00、opens up to sea、feel room stare、making bigger 施事 Alex、get fired 主语 I、instructs→tells 施事链、open laptops 主语 we、signing 主语隐于 only official matter），与原文一致。

结论：阻断 1（shoulder roll 译法，3 处文字）；提示 9（空墙方位、字数约数 2 处、献媚失礼无据、开开重字、only 残词、代替病句、老员工身份外推、小孩直译 2 处）。改后 bash scripts/chapter.sh EXIT=0。
