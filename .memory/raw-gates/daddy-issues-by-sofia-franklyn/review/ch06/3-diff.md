# ch06 R3 对账

素读 8 条复验全命中（anchor[start:end]==anchor）。逐条对 md：

- S1 差三学分未毕业、自称 recent finance grad（text/ch06_chapter_five.txt:11 "he doesn't reply to my mass texts about being a recent finance grad open to any and all salaried positions, which is stretching the truth, given I fell three credits short of actually graduating college"）→ 块1/论证结构。一致（块外三学分已标）。
- S2 Sofia 23、Jax 40（:20 "I am twenty-three and he's forty (not great)"）→ 块2。一致。
- S3 母亲 $20,000 贷款 + 单程票去纽约（:124 "gives me a $20,000 loan to get out. I take the money and book a one-way ticket to New York"）→ 块8。一致。
- S4 生日蛋糕气球后成男女友（:78 "when Jax gets me a sheet cake and balloons for my birthday, we become boyfriend and girlfriend"）→ 块3。一致。
- S5 Jax 31 岁离教会失贞后引入 swinging 等（:81 "since losing his virginity at thirty-one after leaving the church… Threesomes, foursomes, cuckolding, daddy-daughter role-play"）→ 论证结构。一致（块外链已标）。
- S6 妈妈帮简历/LinkedIn、借衬衫拍照（:91 "zhuzh up my résumé and create a LinkedIn… borrow one of her blouses… pose outside the house against the nude stucco"）→ 论证结构。一致。
- S7 Morgan Stanley 7:00–3:00（:94 "I sit in the office from 7:00 a.m. to 3:00 p.m."）→ 块5。一致。
- S8 远程日争抢电脑扔过房间（:103 "Jax snatches the computer out of my lap and, Frisbee style, chucks it across the room"）→ 论证结构。一致（块7 拽门同段，证据表已写）。

- 漏：无阻断。块外保留均已账面化：女友闯入（:44 "I'm his girlfriend!!!"、:50 迷宫小路/走错门/意外折回打架现场）、嫉妒前任对比（:84 "see him hooking up with other girls… not an issue with his ex-girlfriend"）、远程拒绝给钱（:124 "agrees to let me work fully remotely after I tell them I had a domestic dispute"）、纽约-Buenos Aires-Fabiana（:121）。
- 编：无阻断。原字符数 7,449 与 Python len(text)=7,287（wc -c 7,449 为字节数）不一致，已改 7,287（1,363 词）；「1364 词」同步改 1363。原块2「事后批注」无原文时点支撑，已降格为「当下的批注（清单式结算，原文无时点说明）」；块7「停不下来的发作」原文 only repeatedly，已在可质疑处标单方叙述。
- 错：施事回原文——块1 群发含 Jax（:11）、块3 Jack Mormons 三人同住（:78）、块4 Mia/Luke 先单独再依次问 Sofia 与 Jax（:87）、块5 palpable sadness（:94）、块6 come down/sterile nothingness（:97）、块7 拽门折木（:109）、暴力链手机误投（:112 "throw my phone… but miss"）与蜡烛穿墙（:115 "hurls a Yankee Candle… duck and it goes through the drywall"）、锁浴室（:118 "lock the door until I hear Jax… drive away… isn't our first physical altercation but it's the worst"）——md 论证结构与词汇表对应一致。块2「在妈妈家之外」原文 "a house that's not my mom's"（:20），md「地点欲望」解读属阐释非事实，已在可疑处留据。

R4：8 块逐块人判——块1 群发求职、块2 一小时上床年龄账、块3 babysitter 定义、块4 唯一四人局、块5 空心工作、块6 wild and oppressed、块7 拽门、块8 贷款单程票，均「是」在讲这句引语。

结论：阻断 0；已修字符数与批注时点两处提示；改后 bash scripts/chapter.sh EXIT=0。
