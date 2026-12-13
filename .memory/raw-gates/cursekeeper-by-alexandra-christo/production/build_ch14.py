from pathlib import Path
base = Path("notes/books/novels/cursekeeper-by-alexandra-christo")
t = (base / "text/ch14_chapter_13_thalia.txt").read_text(encoding="utf-8")
flat = " ".join(t.split())
ls = t.splitlines()
def L(*ns):
    return " ".join(ls[n-1].strip() for n in ns)
first248 = ls[247].strip().split("Everyone will be distracted")[0].strip()
seg53 = ls[52].strip()
b3 = " ".join([ls[46].strip(), ls[49].strip(), seg53.split(". ")[0]+".", seg53.split(". ")[1]+"."])
b6 = " ".join([ls[217].strip(), ls[220].strip()])
b7 = " ".join([ls[241].strip(), ls[244].strip(), ls[246].strip(), first248])
b11 = " ".join([ls[374].strip(), ls[377].strip().split(". ")[0]+".", ls[377].strip().split(". ")[1], ls[380].strip().split(". ")[0]+".", "“But for the masquerade, it’s yours."])
blocks = [L(13,16,19,22,25,28,31), L(35,38,41), b3, L(98,101,104,107,110), L(212), b6, b7, L(263,266,269,272), L(324,327,330,333), L(369,372), b11]
blocks = [" ".join(b.split()) for b in blocks]
for i, b in enumerate(blocks, 1):
    assert b in flat, f"B{i} not in text"
    assert 30 <= len(b.split()) <= 70, (i, len(b.split()))
print("blocks ok", [len(b.split()) for b in blocks])
subs = [
 ("梦里 Evren 的吊坠先落在倒下的人群之间，她喊着他的名字看见他伸出手却被阴影包住；她拼命奔跑每一步都把他推得更远，他喊请她停下，阴影涌上来，她伸手也抓不住，最终阴影把哥哥整个吞没。",
  "crashes to the floor、slumped bodies、outstretched、encased in shadow、swallow my brother whole",
  "开头不写她如何入梦，直接把吊坠坠地与喊名放在最前面，追赶换了跑、冲刺、伸手三个动作却都没有结果，不变二字落实无效；涌上来与吞没一动一收，把阻碍从围拢写成吞没。",
  "先把这段当作无法成功的营救来记：她跑得越急、距离越远；醒来时这份无力感还没有散，后面有人出现时她会先当成入侵来对付。"),
 ("她猛地从床上弹起，汗水舔过身下的床单；她没有一夜不梦见 Evren 的脸，她确信他还活着，却又觉得他像纠缠着她不放；有人提醒她在睡梦中尖叫。",
  "jerked upward、sweat licking the bedsheets、single night without、He was alive、haunting me",
  "猛地弹起与汗水舔过床单先写身体被惊醒的过程，才给出每晚做梦的背景；一夜不见梦把频率钉到最高，还活着与纠缠着我同句并置，让确信与困扰同时成立；尖叫一句让在场的人最后才露面。",
  "把还活着当作她的主观确信来读，不要当作本章已经证实的事实；本章没有给出 Evren 的下落，这句只说明她每晚都在梦里见到他。"),
 ("Soren 靠在门框边，清晨阳光像伤疤一样切过他心脏的位置，黑色高领长袍挡住大半光线；看见他的瞬间她皮肤上一阵战栗漫过，因为他在这里亲眼看到她气喘吁吁、还沉浸在噩梦里的样子。",
  "leaned against the doorway、cut across his heart like a scar、endless black、cascaded over my skin、drenched in nightmare",
  "阳光像伤疤一样切过心脏的比喻把晨光写成裂口，黑袍与伤疤形成明暗对照；漫过与浸透两个动词都带液体感，身体反应被写成被水漫过的过程；他站着看、她被看的姿势先于对话建立。",
  "先把伤疤与黑衣记成他身上的两层标记：一层是切过心脏的光，一层是遮光的黑袍；后面他开口时，读者已经知道这场对峙的身体差距。"),
 ("Soren 说她经常这样摸脖子，她问指什么，他说摸脖子这个动作；她这才意识到自己无意识地在碰吊坠曾经所在的位置，回答说是习惯，并说袭击那晚丢了一条项链。",
  "Reach for your neck、absentmindedly touching、locket used to be、Habit、lost a necklace the night of the attack",
  "摸脖子的动作被对方先点出来，她的无意识在场后才被说破，习惯一词把思念压成日常动作；把吊坠缺失的时间钉在袭击那晚，缺失何时发生比缺失本身先被说清。",
  "把摸脖子听成她身体上的缺席标记：吊坠不在了，手还留在原处；后面谈到花楸树皮时，读者会明白这条项链同时是护身物。"),
 ("他的触碰滑过她的身体，最终找到她长袍腰带的系结，手指慢慢解开这个结，每一秒像永恒一样漫长，他分开布料时近距离端详着她过于单薄的睡裙料子，她咬住嘴唇，期待像火一样在她体内点燃。",
  "touch danced over me、sash of my robe、untangling the knot、all-too-thin material、anticipation lit a fire",
  "滑过与慢慢解开两种速度并置，温柔的滑过与刻意的拖延同时存在；每一秒像永恒一样把等待拉长，咬嘴唇与点火两个身体细节代替直白说法；最终一词让找结的过程显得不可避免。",
  "读这一段时先分清她身体的反应与她的判断：前者是战栗和火，后者将在下一块用问句出现；不要把这一块的靠近直接读成她已经接受他。"),
 ("她问自己与一个 Fallen 发生关系会怎么样——让一个 Fae 把她整个吞掉，希望这样做能把世界纠正过来，或者把世界颠倒到她根本不在乎的程度；最终她说自己知道不能这样做。",
  "sex with a Fallen、devour me whole、right the world、upside down、I knew better",
  "两个问句连着出现，整个吞掉与前面阴影吞没哥哥的写法呼应，代价被写成被吞掉；颠倒接着纠正世界，两种方向都是幻想里的出路，最后知道不能这样三个词把幻想收住，收得比前面的长问句短得多。",
  "先把问句听成她在给自己列选项：救世、沉沦、不在乎，三种结果都被她自己否掉；后面她拒绝靠近时，读者要记得这不是没有感觉，而是已经算过账。"),
 ("她说国王今晚为 Spring Equinox 办假面舞会，三个统治者都会出席；Soren 偏头回了一句好吧；她说这是审问被抓恶魔的好机会，看它是否与 Fae Courts 有关。",
  "masked ball、Spring Equinox tonight、All three rulers、perfect opportunity、question the demon he’s captured",
  "今晚与三位统治者同句出现，时间与场合先钉住；他两字回答与她整句计划形成长短差，漫不经心与认真筹划在同一块对照；审问与查清两个动词把目的从身体接触改成问话与查证。",
  "先把今晚听成倒计时：舞会不是背景，而是她选定的行动窗口；后面赴约都发生在今晚同一天里，读者不需要再等第二天。"),
 ("她问他有没有一套不喊着我是 Fallen 的衣服，并承认自己很享受他一脸困惑的样子；他反问她要他闯宫殿，还问是不是要他陪她一起去，她以微笑回应说其实是请他做她的舞伴。",
  "scream Capture me、bemused look、break into a palace、little Goddess、be my date",
  "喊叫的动词写衣服，把伪装问题写成会招祸的外观；困惑的表情让主动权换手，她享受他的困惑；最后一句把闯宫殿的行动邀请改成约会式邀请，语气在行动与玩笑之间滑动。",
  "把舞伴的邀请听成她的试探：他接不接受决定接下来怎么做装；后面他换好衣服出现时，读者就知道邀请被接受了。"),
 ("她停住脚步无辜地眨眼，问这件旧衣服怎么了；他说这身打扮本身就是武器，她纠正说这是伪装，问他有没有自己的那件；他举起一张面具，不同于袭击 Library 时戴的那张，面具白如落雪，遮住除了嘴唇以外的整张脸。",
  "batted my eyes innocently、A weapon in itself、A disguise、different from the one he’d worn、white as snowfall",
  "眨眼装无辜的动作让武器与伪装的争论带上玩笑；武器与伪装只隔一个纠正，把同一套衣服的两种用途并排；面具的遮盖范围写到除嘴唇以外，保留说话的部分，去掉身份识别的部分。",
  "把面具的遮法听成行动规则：脸可以藏，嘴要留着说话；进了宫殿之后他还要开口帮忙审问，这张面具的留白就是为那一步准备的。"),
 ("她身上已经绑满针对每一种恶魔的刀刃；Soren 翻过她的手，两条绳索交汇处固定着一枚小木币，压在她的脉搏上，币面刻着枝叶舒展的树，叶子像小星星，根须像海浪；这是一棵 Rowan Tree。",
  "blades secured all over my body、corded ends met、small wooden coin、pressed against my pulse、leaves tiny stars",
  "刀刃一句先交代她原有的装备，再展示这件新东西的佩戴位置，重点从武器数量转到贴脉搏的位置；刻一词把树刻在币面而非画在纸上；脉搏、叶子、根须三样东西在同一块里出现，护身与身体被写在同一个接触点上。",
  "先把这枚币听成贴身佩戴的护身物：位置比材质更重要；等他解释来历时，读者要看它为什么贴在脉搏上。"),
 ("他解释这枚硬币生自花楸树皮；她知道花楸树皮能阻止精灵的魅惑，自从丢了吊坠之后她一直觉得自己失去了那份保护；他坚持今晚之后要收回它，但今晚的假面舞会期间它归她使用。",
  "born from its bark、Rowan Tree bark、stop a Fae’s bewitchments、felt naked without my locket、I want it back after tonight",
  "生自一词把硬币与树皮连成同一来源；觉得赤裸着身体一样把失去吊坠后的无保护写成身体状态，而不只是心里的不安；今晚之后收回与今晚是你的同框，归还的要求与今晚的使用权在相邻两句里同时成立。",
  "先把今晚听成这件护身物的使用期限：她得到的是今晚的保护，并非长久的馈赠；面具、衣服与这枚币一起构成她进宫的装备。"),
]
vocab3 = [
 ("haunting", "梦魇般萦绕不散的；纠缠的", "He was alive, I knew it, and yet he was also haunting me."),
 ("scrutiny", "仔细审视；盘问般的目光", "Heart thumping under the scrutiny of his gaze, I rose from the bed."),
 ("sentimentality", "多愁善感；念旧之情", "Sentimentality like that has a certain cadence."),
 ("mischievous", "淘气的；带恶意的", "“If you’re sincere, I’d be happy to oblige,” he said, eyes darting briefly to my bed with a mischievous glint in his eye."),
 ("bewitchments", "魅惑；迷惑术", "I knew well the power of Rowan Tree bark and its ability to stop a Fae’s bewitchments."),
 ("unassuming", "不张扬的；朴素低调的", "The braided black-leather cord fit snugly against my skin, plain and unassuming."),
]
vocab2 = [
 ("outstretched", "伸出的", "I see him in the distance, his hand outstretched, encased in shadow."),
 ("cascaded", "如瀑般倾泻；接连漫过", "A shiver cascaded over my skin at the sight of him."),
 ("absentmindedly", "心不在焉地", "I hadn’t even realized I was absentmindedly touching the spot where my locket used to be."),
 ("impartial", "不偏不倚的；无动于衷的", "Soren’s impartial stare turned to a glower."),
 ("throttle", "掐住喉咙；扼杀", "Not to mention that I’d throttle the bastard myself for allowing you to be caught before you could help me."),
 ("collarbone", "锁骨", "Half of my curls were braided together at the crown, while the rest danced around my shoulders and over my exposed collarbone."),
]
vocab1 = [
 ("sprinting", "疾跑；冲刺", "I run, sprinting until I’m breathless, but every step I take jolts him farther away."),
 ("bedsheets", "床单", "I jerked upward, the sweat licking the bedsheets beneath me."),
 ("chambers", "房间；寝室", "“I don’t recall inviting you into my chambers,” I said roughly."),
 ("necklace", "项链", "“I lost a necklace the night of the attack.”"),
 ("opportunity", "机会", "It’s the perfect opportunity to question the demon he’s captured and find out if the Fae Courts are truly in league with its kind."),
]
for grp in (vocab3, vocab2, vocab1):
    for w, d, s in grp:
        assert " ".join(s.split()) in flat, s
nav = [
 ("一句话概括", "Thalia 从追赶 Evren 被阴影吞没的噩梦中惊醒，Soren 出现在房门口并点破她摸脖子寻找已丢失吊坠的习惯；她谈到今晚 Spring Equinox 的假面舞会，提出借舞会审问被囚恶魔、查它是否与 Fae Courts 有关，并请 Soren 做她的舞伴同行；后段对话里她以这身打扮自嘲为伪装，Soren 则举起一张遮住除嘴唇外整张脸的面具，并把一枚生自花楸树皮的木币借给她贴在脉搏上阻挡魅惑，今晚之后收回。Evren 去向本章未明示：本章只有梦境、她确信他还活着这句主观判断与纠缠着她的说法，未给出其下落或生死结论。"),
 ("情感弧线位置", "从梦中追赶无效的绝望起步，醒来时汗水与反复做梦的疲惫先写出来；Soren 出现后身体反应与言语交锋并行，他解开她腰带时期待升到顶点，又被她以知道不能这样收住；谈到舞会计划后节奏转入筹备，结尾落在借用护身物的条件上，紧张里带着交易感。"),
 ("Tropes 兑现/反转", "兑现噩梦开场与身体缺席标记：追赶失败、摸脖子找已丢失的吊坠；反转在行动邀请的字眼：请他陪她去的说法把闯宫殿改成约会式同行；护身物是今晚的借用而非馈赠，归还条件在同段交代。"),
 ("人物弧线", "Thalia 从梦里追赶无效，到醒来后被点破摸脖子的习惯，再到主动谈起舞会与审问计划，主动权逐步回到她手里。Soren 从门口站着看，到指出她的动作习惯，再到伸手解她的腰带被拒，最后借出木币并声明今晚之后收回。Evren 只在梦里与吊坠的缺席中出现，去向本章未明示。"),
 ("叙事手法", "梦境段用短句与重复的跑的动作推进追赶，醒来后句子变长、动作变细：摸脖子、解腰带、贴脉搏，身体细节代替心理说明；对话段以长短句交替制造攻防，最后用借用条件收束，把浪漫靠近收回到交易条款上。"),
]
summary = "Thalia 从追赶 Evren 被阴影吞没的噩梦中惊醒，Soren 在房门口点破她摸脖子寻找丢失吊坠的习惯；她谈及今晚 Spring Equinox 的假面舞会，计划借舞会审问被囚恶魔并查它是否与 Fae Courts 有关，请 Soren 做舞伴同行，并得到一枚生自花楸树皮、贴在脉搏上阻挡魅惑的木币，条件是今晚之后归还。Evren 去向本章未明示。"
out = []
out.append("---\n状态: 未读\nmodified: \"2026-12-13\"\n---\n")
out.append("# 13. Chapter 13: Thalia\n")
out.append("## 本章导航")
for k, v in nav:
    out.append(f"- **{k}**：{v}")
out.append("\n## 精读")
for i, (b, s) in enumerate(zip(blocks, subs), 1):
    out.append(f'> **原句 {i}:** "{b}"')
    out.append(f"**中文理解**：{s[0]}")
    out.append(f"**关键词**：{s[1]}")
    out.append(f"**为什么这样写**：{s[2]}")
    out.append(f"**读者视角提示**：{s[3]}")
def table(title, rows):
    out.append(f"### {title}")
    out.append("| 词/短语 | 释义 | 例句 |")
    out.append("|---|---|---|")
    for w, d, s in rows:
        out.append(f"| {w} | {d} | {s} |")
out.append("\n## 本章词汇")
table("⭐⭐⭐ 高级", vocab3)
table("⭐⭐ 进阶", vocab2)
table("⭐ 常用", vocab1)
out.append("\n## 一句话总结")
out.append(summary)
content = "\n".join(out) + "\n"
dest = base / "ch14 chapter 13 thalia.md"
dest.write_text(content, encoding="utf-8")
print(dest, dest.stat().st_size)
