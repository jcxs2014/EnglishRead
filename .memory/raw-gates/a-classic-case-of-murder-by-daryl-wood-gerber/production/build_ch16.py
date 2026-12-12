import re, pathlib
book = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
flat = re.sub(r"\s+", " ", (book/"text/ch16_chapter_15.txt").read_text())
def ex(s,e):
    i=flat.index(s); j=flat.index(e,i)+len(e); return flat[i:j]
blocks=[
("When I left Lillian’s, my mind was roiling with disparate thoughts:",
 "reconsider Scroggie as a suspect.",
 "离开 Lillian 家时 Allie 思绪 roiling：Magda 如何 teased 孙女、Noeline 如何 maddened 大女儿、母亲与 Evelyn 的 prickly friendship 如何可能 mend；这些 disjointed musings 领她 reconsider Scroggie 作为 suspect。",
 "roiling, disparate thoughts, teased her granddaughter, maddened her eldest, prickly friendship, on the mend, reconsider Scroggie as a suspect",
 "roiling 的翻卷状态把三条家庭线搅在一起，mend 一词随即把母亲与 Evelyn 的关系写成待修复的东西，disjointed musings 的跳跃则自然滑向 Scroggie 的嫌疑重估。",
 "回家路上的思绪先铺三条家庭线。Scroggie 的重估不是突兀转折，是这三条线搅出的自然落点。"),
("What did I really know about him? Yes, he was a businessman and lender,",
 "help bridge the gap?",
 "Allie 自问对 Scroggie 真知道什么：他是 businessman 与 lender、以 fixated with money 出名；Vanna 是否对了？他是否 messed up personal accounts 并试图 obtain loan？novella 保单 huge payout 是否能 bridge gap？",
 "businessman and lender, fixated with money, messed up his personal accounts, obtain a loan, huge payout, insurance policy, bridge the gap",
 "fixated with money 的定性把 Scroggie 的欲望写成职业病，messed up 与 bridge the gap 的财务动词随即把猜测落到账本上，问号的连续性显示她在自问自答中推演。",
 "Scroggie 的嫌疑在这里从玩笑变成财务推演。后面嫌疑表里他的列，会按这一问答的逻辑填。"),
("I refocused on the guests at the inn.",
 "she might have a trust fund.",
 "Allie 开车回家的路上 refocus 到 inn guests：Kiki 在 diner 工作不意味她需要 financial boost，鉴于她 mother 的 wealth，她可能有 trust fund。",
 "worked at the diner, financial boost, mother’s wealth, trust fund, refocused on the guests",
 "financial boost 的委婉词把缺钱写成需要提振，trust fund 的可能性随即把 Kiki 从缺钱名单里暂时划出，Allie 的推理在自我纠偏中前进。",
 "Kiki 的嫌疑被Allie自己按下。后面 Tegan 查她的网站与工作时，这条 trust fund 的猜测仍是空白。"),
("What about Ozzie? He was such a hard-edged guy.",
 "Get real, Allie. Do not create a soap opera where there is none.",
 "Allie 想 Ozzie：hard-edged、always cracking wise、exceedingly dismissive、无疑恨 Freddy；她猜他是否 resent 表弟与 Felicity 的 happiness、是否曾瞄准 Felicity 又被她 thrown over 给 Freddy；随即 Get real 自止：不要在没有的地方编 soap opera。",
 "hard-edged guy, cracking wise, exceedingly dismissive, hated Freddy, resent his cousin’s happiness, aimed his sights on Felicity, thrown over, soap opera",
 "cracking wise 与 dismissive 两词把 Ozzie 的尖刻写成日常状态，aimed his sights 的狙击比喻随即把感情猜测推向极端；Get real 的自止则把 soap opera 的编剧冲动按住。",
 "Ozzie 的感情猜测被 Allie 自己否决。她保留的是他的 hard-edged 与恨 Freddy，后面的栽赃推论只用这两条，不用感情线。"),
("Cookie was the one endearing phrase my parents had ever given me.",
 "sneak a stash into my dresser drawer.",
 "Fern 来电称 Allie Cookie、说我们在 ahead 十三小时，Cookie 是父母给过的唯一 endearing phrase，不叫 Sweetie 或 Honey；离谱的是他们不许她童年吃 cookies，她得在 Tegan 家烤、偷藏 stash 进 dresser drawer。",
 "endearing phrase, Not Sweetie or Honey, hadn’t allowed me to eat cookies, bake them at Tegan’s house, sneak a stash, dresser drawer",
 "endearing phrase 的郑重命名把 Cookie 写成家庭货币，sneak a stash 的偷藏动作随即把这份甜蜜写成地下交易，Allie 的烘焙人生起点藏在 dresser drawer 里。",
 "Cookie 的来历先记。它解释 Allie 为何以烘焙为业：被禁的东西成了她的职业，也是她与父母距离的测量计。"),
("Throughout my childhood, my mother and father demanded I fill my head with nonessential facts.",
 "the more I would recall.",
 "童年父母要求她把头脑填满 nonessential facts，相信越 challenge 自己记、recall 越多。",
 "fill my head with nonessential facts, challenged myself to remember, recall",
 "nonessential facts 的无用定义随即被父母的教育信念反转：无用之学正是记忆训练；nonrectangular flag 的冷知识考题则把训练现场演示了一次，Allie 的竞答流畅本身就是成果。",
 "冷知识是 Allie 的思维肌肉。后面她查 Gilbert 履历、记时间线 edges，都是这套童年训练的成人版。"),
("Evelyn and I spoke.” She said it matter-of-factly.",
 "married to facts and figures and mathematical enigmas.",
 "Fern matter-of-factly 说她与 Evelyn 谈过、working things out，承认友情终结是自己做的；Allie 惊心：Fern rarely acknowledged being at fault；Fern clucked tongue 说 over a boy，early twenties 的自己是 flibbertigibbet，Allie 坚持 never、说自己一直把母亲看作 stern taskmaster、humorless soul 沉迷 facts figures enigmas。",
 "matter-of-factly, working things out, admitted, end of our friendship was my doing, rarely acknowledged being at fault, flibbertigibbet, stern taskmaster, humorless soul",
 "matter-of-factly 的平静语气与 rarely acknowledged 的罕见性对撞，flibbertigibbet 的自嘲随即把母亲从 stern taskmaster 翻成年轻时的浮躁者，Allie 的固有印象第一次松动。",
 "Fern 的自认是本章的情感转折。她承认错的那一刻，Allie 的父母图景需要重画，后面 therapy 的提议才不突兀。"),
("Evelyn thanked me,” Fern continued, “saying she and he would’ve been completely wrong for one another.",
 "driving force to carry us through life?”",
 "Evelyn 感谢她说二人 completely wrong for one another，自己生活很好并 encouraged Fern 也如此；Fern sigh 问 hold on to past fierceness 是否 silly、anger 是否应是 driving force。",
 "completely wrong for one another, made quite a life for herself, encouraged me to do the same, hold on to our past, driving force",
 "forgiven me 的被动接受与 dumped every vestige 的彻底清除形成情感的双向断裂，driving force 的追问随即把旧恨写成人生燃料，Fern 的反省落点在更广的人生观上。",
 "Fern 的过去讲完了。她与 Evelyn 的和解是完整的：承认、感谢、放下。Allie 的 pang 与 tiptoeing 思考由此被触发。"),
("Have you considered therapy?”",
 "looks after you.”",
 "Fern 突转说 another murder、问是否考虑 therapy，Allie stunned 如被 ice water 泼、强笑说你不信 therapy；Fern 说有谁可 talk 能帮助、她是 first on scene（Allie 纠正 second）、Zach 是否 sensitive to needs，Allie 勉强说 yes；Fern 说 Evelyn speaks highly of him、你 deserve 有人 respect 又 looks after。",
 "considered therapy, stunned, bucket of ice water, first on the scene, Second, sensitive to your needs, speaks highly of him, deserve someone who respects you, looks after you",
 "bucket of ice water 的冰水比喻把震惊写成体感冲击，first/Second 的纠正则把关切落回现场顺序；deserve someone 的肯定句随即把 Fern 的关怀写成带标准的祝福。",
 "Fern 的 therapy 提议是全章最反常的一击。她从不信 therapy 的人亲口推荐，Allie 的震惊本身就是关系变化的证据。"),
("Gossip. Lies. Every detail.",
 "Get people to talk.”",
 "Fern 补一句破案无论什么都要 listen to everyone says、gossip lies every detail，telephone game 的传话比喻被她自己点破，引用 Hercule Poirot’s Christmas 名言：人类多交谈就不可避免说真话，最佳调查是 get people to talk。",
 "Gossip, Lies, every detail, game of telephone, converses much, avoid the truth, get people to talk",
 "telephone game 的传话比喻随即把侦查方法说透：听话要打折、观察要主动。",
 "Poirot 的这句名言是本章的方法论。后面 Tegan 上网查 Ozzie 与 Xenia，正是 get people to talk 的变体：查他们的公开话语。"),
("I was wondering if we could have a date soon.”",
 "solved the crime,”",
 "Zach 无 preamble 来电问能否 soon date，Allie 说 I’d love it；他提 week from today、说 by then 已 solved crime。",
 "date soon, week from today, solved the crime",
 "solved the crime 的承诺把一周后的约会写成破案的截止线，Allie 的答应随即有了倒计时的重量。",
 "约会定在一周后。这条时间线给破案加了倒计时：Zach 说届时已解决，Allie 的期待成了隐形的压力。"),
("He teasingly referred to me as Sherlock.”",
 "like a dog with a bone when it comes to sussing out the truth.”",
 "PLACEHOLDER_TEGAN", "x", "x", "x"),
]
blocks[11]=("She’ll grow out of her short temper, although …” She didn’t finish her thought.",
 "sussing out the truth.”",
 "PLACEHOLDER_TEGAN2", "x", "x", "x")
blocks[11]=("Tegan stamped her feet. “Sheesh, it’s cold out here.”",
 "decided to intrude.”",
 "近十一时 Tegan stamp feet 说 cold，skirt past Allie 对 cat smooching、shrugged off polar-worthy parka，穿 ugly Christmas sweater；她说知道 Allie 不打算 inn 留宿、自己 antsy、见灯亮决定 intrude；Allie 关 Plexiglas door 让她 tie hair wash hands。",
 "stamped her feet, skirted past me, ugly Christmas sweater, antsy, decided to intrude",
 "antsy 与 intrude 把 Tegan 的到访写成焦虑驱动的闯入，Plexiglas 门的关闭随即把厨房变成只许查网不许乱碰的禁区。",
 "Tegan 的深夜到来是本章后半的开关。她带着 demanded answers 进厨房，后面的查网都从这扇 Plexiglas 门后开始。")
blocks.append(("Tegan perused the document again and glanced over her shoulder at me.",
 "point the finger at Freddy.",
 "Tegan 说 Ozzie 对 uncle 是 toady、恨 cousin、可能 steal book point finger at Freddy。",
 "perused the document again, toady, despises his cousin, point the finger at Freddy",
 "toady 与 despises 两词把 Ozzie 的动机写成讨好加憎恨；point the finger 的指控动作把他的指向写成明确的嫁祸。",
 "Ozzie 的列先记：toady 叔叔、despises 表弟。后面他网站的自夸与无 testimonials 会回到这条线。"))
blocks.append(("based on this photograph, he’s not the guy I’d trust to insure me.",
 "meaning he might be a killer.”",
 "Tegan 说 based on photograph 不会让他给自己保险：hooded slits for eyes、slicked-back hair、receding hairline，像 naked mole-rat、slimy is as slimy does；Allie 说 clientele 可能不在乎 appearance，Tegan 找 testimonials 一个没有，Allie 说 references mean everything，Tegan 应 maybe none are good、ergo he's a weasel、meaning he might be a killer。",
 "based on this photograph, hooded slits for eyes, slicked-back hair, receding hairline, naked mole-rat, slimy is as slimy does, testimonials, references mean everything, weasel, killer",
 "naked mole-rat 的照片互文把 Ozzie 的网站写成推销与嫌恶的同框；testimonials 的缺席随即被 Allie 的 references 原则放大，缺席本身成为证据。",
 "Ozzie 网站的无 testimonials 先记。它是本章唯一一张缺席证据，后面核实他的 liquor store 行踪时可作对照。"))
blocks.append(("Stop.” I gently tapped her arm.",
 "hiding in plain sight.”",
 "Tegan 猜 attic 是她藏 certain novella 的地方，想打电话 ask collectible，被 Allie 制止 voice trail，改 screenshot cart zoom 查 novella 是否 hiding in plain sight。",
 "voice trail, screenshot, hiding in plain sight",
 "voice trail 的克制把电话行动降级为截图行动，hiding in plain sight 的猜测等待截图验证。",
 "Xenia 的 attic 猜想等待截图验证。她的 shop 空间越大，藏书的可能性越多，后面核实要回到这张截图。"))
blocks.append(("There’s a link to Yelp reviews.” She pressed it",
 "well liked.”",
 "Tegan 点开 Yelp 链接仔细查看上面的评论，显示他合法且受欢迎。",
 "link to Yelp reviews, legit, well liked",
 "legit 与 well liked 的好评把 Yale 的口碑写成可查的分数，好评掩不住他对 Freddy 的积怨。",
 "Yale 的 well liked 先记，后面盘问他时要拆他的口碑与积怨。"))
blocks.pop(2)
blocks=[b for b in blocks if b[2]!="x"]
out=[]
out.append("---\n状态: 未读\nmodified: \"2026-12-12\"\n---\n\n# 15. Chapter 15\n\n## 本章导航\n")
out.append("- **一句话概括**：Allie 离开 party 后重估 Scroggie 的财务嫌疑，Fern 从 Nepal 来电与她促膝长谈：承认与 Evelyn 友情的错、推荐 therapy 与 Poirot 的观察法；Zach 电话约一周后 barbecue，Tegan 深夜闯进厨房一起上网查 Ozzie、Xenia 与 Yale，Allie 的 dog with a bone 执拗获评。")
out.append("- **情感弧线位置**：从 party 的余波进入深夜的母女长谈，情绪由推理的兴奋转入亲情的松动，最后在与 Tegan 的查网热闹中收束。")
out.append("- **线索结构**：Scroggie 的保单财务线、Fern 的 Poirot 方法论、Tegan 网络查证三线并行，嫌疑表框架持续扩充。")
out.append("- **人物弧线**：Fern 从 stern taskmaster 翻成会认错的母亲，Allie 的父母图景重画；Tegan 的 intrude 与查网显示她是 Allie 的第二双眼。")
out.append("- **叙事手法**：回家路上的独白开场，电话长谈为情感核心，深夜厨房查网收束推理。\n\n## 精读\n")
for idx,(s,e,cn,kw,why,reader) in enumerate(blocks,1):
    q=ex(s,e); print(idx,len(q.split()))
    for k in [x.strip() for x in kw.split(",")]:
        if k.lower() not in q.lower(): print("  KW-MISS",idx,k)
    out.append(f"> **原句 {idx}:** \"{q}\"")
    out.append(f"**中文理解**：{cn}"); out.append(f"**关键词**：{kw}"); out.append(f"**为什么这样写**：{why}"); out.append(f"**读者视角提示**：{reader}\n")
vocab=[
("⭐⭐⭐ 高级",[("theories","推测，理论",{"s":"I didn’t come up with any new theories.","e":"any new theories."}),("endearing","令人喜爱的",{"s":"Cookie was the one endearing phrase my parents had ever given me.","e":"phrase my parents had ever given me."}),("nonessential","非必需的",{"s":"demanded I fill my head with nonessential facts.","e":"with nonessential facts."}),("flibbertigibbet","轻浮的人",{"s":"I was a flibbertigibbet.”","e":"a flibbertigibbet.”"}),("taskmaster","严厉的督导",{"s":"I’d considered my mother a stern taskmaster.","e":"a stern taskmaster."}),("solved","已解决",{"s":"I will have solved the crime,” he added","e":"solved the crime"})]),
("⭐⭐ 进阶",[("roiling","翻卷的",{"s":"my mind was roiling with disparate thoughts:","e":"with disparate thoughts:"}),("fixated","执着的",{"s":"he was known to be fixated with money.","e":"with money."}),("mended","修复的",{"s":"might be on the mend.","e":"on the mend."}),("stunned","震惊的",{"s":"I couldn’t have been more stunned had she hurled a bucket of ice water at me.","e":"bucket of ice water at me."}),("antsy","焦虑不安的",{"s":"I got antsy. I saw the lights on and decided to intrude.”","e":"decided to intrude.”"}),("sentary_placeholder","x",{"s":"x","e":"x"})]),
("⭐ 常用",[("date","约会",{"s":"if we could have a date soon.”","e":"a date soon.”"}),("barbecue","烧烤",{"s":"I was thinking a barbecue at my place.”","e":"at my place.”"}),("hike","远足",{"s":"A hike sounds perfect.”","e":"sounds perfect.”"}),("insider","placeholder",{"s":"x","e":"x"}),("truth","真相",{"s":"it is impossible for him to avoid the truth.’","e":"avoid the truth"}),("talk","谈话",{"s":"Get people to talk.”","e":"people to talk.”"})]),
]
vocab[1][1][5]=("sentry","哨兵",{"s":"eyes open like a sentry at attention.","e":"a sentry at attention."})
vocab[2][1][3]=("gossip","闲话",{"s":"Gossip. Lies. Every detail.","e":"Every detail."})
parts=["\n".join(out).rstrip(),"","\n## 本章词汇"]
for tier,rows in vocab:
    parts.append(f"\n### {tier}\n\n| 词/短语 | 释义 | 例句 |"); parts.append("|---|---|---|")
    for w,d,e in rows:
        if isinstance(e,dict): ee=ex(e["s"],e["e"])
        else: ee=e; assert ee in flat,(w,ee)
        parts.append(f"| {w} | {d} | {ee} |")
parts.append("\n## 一句话总结\nAllie 在回家路上重估 Scroggie 的保单财务线，Fern 从 Nepal 来电认错并传授 Poirot 的观察法，Zach 约一周后 barbecue；深夜 Tegan 闯进厨房一起查网，Ozzie 的无 testimonials 与 Yale 的 Yelp 好评形成对照。")
(book/"ch16 chapter 15.md").write_text("\n".join(parts))
print("written",len(blocks))
