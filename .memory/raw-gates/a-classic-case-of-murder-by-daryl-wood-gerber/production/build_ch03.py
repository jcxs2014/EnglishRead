import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch03_chapter_2.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("When I arrived at the Amber Lantern","twinkling fairy lights charming.",
 "傍晚 Allie 到 Amber Lantern 时雪刚开始下，只下了半英寸，称 storm 还夸张；雪落在白外墙、向日葵色边饰和陡屋顶上，门廊两棵活 fir 树挂着 twinkling fairy lights，整栋 inn 看起来像魔法屋。",
 "arrived, beginning to fall, exaggeration, mere half inch, steep, charming",
 "先泼冷水说 storm 是夸张，再顺着雪景把 inn 写得越发好看，夸张的说法与 magical 的效果同段并置，叙述者的毒舌和审美同时在线。",
 "雪不太大，危险感还没到。读者先把 Amber Lantern 的样子记牢，后面每个房间都会在这张图上定位。"),
("A quartet of life-sized singing mannequins","bonnet with plaid bow.",
 "花园此刻没花，Noeline 就在常青树和门廊栏杆上披满 lights；台阶右侧立着四个等身穿 Victorian 服装的 singing mannequins，Allie 为派对租的 costume 几乎与最左那个一模一样，连 muff、红外套、格纹裙和带 plaid bow 的 bonnet 都配齐了。",
 "life-sized, mannequins, Victorian garb, muff, plaid, bonnet, identical",
 "mannequins 站在门边像迎宾的假人，与 Allie 真人穿同款 costume 形成镜像：她进门后要扮演的角色，早被摆在门口当样板了。",
 "注意 identical 这个词。后面派对上谁扮谁、谁被误认，都要回头参照这四个人偶的站位。"),
("I parked in the guests’ parking lot","She deserved something special.",
 "Allie 把车停进客人停车场，抱出 Darcy、拿上包好的礼物；毕竟 Noeline 慷慨出借 inn 办 literary dining party，值得一件特别的礼物。",
 "parking lot, cat carrier, gathered, gift, willingly offered, deserved",
 "短句单收，把进门动作转成送礼动机，礼物的价值在这一句里先被抬高。",
 "这件礼物先别跳过。Noeline 拆礼物的场面在后半章占整整一场，她的性情全靠这件礼物显形。"),
("We didn’t finish each other’s sentences","though she was definitely better in that regard.",
 "Allie 与 Tegan 认识二十一年多，幼儿园时认识，不会接彼此的句子却在很多方面 bonded；两人爱读书爱吃、容易笑、都擅长整蛊，Tegan 在这方面更胜一筹。",
 "over twenty-one years, kindergartners, bonded, pranking",
 "didn’t finish each other 的否定先划清两人不是心灵感应型闺蜜，再用 bonded 与 pranking 把关系落到具体习惯上，比泛泛的 best friend 更可信。",
 "Tegan 的整蛊本领是后面派对恶作剧的预警。读者记住这条，后面她再捉弄人就不会突兀。"),
("Noeline was not the kind of person","keeping it intact.",
 "Noeline 从来不是撕包装纸的人，她 oozed decorum，逐条小心揭起胶带、剥开纸，让包装纸保持完好。",
 "tear off, decorum, lifted each strip of tape, peeled, intact",
 "Ever 单独成句把她的体面推到极端；lifted 与 peeled 的慢动作和 Tegan 的 C’mon. Rip it. 形成快慢对照，母女性情一静一躁。",
 "这一场拆礼物是 Noeline 的人物小传：慢工、保全、体面。后面她处理 Scroggie 时的耐心与固执，根源都在这里。"),
("She withdrew a bust of Charles Dickens and hooted.","including his distinctive beard.",
 "盒里是一尊 Charles Dickens 胸像，她真的尖叫出来，连问从哪找到的，说太爱了；它只有 fiberglass 做成、16 英寸、仿古石面，却把 Dickens 的肩头、脑袋和标志性胡子都刻准了。",
 "bust, hooted, fiberglass, sixteen inches, antique stone, distinctive beard",
 "Literally 与 At the top of her lungs 连用两次，把平时很有分寸的人写到失态；紧接着的 inexpensive 与 expertly 反差：便宜的材料，做出的效果不便宜。",
 "Noeline 是 Dickens scholar 这一点，靠这尊胸像钉死了。后面 Scroggie 说因为她是 scholar 才借展初版，逻辑从这里长出来。"),
("The rooms at the Blue Lantern were designated by numbers.","released my sweet cat from his carrier.",
 "Blue Lantern 的房间用编号，Amber Lantern 由 Noeline 改用花名；Allie 进了 Peony 房，把猫从 carrier 放出来让它自在活动。",
 "designated by numbers, cozier, names of flowers, Peony, carrier",
 "designated 与 cozier 一组对照：编号是制度，花名是体贴，Noeline 给新 inn 立的规矩全在这一句里。",
 "房间以后是场景定位坐标。Peony 在三楼最里一间、门没锁，这几条后面都要用上。"),
("He was a renowned sixty-something antiquarian","authenticate the rare books at Feast for the Eyes.",
 "六十多岁的 Gilbert Quackenbush 是著名 antiquarian，已故的 Marigold 极信任他，请他鉴定 Feast for the Eyes 的稀有书。",
 "renowned, antiquarian, trusted implicitly, authenticate, rare books",
 "trusted implicitly 是最高级别的信任状：先用 Marigold 的眼光替读者给 Gilbert 背书，后面 Scroggie 的初版交给他打开，读者才不慌。",
 "Gilbert 的职业决定了他是本章的鉴定人。他与 Scroggie 的交情、他检查书的方式，后面都要逐项兑现。"),
("It was a first edition of A Christmas Carol","granted a free week’s stay at the inn.",
 "这件展品是《A Christmas Carol》first edition，Scroggie 放在 inn 里展到 party 后一天；Allie 不敢信他这么 largesse，Tegan 说他与 Noeline 是朋友，Gilbert 同意鉴定 novella，报酬是免费住一周。",
 "first edition, putting on display, largesse, authenticate, free week’s stay",
 "largesse 是反常的慷慨，叙述者立刻用交情与报酬把它合理化：一头是与 Noeline 的交情，一头是 Gilbert 的免费住宿，借展一事被交代得密不透风。",
 "记住展出的时间窗：到 party 后一天结束。novella 何时该在何处，是后面整条安防线的时间表。"),
("We’ve hired an armed guard","it’ll be safe here.",
 "Noeline 说已雇 armed guard 24/7 在现场保书，Scroggie 却说在家它锁在 weight-sensitive、fully alarmed 的柜里，还有 CCTV；inn 里却没有 security cameras，事实上什么安防都没有，Noeline 在她眼里 Bramblewood 是全世界最安全的地方。",
 "armed guard, on-site, weight-sensitive, fully alarmed, CCTV, security cameras",
 "guard 的保证与家里的多重安防摆在一起，落差立刻显形；叙述者随即点破 inn 毫无安防，把 Noeline 的 rest assured 写成一厢情愿。",
 "这是本章最该圈出的矛盾：人人都在说安全，制度却一片空白。锁着的书进了一栋没有锁的房子，危险从这句开始。"),
("Pippa will become the regular cook","but she has been well trained.”",
 "Noeline 介绍 Pippa 将成为这里的常驻 cook 与 housekeeper，Helga 补充别以貌取人：侄女虽年轻，却受过良好训练。",
 "regular cook, housekeeper, deceive, youthful, well trained",
 "Looks deceive 与 youthful 并用，先替 Pippa 年轻的外表打预防针；well trained 一句把她推上正式岗位，读者对她的笨拙手脚就有了心理落差。",
 "Pippa 是新人，也是本章末尾把茶托撞翻的人。她训练有素的介绍与随后闯的祸，构成一个小小的反差喜剧。"),
("Gilbert positioned the box","Delicately, he reached in.",
 "Gilbert 把盒子放到 settee 前的 coffee table 上，搓手期待，戴上 latex gloves，小心摘下盒盖，delicately 伸手进去取书。",
 "positioned, gleeful anticipation, latex gloves, carefully removed, delicately",
 "动作链写得极慢：positioned、rubbed、slipped on、removed、reached，每一步都给鉴定加一层仪式感，读者跟着他的手一起屏住呼吸。",
 "这只手伸进盒子里，就是全章的悬念点。下一秒茶托碎裂的声响，会把这份郑重瞬间打断。"),
("Pippa bumped into the dining table","slithered up my neck.",
 "Pippa 撞上 dining table，茶托、茶杯和饼干盘一起 sprawling，碎裂的 clatter 让 Allie 神经紧绷，一股 doom 沿着脖子爬上来。",
 "clatter, breakage, nerve-wracking, feeling of doom, slithered",
 "前面 Gilbert 的慢动作刚立稳，这边一声脆响就把它掀翻；slithered 用蛇的动词写预感，doom 不是想出来的，是爬上来的。",
 "章末卡在碎裂声里，与上一章香槟杯碎裂遥相呼应。两声碎响之间，读者要警觉了：麻烦总在最郑重的时刻进场。"),
]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 02. Chapter 2\n\n## 本章导航\n")
out.append("- **一句话概括**：Allie 傍晚抵达 Amber Lantern，安顿 Darcy 并送 Noeline 一尊 Dickens 胸像；Scroggie 带来《A Christmas Carol》初版，Gilbert 戴手套开盒鉴定时 Pippa 撞翻茶托。")
out.append("- **情感弧线位置**：从雪夜 inn 的温馨铺陈走向开盒前的高压静默，结尾以碎裂声收束，温馨里裂出现实的不祥。")
out.append("- **线索结构**：初版展品的安防缺位是主线，人物线先立 Gilbert 与 Scroggie，再由 Pippa 的冒失把紧张点爆。")
out.append("- **人物弧线**：Noeline 的体面与固执、Tegan 的整蛊本性、Scroggie 外硬内软的反差，在礼物与借展两场戏里立住。")
out.append("- **叙事手法**：跟着 Allie 的到访动线走，从门廊、parlor 到 Peony 房再回 parlor，空间调度带着人物依次入场。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("sepia-toned","棕褐色的","A pair of live fir trees stood in sepia-toned containers, their twinkling fairy lights charming."),("mannequins","人体模特，假人","A quartet of life-sized singing mannequins in Victorian garb stood to the right of the steps leading to the front door."),("antiquarian","古籍商，古董书专家","By the way, Scroggie and the antiquarian he hired are on their way over."),("fiberglass","玻璃纤维","“It’s only fiberglass.”"),("inexpensive","便宜的","Though inexpensive, it expertly captured the shoulders and head of Charles Dickens, including his distinctive beard."),("distinctive","有特色的，标志性的","Though inexpensive, it expertly captured the shoulders and head of Charles Dickens, including his distinctive beard."),("authenticity","真诚，真实感","Her bobbed hair perfectly framed her jawline, and her smile radiated warmth and authenticity."),("counterpart","对应的另一方","The Amber Lantern, like its sister counterpart, offered nightly food- or wine-tasting events in the parlor.")]),
("⭐⭐ 进阶",[("exaggeration","夸张","Calling it a storm was a bit of an exaggeration—so far, we had received a mere half inch of white powder—but it did make the inn, with its white exterior and sunflower-colored vergeboard trim, look magical."),("designated","指定的","The rooms at the Blue Lantern were designated by numbers."),("beautified","美化了","Paintings of Victorian homes and gardens beautified the walls."),("positioned","摆放好位置","She positioned the stepping stool to the right of the piano and pivoted to admire her handiwork."),("futuristic","未来的，科幻的","When not working or reading futuristic novels, she was a video game nerd."),("kindergartners","幼儿园孩子","We met as kindergartners."),("gleeful","满心欢喜的","Gilbert positioned the box on a coffee table in front of a settee and rubbed his hands in gleeful anticipation."),("sprawling","散乱摊开的","At the same time, Pippa bumped into the dining table, which sent the tea tray, teacups, and platter of cookies sprawling.")]),
("⭐ 常用",[("afternoon","下午","When I arrived at the Amber Lantern in the late afternoon, the snow was beginning to fall."),("twinkling","闪烁的","A pair of live fir trees stood in sepia-toned containers, their twinkling fairy lights charming."),("gathered","拿起，收集","I parked in the guests’ parking lot, climbed out of my van, lifted Darcy in his cat carrier, and gathered the gift I’d wrapped for Noeline."),("willingly","乐意地","After all, she had willingly offered the inn for the literary dining party."),("deserved","值得","After all, she had willingly offered the inn for the literary dining party. She deserved something special."),("arrived","到达","When I arrived at the Amber Lantern in the late afternoon, the snow was beginning to fall."),("sentences","句子","We didn’t finish each other’s sentences, but we were bonded in lots of ways."),("cozier","更温馨的","For the Amber Lantern, Noeline decided it would be cozier to give the rooms the names of flowers.")]),
]
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        assert e in flat, e
        parts.append(f"| {w} | {d} | {e} |")
parts.append("\n## 一句话总结\nAllie 在雪夜的 Amber Lantern 安顿好 Darcy，送 Noeline 一尊 Dickens 胸像；Scroggie 把《A Christmas Carol》初版送进没有安防系统的 inn，Gilbert 戴手套取书时 Pippa 撞翻茶托，碎裂声收尾。")
(book/"ch03 chapter 2.md").write_text("\n".join(parts))
print("written")
