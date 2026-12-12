import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch19_chapter_18.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("It was snowing again by the time I arrived home,",
 "purred loudly enough for the neighbor’s cat to hear.",
 "回家时又下雪，from van 到 threshold 的短短几步肩上就 dust 了 white stuff；Allie shrugged out of coat、brushed off moisture、hung coat on rack、freed Darcy from carrier，猫 darted around 又 scampered 回来 grazed 她 ankles、purred 大到邻居猫能听见。",
 "snowing again, dust my shoulders, white stuff, crossing the threshold, shrugged out of my coat, brushed off the moisture, hung the coat on the rack, freed Darcy, darted around the room, scampered back to me, grazed my ankles, purred loudly",
 "dust my shoulders 的落尘比喻把短途写成积雪速度，grazed my ankles 的擦脚动作随即把猫的亲昵写成可触的痕迹，snow 与 purr 在一进门里完成冷暖切换。",
 "回家动线先钉三步：脱衣、放猫、擦脚。后面她在厨房烘焙时，Darcy 的位置与门的状态都以此为原点。"),
("Hashtag AlliesClueCrew cycled through my mind, followed by a tinge of guilt.",
 "slipped on a mesh chef’s cap, and reviewed tomorrow’s orders:",
 "Allie 脑中 hashtag AlliesClueCrew 循环、随即 tinge guilt：是否该 brief Zach 她自制的 lists？她 reasoning 说 No，他有自己的，soon 会 confer again；她喂 Darcy tuna、自制 English muffin 配 sharp cheddar 与 sliced tomato 的 quickie dinner，在 dining room 吃完洗漱、戴 mesh chef’s cap、review 明日 orders。",
 "cycled through my mind, tinge of guilt, brief Zach, lists I was making, He had his own, confer again soon, tuna, quickie dinner, English muffin, sharp cheddar cheese, sliced tomato, mesh chef’s cap",
 "cycled through 与 tinge of guilt 把组名循环写成良心回声，quickie dinner 的速食词随即把晚餐降格为推理前的补给，mesh chef’s cap 的装备动作则把她切换到工作模式。",
 "Allie 对 Zach 的隐瞒先存档：她有自己的表、还没交底。后面她在 Joint 外 smirk 说 no 时，这份 guilt 会再被点一次。"),
("Snow was falling more heavily, which sealed the deal.",
 "crossed to my computer.",
 "雪下得更重 sealed the deal：Allie 留在家里；她 arranging mixing bowls 与 ingredients 和 bakeware，做 German chocolate cake batter 入 nine-by-fifteen baking dish 定时，再 tackle vanilla batter 做 cupcakes、swirl rich stream raspberry jam、scoop 入 prepared tins、滑进 lower oven 定 second timer，交叉到 computer。",
 "more heavily, sealed the deal, staying home, arranging mixing bowls, bakeware, German chocolate cake batter, nine-by-fifteen baking dish, set a timer, vanilla batter, swirled a rich stream of raspberry jam, prepared tins, lower oven, second timer",
 "sealed the deal 的成交词把天气写成决策的拍板，nine-by-fifteen 的尺寸数字随即把烘焙写成精确工程；second timer 的双计时则把厨房变成时间管理的实验室。",
 "双计时器先记：一明一暗两炉同时跑。后面 cupcake 与 cake 先后出炉的时间线，都从这两个 timer 长出来。"),
("Nothing appeared when I typed Felicity Bobb into the browser search bar and hit Return.",
 "nothing was personal-personal.",
 "Allie 在 search bar 输 Felicity Bobb 按 Return：nothing appeared、absolutely zip，试 maiden name 也是 diddly squat；她猜人们越来越 savvy、像她一样 protection 不 revel online，她自己只偶尔 post Darcy 照片、baked items 与 hosted events 照片，少数有她 image 但 nothing personal-personal。",
 "typed Felicity Bobb, browser search bar, hit Return, Nothing appeared, zip, maiden name, Diddly squat, savvier, protection, revealing as much about themselves online, occasional photo of Darcy, nothing was personal-personal",
 "zip 与 diddly squat 两个口语零蛋把搜索结果写成空手，protection 的动机词随即把空白写成 Felicity 的自我保护；personal-personal 的叠词则把 Allie 自己的发帖尺度写成可比的参照。",
 "Felicity 的线上空白先记。她越查无此人，Allie 的 motive 列里越只能写猜测，后面填列时这是一处明显的 []。"),
("Dalton was currently fifty-five years old.",
 "he wouldn’t be so miserable.”",
 "PLACEHOLDER", "x", "x", "x"),
("he’d whispered and whistled.",
 "would make me breathe easier.",
 "PLACEHOLDER2", "x", "x", "x"),
("I scrolled further and noticed Kiki had posted photographs of sculptures.",
 "not a drain on her income.",
 "Kiki post sculptures 照片，多是 gaudy ogre-like clay heads 而非 charming animal paw prints，令 Allie wriggle unease，tag #amateursculptor 且说不打算 sell works，与 Joint 所说矛盾，或她自知 unmarketable、只当 affordable hobby 不 drain income；Allie 认为她 thin 却 strong arms，强到能用 Dickens bust 杀人。",
 "gaudy ogre-like heads, clay, charming animal paw prints, wriggle with unease, amateursculptor, didn’t intend to sell her works, contradicted, unmarketable, affordable hobby, drain on her income",
 "presence 一词把线上存在感写成可计量的资产，wriggle with unease 的身体反应随即把 ogre-like heads 写成生理不适；strong arms 的体能判断则把 thin 的外表翻成杀人的可能，Kiki 的嫌疑在图片里完成转向。",
 "Kiki 的 sculptures 先记为 ogre heads 而非 paw prints。她在 Joint 说的梦想与网上发的作品不一致，这是核查她诚信的第一处缝。"),
("I found he had a presence on a site named Health Markets Worldwide.",
 "That didn’t necessarily mean he was untrustworthy.",
 "Ozzie 还有 Health Markets Worldwide 与 Facebook，页面 very professional、almost pristine、只有 mere ten followers、无 personal photos，slick 一词浮现，但那不必然意味着 untrustworthy。",
 "Health Markets Worldwide, Facebook, very professional page, Almost pristine, mere ten followers, No personal photos, Slick, untrustworthy",
 "meticulous about deleting 的删除猜测把空白写成经营痕迹，almost pristine 的近乎完美随即被 mere ten followers 的稀少拆穿；slick 一词的油滑感落在无照片的页面上，不必然的收尾则把判断悬住。",
 "Ozzie 的线上形象先记：专业、稀疏、无照片。无 testimonials 是他与 Yale 网站对照的第一项，后面 Yelp 好评会把这项放大。"),
("“The stool!” I rasped.",
 "Rats. It was worth a shot.",
 "Allie rasped The stool! 若 stool 有 secret compartment 就发短信问 Noeline，秒回 Yes，她再问 look inside novella 是否在，回 No，她想 rats、worth a shot。",
 "secret compartment, within seconds, worth a shot",
 "secret compartment 的机关猜测随即把家具写成可能的藏宝盒；worth a shot 的赌徒词则把失败的短信探测写成值得一试的低成本动作。",
 "Stool 的暗格猜测被当场否决先记。它排除了 inn 里最显眼的藏匿点，后面找书的范围因此收窄。"),
("Tuesday morning, I did sleep in … until all of six-thirty.",
 "roads were clear.",
 "周二 Allie 睡到六点半、需 caffeine jolts throughout day；喂 Darcy、prepping van 送 dozen deliveries（几家远到 Montford 与 Asheville），穿 work outfit、heavy parka 与 boots 开车去 Jukebox Joint，雪已停、county maintenance 使 roads clear。",
 "sleep in, until all of six-thirty, jolts of caffeine, throughout the day, feeding Darcy, prepping the van, dozen deliveries, as far away as Montford and Asheville, work outfit, heavy parka and boots, snow had stopped falling, roads were clear",
 "until all of six-thirty 的戏谑语气把赖床写成仅有的放纵，jolts 的电击词随即把咖啡写成续命剂；roads were clear 的市政陈述则把天气障碍一笔勾销，送货线恢复畅通。",
 "周二的时间线先从六点半起算。后面十点送完货去 Asheville，正好是从这批 deliveries 里挤出来的。"),
("Zach crossed to me and greeted me with a gentle kiss.",
 "Keep me apprised.”",
 "Zach 在 Joint 外先与母亲 Jenny outside，Allie 推着 delivery cart 时碰见他们；Jenny 说 inside 见，Zach gentle kiss 后问 anything new in your case，Allie smirk 说 no、没提 Internet research，只说 digging concrete 后再 share；他 fondly tuck strand hair behind ear、kiss forehead，gesture 送 sweet chills down spine，说 keep me apprised。",
 "gentle kiss, Anything new in your case, grin, smirked, didn’t tell him, Internet research, concrete, tucked a strand of hair behind my ear, kissed my forehead, sweet chills down my spine, Keep me apprised",
 "gentle kiss 与 grin 把盘问开场写成情侣重逢，tuck a strand 的手指动作随即把亲密落到耳后一缕头发上；keep me apprised 的委托词则把 Allie 的私查转成半官方的通报渠道。",
 "Zach 与 Allie 的关系在 Joint 外回暖先记。他让她 keep apprised，等于默认她的私查有了通报资格。"),
("Two calico cats—Puss and Boots, I imagined—were lying atop the case,",
 "Her chocolate brown eyes regarded me warmly.",
 "PLACEHOLDER_ASHEVILLE", "x", "x", "x"),
("Got an hour?”",
 "sleuthing.”",
 "Tegan popped her eyes open 问 Got an hour，wrap up her sandwich 入 mini fridge、brushed crumbs off holiday-themed Star Wars sweater，提议二人 do some sleuthing。",
 "Got an hour, mini fridge, Star Wars sweater, do some sleuthing",
 "Got an hour 的短问把讨论切成行动，wrap up sandwich 入 mini fridge 的收拾动作随即把提议落到身体节奏上。",
 "Udita 佐证的边界先记：只证明不是她，不能证明没找替身。后面 Tegan 提议 sleuthing 一小时，正是去补这条边界。"),
]
blocks[4]=("Dalton was currently fifty-five years old.",
 "He had one grown child.",
 "Dalton 现年五十五岁，Eton 毕业后为 various magazines 写文，登 academic influencers 网站、NPR 访谈，Churchill biography 与二战两书 account 获奖，未婚（曾婚）、有一个 grown child；Allie note 他 not exactly wannabe，问 Scroggie 对他 beef 为何。",
 "fifty-five years old, Eton, articles for various magazines, academic influencers, NPR interviews, awards for his biography on Churchill, two world wars, wasn’t married, though he had been, grown child",
 "fifty-five 与 awards 的履历把 Dalton 写成有分量的人。",
 "Dalton 的履历先纠正 Scroggie 的贬损。他不是 wannabe，是有奖的传记作者，后面他的动机要按专业收藏家的贪婪重估。")
blocks[5]=("But how could Dalton possibly know of a keepsake unless Scroggie had confided in him?",
 "who then relayed it to a colleague of Dalton’s.",
 "Allie 追问 Dalton 如何可能知道 keepsake，除非 Scroggie confided in him；或许 Scroggie 告诉了 someone else，那人再 relay 给 Dalton 的 colleague，信息链的中间人由此被点出。",
 "know of a keepsake, confided in him, revealed the secret to someone else, relayed it to a colleague",
 "confided in him 的私下交代把信息源头写成信任关系，relayed it to a colleague 的转手动作随即把秘密的扩散写成接力，Dalton 的知情有了可查的路径。",
 "信息链的中间人先记。它是后面核查 Dalton 消息来源时要找的那一环。")
blocks[11]=("Two calico cats—Puss and Boots, I imagined—were lying atop the case,",
 "Her chocolate brown eyes regarded me warmly.",
 "calico cats Puss and Boots 在 case 顶上 sound asleep；Udita Singh 从 velvet curtain 后 sauntered 出，hair scarlet blue ombre ends 如 macaw plume、olive-toned skin、southern drawl 如 Xenia rehearsed。",
 "calico cats, Puss and Boots, sound asleep, velvet curtain, sauntered, macaw’s plume, olive-toned, southern drawl",
 "complex mixture of scents 的五感陈列把书店写成气味档案馆，hermetically sealed 的密封词随即把书柜写成保险库，与 cart 上可截图的开放形成对照。",
 "Book Haven 的气味与密封柜先记。后面 Udita 的否认与 Xenia 的计划，都在这间店的柜台前说出。")
blocks.insert(12,("You sound like her,",
 "particularly from dusk until dawn.”",
 "Allie 说 Udita 声音像 Xenia，Udita 否认：never acted as employer on Zoom、that night impossible 因 trying for a baby、fertile window 在 dusk until dawn。",
 "never acted as my employer on a Zoom, impossible, trying for a baby, fertile window, dusk until dawn",
 "coveted 的渴求词把缺失的 Dickens 收藏写成抢手货，proxy 的替身否认随即把 Zoom 的面孔问题推到 Xenia 本人身上；fertile window 的时间窗则给否认配上可查的日程。",
 "Udita 的否认只关上她自己这扇门。Xenia 是否找别人 posing，仍要回店向 Tegan 对账。"))
blocks.insert(12, ("She had been hoping Erwin Scroggie might have other collectibles she could buy from him.", "an additional opportunity hadn’t arisen.", "Udita 说 Xenia hoping Scroggie 有其他 collectibles 可买、尤其 Tale of Two Cities，plan schmooze 成 go-to person 管 future purchases and sales；Allie 想晚餐他缺席、brunch 取消，additional opportunity 未出现。", "hoping Erwin Scroggie, other collectibles, Tale of Two Cities, schmooze with him, go-to person, future collectible purchases and sales, brunch was canceled, additional opportunity hadn’t arisen", "schmooze 与 go-to person 的社交词把住宿动机写成交易中介的铺垫，additional opportunity 的落空则把计划写成未遂。", "Xenia 为何住 murder 现场有了答案：不是爱书，是等 Scroggie。"))
blocks=[b for b in blocks if b[2]!="x"]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 18. Chapter 18\n\n## 本章导航\n")
out.append("- **一句话概括**：Allie 雪夜回家烘焙并深夜查 Felicity、Dalton、Kiki 与 Ozzie 的网络痕迹，想到 stool 暗格并短信试探 Noeline（无果）；次日送货后去 Asheville 的 Book Haven 探访 Udita，得知 Xenia 住 inn 是为 schmooze Scroggie 做 collectibles 中介，Udita 否认曾 proxy Zoom 并交代备孕时间窗。")
out.append("- **情感弧线位置**：从雪夜独处的 guilt 与推理兴奋，转入 Book Haven 探访的谨慎试探，最后在 Tegan 的 sleuthing 提议中收束为并肩作战的热度。")
out.append("- **线索结构**：网络查证（Felicity 空白、Dalton 履历、Kiki 作品、Ozzie 无 testimonials）与实地探访（Udita 否认 proxy）双线推进，stool 暗格被排除。")
out.append("- **人物弧线**：Allie 的私查从 guilt 转为通报 Zach 的半官方状态，Udita 从热情接待转为坚决否认，Tegan 的第二双眼正式加入性别。")
out.append("- **叙事手法**：烘焙时间轴与查网交错，短信试探 inserted 为短促节点，探店对话层层递进至 sleuthing 提议。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("cycled through","在脑中循环",{"s":"Hashtag AlliesClueCrew cycled through my mind,","e":"through my mind,"}),("tinge","一丝，一点",{"s":"followed by a tinge of guilt.","e":"of guilt."}),("sealed the deal","拍板，定局",{"s":"Snow was falling more heavily, which sealed the deal.","e":"which sealed the deal."}),("diddly squat","一点也没有（口语）",{"s":"I tried her maiden name. Diddly squat.","e":"Diddly squat."}),("relayed","转达，传递",{"s":"who then relayed it to a colleague of Dalton’s.","e":"to a colleague of Dalton’s."}),("schmooze","攀谈，套近乎",{"s":"was to schmooze with him and convince him","e":"with him and convince him"})]),
("⭐⭐ 进阶",[("wriggle","扭动，不安地动",{"s":"The images made me wriggle with unease.","e":"with unease."}),("malarkey","胡扯",{"s":"The stepping stool story had been a bunch of malarkey.","e":"a bunch of malarkey."}),("rasped","嘶哑地说",{"s":"“The stool!” I rasped.","e":"I rasped."}),("sauntered","悠闲地走",{"s":"emerged from behind a velvet curtain and sauntered toward me.","e":"toward me."}),("wary","警惕的",{"s":"Udita’s warm expression grew wary.","e":"expression grew wary."}),("adamant","坚决的",{"s":"But she is adamant and very excited about attending the Saturday evening soiree.”","e":"attending the Saturday evening soiree.”"})]),
("⭐ 常用",[("snow","雪",{"s":"It was snowing again by the time I arrived home,","e":"by the time I arrived home,"}),("dinner","晚餐",{"s":"fixed myself a quickie dinner","e":"quickie dinner"}),("timer","计时器",{"s":"set a timer. Then I tackled the vanilla batter","e":"the vanilla batter"}),("search","搜索",{"s":"typed Felicity Bobb into the browser search bar","e":"browser search bar"}),("velvet curtain","天鹅绒窗帘",{"s":"emerged from behind a velvet curtain and sauntered toward me.","e":"a velvet curtain and sauntered toward me."}),("sleuthing","侦探式调查",{"s":"I think you and I should do some sleuthing.”","e":"do some sleuthing.”"})]),
]
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\n雪夜 Allie 在家烘焙并深夜查网，Felicity 空白、Dalton 履历翻案、Kiki 作品存疑、Ozzie 无 testimonials，stool 暗格短信无果；次日她探访 Book Haven 得知 Xenia 的 schmooze 计划与 Udita 的 proxy 否认，回店与 Tegan 决定 sleuthing。")
(book/"ch19 chapter 18.md").write_text("\n".join(parts))
print("written",len(blocks))
