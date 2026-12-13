# ch28 R3 对账

素读 8 条复验全命中（anchor[start:end]==anchor，1-suread.json check 通过）。逐条对 md：

- S1 私教 Zoom 九成治疗一成深蹲、竹子五年地上无可见进展（text/ch28_chapter_twenty_seven.txt:14 "treats our Zoom workout sessions as 90 percent therapy, 10 percent squats. One day he comes in with a banger of a metaphor about bamboo: For five years, bamboo shows no visible progress above ground. Yet… an extensive root system is forming"）→ 原句1。一致（施事：trainer treats、he comes in；md 归属正确）。
- S2 Bravo《Summer House》试镜通话、制片人命贴 "I love you" 便利贴于浴室镜（:20 "On a call with one of the producers, she tells me to write “I love you” on a Post-it note and hang it on my bathroom mirror."；续 :23 "When you go to brush your teeth in the morning, make sure to say it out loud"）→ 原句2。一致（块外一句执行 "I take it seriously" 与 :35 "I rip them both down a week later when I have a boy over." 在论证结构证据表行2已转述）。
- S3 Grenada 同行后纽约重病、norovirus 暴发（:39 "I’m violently ill in New York after a trip to Grenada I took with my mom. After googling… I discover there’s an active norovirus outbreak in the area where we stayed."）→ 原句3。一致。
- S4 两天不受控呕吐后妈妈给她穿鞋带去 CVS（:42 "I uncontrollably vomit… for two days until my mom insists… She puts my shoes on for me and leads us to CVS"）→ 论证结构证据表行3。一致（块外已标）。
- S5 CVS 见 Alex Unwell、拿 Kiwi Pineapple、怕被看见/拍照而留在货架（:69 "Before my eyes land… I see a different beverage. Is that… an Unwell drink?"；:75 "I study it intensely… But I leave it on the shelf, too afraid… standing in the middle of CVS, vomit in my hair, holding an Unwell Kiwi Pineapple."）→ 原句4、5。一致。
- S6 向 Grace 说 ghost dad Joaquin 从未在场、只见两次未追求、讲感受不要剧情（:190 "When she asks about my ghost dad, Joaquin, I tell her there’s not much to say. That he was never in the picture. That I had only met him twice but never pursued a relationship. She pushes me to tell her the feelings rather than the plot."）→ 原句8。一致。
- S7 Alex 已擦掉 Sofia 全部痕迹于其 Instagram（:221 "Every trace of me has long been scrubbed from her Instagram, but I’ve kept some pictures with her up."）→ 原句10。一致（施事：scrubbed 被动源于 her；kept 主语 I）。
- S8 删除设备上 Alex 姓名联系、邮件与数万照相册、请表亲 Alex 法医清理胶卷（:236 "I delete her name and contact from all my devices, along with our emails and our shared albums containing tens of thousands of photos. I have my cousin Alex do a forensic deep dive into my camera roll"）→ 原句11。一致（使动 has：I have cousin Alex do；md「让表亲 Alex 对相机胶卷做」正确）。

- 漏：无阻断。块外保留均已账面化：撕便签一周后有男孩来访（:35，证据表行2）、CVS 对话碎片 "Chicken and rice"/"Takiiiiis…"/relájate 与排队尼古丁薄荷糖（:54–123 段，论证脉络「情绪失控」行与概览块数取舍已明示未切块理由）、Alex 擦痕与 Sofia 反向留存对照（:221"digital hoarding… This was real" 句，证据表行8转述）、泄漏照片幻想（:180 "someone leaking a picture of me… holding Alex’s new Unwell hydration drink"）、blocked/已删拉锯收尾 "I never actually succeed in erasing Alex"（:233–239，概览章节定位与一句话总结已收束）。治疗线 Tom 起点与 Grace 指出 detachment（:187 "We start with a deep dive on Tom"；:193 "Grace clocks that I have the same issue of detachment in my romantic life."）在证据表行6转述，未单独切块，已在概览取舍行声明。
- 编：查出两处无据/误植（见下修正 2、3），余为约数与方向措辞提示。
- 错：施事复核——trainer treats（:14）、producer she tells（:20）、mom puts/leads（:42）、I leave it（:75 she 主语 I）、mom laughs→appreciate 主语 I（:165 "My mom laughs, which I appreciate"）、Grace asks/pushes（:190）、Alex scrubbed（:221 被动 her Instagram）、I delete / I have cousin Alex do（:236）。除下修正块2 方向句与块7 阴影指代外，md 动词主语/受事与原文一致；无数字施事反转（five years :14、two days :42、tens of thousands :236、hundreds :221 均归属正确）。

修正（就地已改，均为原文有据）：
1. 字符约数（提示，2 处）：原概览「约 9,688（约 1,796 词）」与块数取舍「本章约 1,796 词」→ 现「9,688（text/ 提取件，1,796 词）」「本章 1,796 词」（真值 len=9,688、split=1,796，python 实测）；另删「只取」重字为「取」。
2. 核心论点无据数字（提示）：原「CVS 里十一美元都买不到的失控」→ 现「CVS 里失控大叫的狼狈」（text 全章无 $/eleven-dollar 任何金额；:159 仅 "99-cent plastic CVS bag"，与失控无关；移除凭空数字，保留 :105 高声与 vomit 狼狈本体）。
3. 病程施事/地点误植（阻断→已修，证据表行3）：原「查出酒店周边诺如病毒暴发，妈妈穿鞋带她去 CVS」→ 现「查出住宿地区有诺如病毒暴发，妈妈给她穿好鞋带她去 CVS」（:39 "the area where we stayed"，原文无 hotel/酒店宾语；:42 "She puts my shoes on for me" 穿鞋施事为 mom、受事为 me，原句可读作 Sofia 自穿，与 puts…for me 相悖）。
4. 原句2 方向译反（阻断→已修）：原中文理解「恰恰出现在你最意想不到的地方」与为什么「先把读者引向意料之中」→ 现「恰恰出现在你最会预想到的地方」与「先合上答案」（:20 "exactly where you’d expect" 结构为「正如你预料」，落点 Summer House 为反讽合拢而非意外揭盅；原译把 expect 译成 unexpected，与原文相反）。
5. 研究饮料短语收紧（提示，4 处）：原「研究标签不敢拿」→ 现「研究标签又把饮料留在货架上」（:75 "But I leave it on the shelf"，leave 主语 I、宾语 it 指饮料，与原句5中文理解一致）。
6. 原句7 标签归属收紧（提示，3 处）：「Alex 说的那种人/走不出对方的阴影/四个形容词…Alex 叙事里的标签」→「Alex 说的那个人/走不出 Alex 的阴影/四个词…Alex 说法里的标签」（:174 "What if I am who Alex says I am? A submissive, lazy, greedy, loser girl who can’t get out of her shadow?"，who 宾语为 Alex says 之定义，her 指 Alex；loser 为名词非形容词）。

R4：11 块逐块人判——块1 竹子根系、块2 便签镜面、块3 Grenada 病后 norovirus、块4 CVS 清单发现饮料、块5 研究标签留货架、块6 妈妈的笑、块7 胆汁自问标签、块8 ghost dad 追问、块9 权力之爱、块10 Instagram 反向留存、块11 删除联系相册，均「是」在讲这句引语；逐块追问动词主语/受事（treats 主语 trainer、tells 宾语含 write+hang 双动作、discover 主语 I、grab 清单主语 I、leave it 主语 I、laughs 主语 mom/appreciate 主语 I、worry 自问主语 I/who Alex says、asks/pushes 主语 she=Grace、choose 主语 I、scrubbed 被动源 her/kept 主语 I、delete 主语 I/have cousin Alex do 使动），与原文一致（块2、块7 方向指代两处已在上修正）。

结论：阻断 2（酒店宾语+穿鞋施事 1 处、exactly 方向译反 1 处）已修；提示 5 类（字符约数 2 处+重字、十一美元无据、研究饮料措辞 4 处、标签归属措辞 3 处）已修。改后 bash scripts/chapter.sh EXIT=0。
