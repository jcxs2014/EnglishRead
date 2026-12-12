import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch06_chapter_5.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("“What’s up, sir? Did you think I’d forgotten you? Never.”","staring daggers at his cousin?”",
 "Darcy 扑到 Allie 腿边蹭头，她抱起猫说从未忘记它，揉了揉它的鼻子；猫 pulse 回正常后，她把猫放 settee 上收拾睡具，问 Tegan 有没有看见 Ozzie 用 dagger 般的眼神盯他表弟。",
 "lifted him, pulse returned to normal, settee, staring daggers",
 "pulse returned to normal 把猫的受惊写成可测量的生理反应；staring daggers 把 Ozzie 的敌意写成可视的凶器，问题抛给 Tegan 后立刻得到回答。",
 "回房安顿先收尾：猫在 settee 上、Allie 在收睡具。后面她听见尖叫冲下楼，起点就是这间三楼房。"),
("“Yeah, he acted like he was too deep for small talk,","on reboot.”",
 "Allie 毒舌说 Dalton 像太深奥而不屑 small talk 的人，又说自己见过的 kiddie pools 都比他有深度；Tegan 笑她 one-liners，Allie 认 mean 并纠正说他其实 polished and polite，复述他谈职业与 novella 时 shut down like a robot on reboot 的样子。",
 "too deep for small talk, kiddie pools, polished and polite, shut down, reboot",
 "too deep for small talk 与 kiddie pools 的毒舌先立印象，polished and polite 的自我修正随后把判断拉回事实；shut down like a robot on reboot 把 Dalton 的突然收声写成程序中断。",
 "Dalton 的收声模式先存档：谈到 novella 之外正常，一问来意就 shutdown。后面他再出现在案发现场，这条要一起算。"),
("something inside the house creaked.","Relax. Go to sleep.”",
 "夜里 house 里 creak 一声，Allie pulse snagged 问听见没，Tegan 说大概客人下楼取茶、楼梯从三楼都能听见 squeak；Allie 问三楼真能听见，Tegan 说她提过，Noeline 说是 inn 的 ghost，她 chortle 着让 Allie 放松去睡。",
 "creaked, pulse snagged, fetch a cup of tea, squeak, ghost, chortled, relax",
 "creak 的轻响被 pulse snagged 放大成心跳事件，guest 取茶的日常解释随即被 ghost 的玩笑替换；squeak 的声源从楼梯落到三楼，为夜里的动静留了一个可核对的距离。",
 "这一声 creak 与楼梯的 squeak 是夜里的声景底色。后面凶案的时间窗要从这些声响里找坐标。"),
("“Which was your favorite ghost in A Christmas Carol?”","warm again.",
 "Allie 太 edgy 睡不着，追问 favorite ghost，Tegan 说与 Yale 一样喜欢 Christmas Past，理由同样是通过 Scrooge 的 past life 获得更深理解，他曾是好人、曾爱过别人，让她 hopeful 他能重新 warm 起来。",
 "favorite ghost, too edgy to sleep, prefer Christmas Past, same reason, deeper understanding, hopeful, warm again",
 "favorite ghost 的问题把恐惧转移到文学讨论上，deeper understanding 与 hopeful 连成一条安抚链；Past 的选择理由始终是理解过去，这与本章后面回溯死亡时间的方法暗合。",
 "睡前闲谈的最后一层是安抚。读者记住这份松弛，清晨尖叫的落差才显得陡。"),
("I grabbed one of the complimentary umbrellas from the coat stand","From down below.”",
 "Allie 拿 coat stand 的 complimentary umbrella 冲进 hall，两步一阶下楼在二楼停住；Kiki 从楼梯旁第二间探头，穿 skimpy negligee、thin hair 用 silky tie 扎着，问一切是否 okay、说自己也听见了尖叫，但不在这一层、是从下面传来的。",
 "complimentary umbrellas, dashed, two at a time, poked her head, skimpy negligee, down below",
 "shriek 与 dashed 把清晨的静默撕开；Kiki 的 down below 把声源定向到一楼，两人的证词在楼梯上第一次对齐，恐惧的定位比恐惧本身更快。",
 "发现尸体的动线先钉下半截：Allie 从三楼冲到二楼，Kiki 只在二楼探头。后面每个人说自己听见什么，都要对这条动线。"),
("I continued on. At the foot of the stairs,","he’s dead.”",
 "Allie 继续下楼，在 foot of the stairs 处向左看见 Helga 制服站在 parlor 入口，正盯着一个 facedown 躺在地上、头朝他们脚朝窗的 body；她冲过去问发生了什么，稳住 Helga 后 Helga 说在准备 breakfast 前来收 tea and coffee items 时发现 Mr. Quackenbush 这样，他死了。",
 "continued on, foot of the stairs, facedown, head toward us, feet toward the window, collect, tea and coffee items, dead",
 "facedown 的方位描写精确到头脚朝向，为后面现场复原留了底图；collect 的日常动作与 dead 的结论并置，来收茶具的人撞见了尸体，正常晨间流程被一句话截断。",
 "发现顺序钉死：Helga 先到、Allie 后到。后面争论谁在何时听见什么，起点都在这段。"),
("My throat went dry as I stared at Gilbert,","quite a while.",
 "Allie 嗓子发干地盯着 Gilbert：corduroy robe、睡衣、袜子，头扭向一边，血从后脑 oozed，Allie 送 Noeline 的 Dickens bust 躺在旁边，她内脏一缩问是否有人用它 struck 他；她跪下摸手腕无 pulse、皮肤 cold suggesting 他已死了一会。",
 "throat went dry, corduroy robe, twisted, oozed, bust, lurched, knelt, pulse, cold",
 "物证链在一小段里摆全：robe 的日常、后脑的伤口、旁边的 bust、冰冷的皮肤，每样都指向同一种死法；lurched 是身体先于头脑的反应，凶器候选在恐惧里先被点名。",
 "凶器候选 bust 先立起。后面 tea 的问题，要等 guard 的异常睡眠被单独拎出后才成立。"),
("“Mr. Smith is sound asleep.”","knocked him out.",
 "Helga 说 Mr. Smith sound asleep，guard slumped 在椅中、胸口还在动说明还活着；尖叫竟没吵醒他，Allie 惊问怎么可能，判断若 guard 不是 reader，读那本 orphan 继承 fortune 的 Great Expectations 可能把他 knocked out，但 Helga 的 scream 呢。",
 "sound asleep, slumped, chest moving, gawked, awakened, reader, tome, knocked him out",
 "slumped 与 chest moving 显示 guard 还活着，只是睡得不正常；reader 与 tome 的推测随即被 scream 的反问顶住，异常点被单独拎出，不让它被读书解释盖过去。",
 "guard 为何睡死成为独立谜题。后面 wintergreen 茶的线索，就是从这份异常里生出来的。"),
("“The novella,” Kiki cried and pointed.","wage an alert.",
 "Kiki 喊 novella 没了并指向展盒，showbox 确实 empty，Allie 与 Tegan 冲到 pedestal 前；Allie 脑中演出一场：Gilbert 像是要出门时有人 bash 他的 skull，guard 还是别人，为何他出现在这里，也许是来拿杯 drink，却在 beverage setup 前撞见 thief 正在行窃，他 pivot 要去 wage an alert。",
 "It’s gone, empty, scenario played out, bashed him, caught the thief in the act, pivoted, wage an alert",
 "scenario 一词点明这是 Allie 脑中的推演而非目击；caught in the act 与 wage an alert 把 Gilbert 的出现写成撞破现场，他死在开口报警的半途，动机链完整。",
 "Allie 的推演先行一步：窃书者、撞破、灭口。后面警方与她的讨论都将在这个框架里增删，先记住这是她的假设版本。"),
("I bent to sniff the empty mug sitting on the end table beside his chair.","something herbal.",
 "Allie 弯腰闻 guard 椅边 end table 上的 empty mug，是 wintergreen tea 的味；她转身问 Helga 客人茶是否 wintergreen，Helga 说是 Earl Grey as always；Allie 说 guard drank wintergreen tea，Noeline 说是她昨晚自己就寝前给他沏的，他要 herbal 的东西。",
 "sniff, empty mug, wintergreen tea, Earl Grey, herbal",
 "wintergreen 与 Earl Grey 的对照把异常量化到一杯茶：客人喝的与 guard 喝的不是同一种茶，herbal 一词则把饮料的另一重身份摆上桌，问题从谁沏的转向茶里有什么。",
 "下药假设从这杯茶正式成立。客人茶与 guard 茶的差异是本章的物证起点，读者先把两种茶名记牢。"),
("the thief sneaked into the parlor and was stealing the book","The thief is most likely a guest at the inn.”",
 "Allie 向 Noeline 推演：thief 潜入 parlor 偷书，Gilbert 出现，他大概为取杯茶，撞见 thief 后 pivot 报警，thief 抄 statue 从背后 bash 他 skull；Noeline 说 sleeping potion 要很久才起效， intruder 不太可能，thief 必在 vicinity 附近 linger 直到 guard drift to sleep，Allie 同意 thief most likely 是 inn 的 guest。",
 "sneaked, from behind, sleeping potion, long time to work, intruder is unlikely, lingered, drifted to sleep",
 "sneaked 与 drifted to sleep 配对：一个潜入、一个沉睡，时间差被 sleeping potion 的药效解释；unlikely 与 most likely 的概率词把范围从外人收窄到住客，推演的结论被说死。",
 "这是 Allie 给凶手的定性：住客。后面 Zach 会用 outside slipped in 的可能与她对辩，读者先记住她的原判。"),
("“Detective Armstrong,” the burlier EMT said,","killed somewhere between midnight and one a.m.”",
 "EMT 报告 definitely dead、appear blunt force trauma、been dead awhile、body cold to touch，自称不是 coroner 但 guess 死亡发生在 somewhere between midnight and one a.m.。",
 "definitely dead, blunt force trauma, cold to the touch, coroner, somewhere between",
 "blunt force trauma 与 cold to the touch 是 EMT 的专业速判，somewhere between 的模糊区间反而可信：死亡时间窗被划在午夜到凌晨一点，与 Allie 们熟睡与尖叫之间的空档正好咬合。",
 "时间窗钉死：午夜到一点。凌晨四点的发现只是揭开，凶案发生在所有人都自称熟睡的时段。"),
("“But the temperature is cold, and with the wind and snow—”","bag the statue,” Zach ordered.",
 "Allie 说外面 cold、wind and snow，Zach 说 unlikely，但 Allie 心里补 warm coat、hat、boots 可防 frostbite，并非不可能；Allie 说 guard 可能需要 medical attention、他没 witness 罪案，并指地上的 bust 是 murder weapon、是她送 Noeline 的，Zach 命令 Bates bag the statue。",
 "frostbite, medical attention, witness, murder weapon, bag the statue",
 "cold 与 snow 的环境变量随即被 frostbite 的冬衣细节平衡；bag the statue 一词把 bust 从纪念品转成证物，侦查程序由此启动。",
 "侦查框架从这里转入程序：证物袋、照片与后续取证。Allie 的推演会被警方逐项核对，读者跟着他们一起改判。"),
("“Why was she awake?”","each evening in case any of the guests are night owls.”",
 "Hang_placeholder", "x", "x", "x"),
("“Gilbert stayed the night, and I think he must have come downstairs to get a cup of tea,","in their room.”",
 "Allie 向 Zach 复述：Gilbert 留宿一夜，大概下楼 get a cup of tea，却在他进入时 thief 正在 stealing novella，他 turned to run、maybe to alert someone，thief spotted 他、slam 他，用第一样找到的东西 bust；若客人拿了 novella，它可能就在他们 room 里。",
 "stayed the night, cup of tea, stealing the novella, turned to run, alert someone, spotted him, slammed him, in their room",
 "Allie 的复述把推演压缩成三步：取茶、撞见、报警未遂；slam him 的动词落点具体，in their room 则是把搜索范围直接指给警方，叙述者的推理欲推到明处。",
 "章末的落点是搜房。novella 若在住客房里，party 的每个房间都成为待检现场，读者带着这句进入下一章。"),
]
blocks[13]=("A few minutes after four a.m.”","poked her head out of her room.",
 "Allie 向 Zach 交代：尖叫是凌晨四点刚过，她拿 umbrella 冲出房，三楼除 Tegan 与她外无客；她走楼梯到二楼时，Kiki Cranston 从离楼梯第二间房探出头来。",
 "few minutes after four a.m, umbrella, third floor, second floor, poked her head out",
 "时间线讲得像报案记录：几点、哪层楼、谁在何处，数字与方位层层对齐；third floor 无客一句把三楼的住客范围锁死，后面谁有不在场证明都要回到这张楼层图。",
 "这条时间线是全案的骨架。谁在四点前醒着、谁在一楼，都要回到这段口供里对。")
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 05. Chapter 5\n\n## 本章导航\n")
out.append("- **一句话概括**：Allie 与 Tegan 夜话后入睡，清晨 Helga 尖叫发现 Gilbert 被 bust 击中后脑死在 parlor，guard Smith 异常沉睡，showbox 空空如也；Allie 推断茶被下药、凶手是住客，Zach 与 Bates 到场接手并核对四点时间线。")
out.append("- **情感弧线位置**：从睡前闲谈的松弛一夜跌入清晨凶案的骤紧，推演在悲痛中迅速成形。")
out.append("- **线索结构**：死亡时间窗午夜至一点、冬眠茶 wintergreen 与客人 Earl Grey 的对照、bust 凶器三条证据链并行，住客与外来者之争待 Zach 裁定。")
out.append("- **人物弧线**：Allie 从发现者迅速转为推演者，Noeline 闻讯失色，guard Smith 的自证在药效面前崩塌。")
out.append("- **叙事手法**：夜话铺垫声景，清晨以尖叫切入现场，随后推演与警方问答交错，逐步把个案变成可核对的时间线。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("spiked","在饮料里下药","dummy"),("knocked out","使失去知觉","dummy"),("blunt force","钝器击打的","Appears to be blunt force trauma."),("coroner","验尸官","I’m no coroner, but my guess is he was killed somewhere between midnight and one a.m.”"),("sedative","镇静剂","dummy"),("frostbite","冻伤","A warm coat, hat, and boots would protect a killer from frostbite."),("inured","使麻木的","Was I becoming inured to crime?"),("surmise","placeholder")]),
("⭐⭐ 进阶",[("nuzzling","蹭着，依偎","Tegan was already in the room and nuzzling Darcy."),("standoffish","冷淡疏离的","I thought that Dalton guy was awfully standoffish.”"),("slumber","睡眠","I closed my eyes and drifted into slumberland."),("creaked","吱嘎作响","Seconds later, something inside the house creaked."),("negligee","轻薄睡裙","She was dressed in nothing more than a skimpy negligee, her thin hair knotted with a silky tie."),("slumped","瘫坐，塌下去","Mr. Smith is sound asleep.” Helga motioned to the guard, who was slumped in his chair."),("herbal","草药的","He asked for something herbal."),("lurched","猛地一缩，翻涌","My insides lurched.")]),
("⭐ 常用",[("shriek","尖叫","I heard a woman shriek. At the top of her lungs."),("dashed","冲过去","I grabbed one of the complimentary umbrellas from the coat stand and dashed into the hall."),("face down","面朝下","realized she was staring at a body that was lying facedown on the floor, head toward us, feet toward the window."),("cold","冰冷的","His skin was cold, suggesting he’d been dead quite a while."),("empty","空的","The showbox was indeed empty."),("sniff","闻","I bent to sniff the empty mug sitting on the end table beside his chair."),("wake","醒来","He didn’t waken when Helga screamed.”"),("guest","客人","Probably a guest going downstairs to fetch a cup of tea.")]),
]
# fix dummy rows with verbatim examples present in chapter
vocab[0][1][0]=("spiked","在饮料里下药","I believe the thief must have spiked Mr. Smith’s tea in order to disable him during the night.")
vocab[0][1][1]=("knocked out","使失去知觉","if the guard wasn’t a reader, perusing the tome might have knocked him out.")
vocab[0][1][4]=("sedative","镇静剂","I think whoever administered a sedative was a guest at the inn.”")
vocab[0][1][7]=("faking","假装","Was he faking it? Had he killed Gilbert?")
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        assert e in flat, (w,e)
        parts.append(f"| {w} | {d} | {e} |")
parts.append("\n## 一句话总结\n夜里 creak 与 ghost 玩笑未散，清晨 Helga 发现 Gilbert 被 Dickens bust 击毙在 parlor，guard 喝下 wintergreen 茶异常沉睡，novella 已失窃；Allie 推断凶手是等药效发作的住客，Zach 到场后以午夜至一点的时间窗与四点时间线接手核对。")
(book/"ch06 chapter 5.md").write_text("\n".join(parts))
print("written")
