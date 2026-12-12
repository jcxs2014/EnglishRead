import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch18_chapter_17.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("pulled two dozen round sugar cookies from the freezer,",
 "drove to the inn.",
 "Allie 从 freezer 取两打 sugar cookies、用 hard icing 与 dragées（small shiny silver balls）装饰，icing cooled 后装进 couple signature pastry boxes，回家把 Darcy 放入 carrier，驱车去 inn。",
 "pulled two dozen round sugar cookies, freezer, hard icing, dragées, shiny silver balls, icing cooled, signature Dream Cuisine pastry boxes, cat carrier, drove to the inn",
 "dragées 的银球细节把装饰写成珠宝活，signature pastry boxes 的招牌包装随即把礼物写成品牌背书，cookies 的目的地在段末才落到 inn。",
 "两打 cookies 是 Allie 的入场券。后面她用 sugar win over Helga，这批现成的甜在紧要处派上用场。"),
("Hands full with the carton of books and pastry boxes on top,",
 "sweet on you.”",
 "Allie 双手满载 carton 与 pastry boxes 向 trio 点头，走到 reception desk：Noeline 在 guest ledger scribbling、bobbed hair desperate need comb、无 lipstick 看起来 wan，桌上 opened wrapping paper 里躺着 Scroggie 的《The Pickwick Papers》，Scroggie 不见踪影；Allie 说收到礼物了、猜 Erwin Scroggie might be sweet on you。",
 "Hands full, carton of books, pastry boxes on top, nodded hello, reception desk, scribbling in the guest ledger, desperate need of a comb, wan, opened wrapping paper, nowhere to be seen, sweet on you",
 "desperate need of a comb 的狼狈细节把 Noeline 的憔悴写在头发上，nowhere to be seen 的缺席随即把 Scroggie 的礼物写成先到的告白，sweet on you 的猜测落在空桌前。",
 "Pickwick 的礼物先到、送礼人不在场。后面 Scroggie 来店时的道歉，会与这张空桌形成对照。"),
("People are canceling future stays. The word has gotten out.”",
 "car is in the lot.”",
 "Noeline wearily 说 can't think about that、people 在 cancel future stays、word 已传开；suspects 们 for now 还 staying；Allie 问是否都 on-site，Noeline 报：Yale 与 Kiki 去工作、Freddy somewhere with daughter、不确定 Felicity、Ozzie lurking、Frasier reading（nose in book）、不知道 Xenia Blair 在哪但她 car 在 lot。",
 "canceling future stays, word has gotten out, Suspects? They’re staying, For now, on-site, lurking, nose in a book, no clue where, car is in the lot",
 "canceling 与 word gotten out 把名声崩坏写成两步，lurking 的潜伏词随即把 Ozzie 写成阴影里的人；car is in the lot 的物证句把 Xenia 的缺席写成可查的停车记录。",
 "在场名单先按 Noeline 的版本记。Xenia 的车在、人不在，是本章后面她从 piano 后冒出的伏笔。"),
("The landline phone jingled. She answered,",
 "rolled her eyes.",
 "landline phone jingled，Noeline 接起请对方 brief pause 等待，打电话到 Imogen Grimshaw 房报 Allie 到达，再 refocus 回 hold 上的 caller，说 understand you're upset、incident 后尚无 ghostly appearances；Allie whisper Ghosts？Noeline rolled eyes。",
 "landline phone jingled, brief pause, on hold, ghostly appearances, since the incident, whispered, rolled her eyes",
 "brief pause 的 hold 动作把电话写成三方调度，ghostly appearances 的安抚词随即把客人的恐惧写成超自然焦虑；rolled eyes 的回应则把这份恐惧定义为无稽。",
 "Ghosts 的玩笑在电话里出现。后面 Helga 引 La Rochefoucauld 说 true love 如 ghosts，同一词在两处回响。"),
("Don’t be mad at me, but I brought treats.”",
 "and tea.”",
 "Allie 把 pastry boxes 递给 dusting tabletop 的 Helga 说别生气她带了 treats，Helga 说好、guests 现在只吃 sugar sugar sugar；她 set aside feather duster、打开 box 把两打 cookies 加进 half-empty platter、把 container disposed 桌下 out of sight，说 anxious soul 最好 comfort 是 sugar 与 tea。",
 "brought treats, feather duster, Sugar, sugar, sugar, set aside, half-empty platter, disposed of the container, out of sight, anxious soul, best comfort",
 "Sugar 三连的重复把 inn 的饮食生态写成糖分依赖，out of sight 的藏盒动作随即把礼物写成私下的安抚而非公开的供奉，tea 的并列则把 comfort 落到可冲泡的日常上。",
 "Helga 的 sugar 哲学先记。后面她 dusting 时的焦虑，会被这份甜暂时压住。"),
("I must’ve missed seeing it when I arrived.",
 "few have seen.’”",
 "Imogen set box 在 counter、peering parlor 时发现 mistletoe，race 到 arch 下 puckered lips，说 love allure of mistletoe、wish 有 true love 来吻；Helga mutter 没有 such thing，称她 curmudgeon，Helga glower 引 La Rochefoucauld：True love is like ghosts, which everyone talks about and few have seen。",
 "missed seeing it, Mistletoe, raced to the arch, lips puckered, allure of mistletoe, one true love to kiss, curmudgeon, ghosts, everyone talks about and few have seen",
 "puckered lips 的姿势把 mistletoe 的仪式写成身体表演，few have seen 的引语随即把 true love 定义为无人见过的幽灵，romantic 的峰值被哲学的一盆冷水浇灭。",
 "Imogen 的 mistletoe 表演是全章最轻的一拍。它与 Helga 的 ghosts 引语同框，爱情与死亡在同一拱门下并置。"),
("she sounded horrible. Raspy.",
 "acted in her stead.”",
 "Helga 转述 client 说声音 horrible raspy 不像自己，重复 sounded 一词点明 Blair 在 call 上 not visible、只用 avatar，她开始 wonder Blair 是否根本没上 call、是否有人 acted in her stead。",
 "sounded horrible, Raspy, not at all like herself, Sounded, not visible on the call, avatar, acted in her stead",
 "sounded 的重复强调把 Helga 的疑点钉在声音上，avatar 一词随即把 Zoom 的虚拟替身写成可疑的遮羞布，acted in her stead 的替身猜想第一次被说出口。",
 "Helga 的秘密是本章的引爆点。她守不住的不是八卦，是对 alibi 的怀疑，后面她会自己把它说完整。"),
("But Miss Blair is elegant. Professional.",
 "Good job.”",
 "Helga 继续：她自己做过 Zoom 也不开 video、不好看上镜，但 Blair elegant professional 为何不 show face 给 client、present 才能 seal deal；她猜 Blair 或许 tiptoed down to parlor 杀了人，但又说若她不是 murderer 自己 speaking out of turn；Allie 按她手臂安慰：没惹麻烦，只是 questioned an alibi 做得好。",
 "elegant, Professional, show her face to a client, present to seal the deal, tiptoed down to the parlor, killed, speaking out of turn, questioned an alibi, Good job",
 "elegant professional 与 not show face 的反差把 Blair 的缺席写成不专业，seal the deal 的成交词随即把露脸写成交易的必要条件；questioned an alibi 的肯定则把 Helga 的泄密转成正当的质疑。",
 "Helga 的质疑已被 Allie 接住。后面 Xenia 从 piano 后冒出时，这场对话的回声会直接砸到她脸上。"),
("I was checking out this old stool.",
 "sell this one to me?”",
 "她称在 checking stool、爱它、想买回 bookstore 帮 customers 够 upper shelves（ladders precarious），找 designer’s mark 想 purchase 一样的，无 mark，问 Noeline 是否会 sell this one。",
 "checking out this old stool, designer’s mark, purchase one, upper bookshelves, ladders, precarious, sell this one to me",
 "checking out 的借口把她的停留写成购物而非搜寻，designer’s mark 的缺失则让这个借口落空。",
 "Xenia 的 piano 后现身是本章最戏剧的一拍。她找 mark 的说辞与 Helga 刚说的 tiptoed parlor 严丝合缝，读者要对比两人的说法。"),
("I felt like I was coming down with a cold, so I soaked my face with warm compresses.",
 "look presentable, don’t you?”",
 "Xenia 解释：cold 快来了，用 warm compresses 擦掉 makeup 后 realizing 脸素颜，forced laugh 说不可能让 client 看到那样、自己 too old without makeup、头发还 tied in knot 指 nape。",
 "forced a laugh, coming down with a cold, warm compresses, wiped off all my makeup, too old to go without makeup, tied in a knot, nape of her neck, presentable",
 "forced laugh 的强笑与 wiped off makeup 的素颜叙述把借口写成连环，tied in a knot 的头发细节随即把不露脸的理由堆到三层；blinked rapidly 的快眨则把心虚落到眼皮上。",
 "Xenia 的借口链先记：cold、compress、makeup、knot 四层。层数越多，越像临时编的，后面盘问会逐层拆。"),
("I tiptoed to the stepping stool, crouched down, and inspected it.",
 "meticulous housekeeper.",
 "Allie tiptoe 到 stool 蹲下 inspect，无 designer’s mark，felt around base 时注意到 floor 上 few scratches，猜是 Tegan 挂 mistletoe 后复位时 marred 的，也可能不是；她 deftly nudged stool 一边，beneath nothing，peer behind piano back edge 也无 unusual，连 dust bunny 都没有，赞 Helga 是 meticulous housekeeper 兼 fantastic cook。",
 "tiptoed to the stepping stool, crouched down, inspected it, designer’s mark, felt around the base, scratches on the floor, accidentally marred the surface, nudged the stool to one side, Nothing lay beneath, peered behind, dust bunny, meticulous housekeeper",
 "tiptoed 与 crouched 把 Allie 的检查写成潜行动作，marred the surface 的划痕猜测随即把 stool 的位置移动写成可追溯的痕迹；dust bunny 的缺席则反证 Helga 的清洁不留死角。",
 "Stool 下无物先记。划痕若来自 Tegan 复位，时间点在挂 mistletoe 时；若不是，Xenia 的检查另有目的。"),
("Ozzie stared back at me. Waiting.",
 "pitted the boys against each other while they were growing up? Had Scroggie?",
 "Ozzie stared waiting，Allie 学 Xenia 说在查 stool 由谁做；Ozzie 说 old thing useless、像 my cousin、not worth wood、two steps 不如 three-step ladder，march out；Allie wonder 他 fixation with cousin 为何：父母是否 fought、elders 是否 pitted boys against each other、是否 Scroggie 干的。",
 "stared back at me, Waiting, checking to see, useless, Like my cousin, Not worth the wood it’s made of, three-step ladder, marched out of the room, fixation with his cousin, pitted the boys against each other",
 "useless 的连贬把 stool 与 Freddy 并列成同等废物，three-step ladder 的比较随即把贬损落到具体物上；pitted against each other 的设局猜测则把家族旧怨写成人为的对立。",
 "Ozzie 对 Freddy 的恨先记为 fixation 级别。后面 Freddy 讲 dating 旧事时，这份恨会得到出处。"),
("You’re not fat, Daddy.” She had an unmistakable wheeze in her tone,",
 "because she’d gone blue from lack of oxygen.",
 "Tinsley 说 You're not fat, Daddy，tone 有 wheeze、显然 asthma；Felicity 说过 illness under control，但 Allie 想起 gym 同学 terrible bout 缺氧发蓝被 whisked hospital。",
 "wheeze in her tone, suffered from asthma, illness under control, gone blue from lack of oxygen, whisked to the hospital",
 "wheeze 的喘声把 Tinsley 的病染在语气上，gone blue from lack of oxygen 的高中回忆则把 asthma 的严重程度写成可视的发蓝，Freddy 的照护负担有了画面。",
 "Tinsley 的哮喘先记外显：wheeze 与发蓝史。后面 mother-in-law 拿 inhaler 的动作，会与这段回忆互证。"),
("I was taking a walk for a few minutes.",
 "her bone would snap in two.”",
 "Freddy face reddened 说 absolutely not、gossip is devil's radio、自己 walk few minutes、Felicity 没杀 Gilbert、她 broken arm；对方说 other arm perfectly fine，Freddy snarled 说 other arm 童年就 broke、lacks strength、clobber with bust 或 bat bone 会 snap in two；Tinsley face pinched with concern。",
 "taking a walk for a few minutes, broken arm, perfectly fine, lacks strength, clobber someone with a bust, bone would snap in two, face pinched with concern",
 "devil's radio 的习语把 gossip 写成魔鬼电台，snap in two 的断骨画面随即把弱臂写成不可能的凶器；pinched with concern 的小脸则把大人的争论写到孩子脸上。",
 "Felicity 的弱臂成为 alibi 的物证。后面若有人质疑她握 bust，必须先过这条 snap 的物理门槛。"),
("My first wife,” Freddy explained.",
 "sole heir.”",
 "Freddy 解释 dating（air quotes）时 Ozzie 曾在追她、三人都十三岁、Ozzie 自此 held against 他，其 mother fanned fire、恨 Freddy dad spendthrift 离开她姐姐（Freddy mother）陷 lurch；如今双方父母已逝，Ozzie 最想 Freddy big way fail、好由他当 Uncle Scroggie 的 sole heir。",
 "my first wife, dating, air quotes, thirteen, held it against me, fanned the fire, spendthrift, in the lurch, passed on, see me fail in a big way, sole heir",
 "air quotes 把 dating 写成大人式的讽刺，fanned the fire 的扇风动作随即把母亲的挑拨写成助燃；sole heir 的继承词把 Ozzie 的恨落到遗产上，big way fail 的盼头则把动机写成等待对手垮台。",
 "Ozzie 恨 Freddy 的根源先记：十三岁时的情敌 + 母亲扇风 + 继承盼头。后面他 plant 药与指控 Freddy，都要回到这条旧线。"),
]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 17. Chapter 17\n\n## 本章导航\n")
out.append("- **一句话概括**：Allie 带 cookies 与 Grimshaw 的书回 inn，Noeline 忙于退订电话，Imogen 对 murder 兴奋并住下；Helga 揭 client 的 Zoom 不露脸疑点，Xenia 从 piano 后现身解释查 stool，Allie 检查 stool 无物，Freddy 讲 Ozzie 自十三岁起的情敌旧怨与 sole heir 盼头。")
out.append("- **情感弧线位置**：从 cookies 入场的暖意进入 inn 的压抑，Xenia 现身后转入 Freddy 父女的紧张，最后停在继承旧怨的沉重尾音。")
out.append("- **线索结构**：Zoom avatar 疑点、stool 划痕与空无、Felicity 弱臂物证三线并行，Ozzie 的旧怨补全动机背景。")
out.append("- **人物弧线**：Helga 从守信者转为泄密者，Xenia 的借口链层层叠加，Freddy 的照护压力在女儿哮喘发作时外显。")
out.append("- **叙事手法**：送货动线带出各房间，闲谈中穿插旧事，stool 检查与父女对话收束全章。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("dragées","糖衣珠饰",{"s":"decorated them with hard icing and dragées—small, shiny silver balls.","e":"shiny silver balls."}),("harmonizing","和声演唱",{"s":"harmonizing a cappella to “O Little Town of Bethlehem.”","e":"to “O Little Town of Bethlehem.”"}),("wan","憔悴的",{"s":"Without lipstick, she looked wan.","e":"she looked wan."}),("lurking","潜伏着",{"s":"Ozzie’s lurking.","e":"Ozzie’s lurking."}),("curmudgeon","脾气暴躁的人",{"s":"Oh, Helga, you’re a curmudgeon,” Mrs. Grimshaw said.","e":"you’re a curmudgeon,” Mrs. Grimshaw said."}),("avatar","虚拟形象",{"s":"used an avatar. I believe that is the term.","e":"that is the term."})]),
("⭐⭐ 进阶",[("scribbling","潦草书写",{"s":"where Noeline was scribbling in the guest ledger.","e":"in the guest ledger."}),("wan","placeholder",{"s":"x","e":"x"}),("snap","猛地坐直",{"s":"Xenia shot upright on the far side of the piano","e":"far side of the piano"}),("mortified","极度尴尬的",{"s":"looking mortified, her cheeks as crimson","e":"her cheeks as crimson"}),("crimson","深红色的",{"s":"her cheeks as crimson as the cranberry-colored sweater","e":"as the cranberry-colored sweater"}),("prattling","喋喋不休地说",{"s":"She was prattling, which—call me suspicious—made her sound super guilty.","e":"made her sound super guilty."})]),
("⭐ 常用",[("cookies","饼干",{"s":"pulled two dozen round sugar cookies from the freezer,","e":"from the freezer,"}),("inn","客栈",{"s":"drove to the inn.","e":"to the inn."}),("sugar","糖",{"s":"Sugar, sugar, sugar.”","e":"Sugar, sugar, sugar.”"}),("tea","茶",{"s":"That and tea.”","e":"and tea.”"}),("phone","电话",{"s":"The landline phone jingled.","e":"phone jingled."}),("cat","猫",{"s":"Come back, kitty,” Pippa squeaked","e":"kitty,” Pippa squeaked"})]),
]
vocab[1][1][1]=("wan","憔悴的",{"s":"Without lipstick, she looked wan.","e":"she looked wan."})
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\nAllie 带 sugar cookies 回 inn，Imogen 的兴奋与 Helga 的 Zoom avatar 疑点接连引爆，Xenia 从 piano 后现身解释查 stool 反被 Allie 拆穿；Freddy 讲 Ozzie 自十三岁起的情敌旧怨与 sole heir 盼头，哮喘的 Tinsley 在旁见证父亲的紧绷。")
(book/"ch18 chapter 17.md").write_text("\n".join(parts))
print("written",len(blocks))
