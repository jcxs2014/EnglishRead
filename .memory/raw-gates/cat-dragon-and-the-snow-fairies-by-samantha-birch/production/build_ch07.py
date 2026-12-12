import re
base="notes/books/novels/cat-dragon-and-the-snow-fairies-by-samantha-birch"
paras=[p.strip().replace("\n"," ") for p in open(f"{base}/text/ch07_chapter_6.txt",encoding="utf-8").read().split("\n\n") if p.strip()]
def P(i): return paras[i]
def until(i, end):
    s=P(i); j=s.find(end)
    assert j>=0, (i,end)
    return s[:j+len(end)]
def frm(i,start):
    s=P(i); j=s.find(start); assert j>=0; return s[j:]

blocks=[]
blocks.append((until(3,"board with them.’"),"议会要求必须有常住者书面负责雪精灵鸟，否则不让登船。","requires、resident、written responsibility、board with them","开篇就把障碍写成一道文书手续，而不是一场打斗。requires 与 written responsibility 把责任落到纸面：不是“有人愿意养”就够，而是要有人在 Sorcellia 负法律账。读者由此知道，这趟旅程的第一步卡在资格，不在勇气。","先记住“书面负责”四个字；后面许多麻烦都和“谁签字、谁担保”有关。"))
blocks.append((P(6),"Lán 说庇护所此刻都忙着准备 faunaura 回归，雪精灵鸟不会被多看一眼。","busy preparing、return of their faunaura、second thought","Lán 一句话否掉最顺理成章的方案：最专业的机构此刻最忙。prepare 与 return 把庇护所写成在迎接一年一度的归来，鸟群在这里只是小事。作者借这句告诉读者：善意机构也有季节，时机不对等于没有。","留意“现在不是时候”这条逻辑；这本书里很多事都卡在季节上。"))
blocks.append((until(7,"it’s a win-win.’"),"Lán 提出最好找非魔法者：这类人在 Sorcellia 要为动物健康安全年年交报告，动物状态不好还须证明已尽力，否则雇主可能丢执照，多收几只鸟正好双赢。","non-magical、annual reports、lose their licence、win-win","这一段是全章的解题思路，作者把它写成一串制度细节：年报、健康安全、尽力补救、执照。win-win 轻描淡写地把公益和自利放进同一句，读者会觉得这不是求人收养，而是一笔互利交易。正因为条件具体，后面找到教授才显得可信。","记住 licence 这条线；它说明在这个世界里，照顾动物也是一份要考核的工作。"))
blocks.append((P(14),"拒绝信不断进来；施法订单跌到最低；流言说入室案由外来鸟造成、由她放出，她正带着鸟群灰溜溜离开。","Refusals streamed in、all-time low、disgrace","三组坏消息叠在一起：信拒了、生意黄了、名声坏了。作者用 streamed in 写拒绝的速度，用 all-time low 写生计，用 disgrace 写体面，三句把她推到墙角。她 holed up 在图书馆查双尾，正是在这种压力下找解释。","留意流言的版本：它把地震、守护龙和她本人绑成了一件事。"))
blocks.append((until(15,"can’t stay here. I have toI") if False else P(15),"躲进图书馆角落，翻一切稍相关之书找双尾解释，却一直推着“为什么要这样折磨自己”这个念头。","holed up、scour、twin tails、nagging question","holed up 是躲藏的姿势，scour 是翻查的动作，两个动词把她困在书堆里。作者不写她找到答案，只写她心里那个挥之不去的问题：明知难受为何还要查。下一句紧跟的 “I have to. I can’t stay here.” 是全章的动力句。","这句内心话要连着上一章的“离开”一起读；她走不是任性，是走投无路。"))
blocks.append((P(22),"Shikha 熬蘑菇汤，说本来该用 Sorcellian leafhopper 汤，那是鸟的最爱，可这个时节弄不到。","mushroom soup、leafhopper soup、favourites","厨房场面把“喂鸟”写成了大事：Shikha 一边搅锅一边抱怨食材不对。leafhopper soup 这个词组把鸟食写得既具体又荒诞，读者先笑，再明白她不是在乱炖，而是在按鸟的口味做饭。","记住 leafhopper 是雪精灵鸟的最爱；这句是后面信里“教授招鸟”的一半理由。"))
blocks.append((until(25,"now won’t he?’"),"Shikha 说 Aloysia 要是懂喂鸟，鸟就不会随地拉绿色小粒，船上飞一飞说不定伤人眼；而 Takanashi 教授的好意听了这话怕是要三思。","pooping、grassy little nuggets、take somebody’s eye out、think twice","这段笑闹里藏着一封信的悬念：她先把鸟的毛病全抖出来，再点名教授。作者让粗话和“尊敬的教授”并排，喜感正来自这种不合时宜。读者也会被这句吊住：教授究竟收不收，下一段才揭晓。","留意 “think twice” 的玩笑；它把一封正式邀请信写成了怕被鸟粪坏事的玩笑。"))
blocks.append((" ".join([P(29),P(30),P(31),P(32)]),"教授来信：雪精灵鸟正适合加入自然保护区（本地鸟群近月减少）；他 31 日静候，并将在 Sinemagia 期间回乡探亲；落款 Haruki Takanashi，Sage City Nature Reserve。","perfect addition、nature reserve、by the 31st、Sinemagia season","信只有几行，却把去路说死：缺鸟的保护区、明确的日期、即将离城的季节。三句安排得像一份录用通知，读者先为她松一口气，再意识到时间被卡得很紧——31 日之前不到，人就走了。","日期是硬的。出发和赶船的焦虑，都从这句“31st”开始。"))
blocks.append((until(39,"attached paper tags to their legs."),"赶船时港务女主人逼她把鸟一只只取出笼子、逐条亲手绑纸签，又含笑看着她和 Hollis 好不容易塞回去。","miss the boat、harbourmistress、paper tags to their legs、smugly","作者把“赶时间”写成重复的折腾：取出、按住、绑签、再塞回去。smugly 这个词点出女主人享受的是看她出丑，而不是办手续。读者跟着那串 “What was wrong was…” 的排比一起急，烦躁感便有了来源。","这段的急不是赶路，是被为难；下一段船的出现才把节奏拉回来。"))
blocks.append((P(47),"船帆由星光织成，午夜蓝黑洒银斑，共六面，像折扇一样展开成鳍形。","starlight、midnight blue-black、concertina、fin","这是进 Sorcellia 前的第一眼奇观，作者先写材质（星光），再写颜色，最后写形状。六面船帆像鳍一样扇开，船因此不像船，更像一条会飞的东西。读者在这里和她一起被镇住，前面赶船的狼狈暂时被盖过去。","记住六面帆这个数字；这艘船的造型后面还会出现。"))
blocks.append((until(49,"dragging it into the dock."),"双鹤船头两侧，两条活物在水里蜿蜒，把大船拖进码头；它们被魔法缚在船上。","Flanking the cranes、living, breathing、sinuously、tethered by magic","两条海龙是船的一部分，也是船的动力。tethered by magic 说明它们不是自由游来的，而是被魔法拴着拉船，这个细节把船的“活”写得合乎规矩。作者先写它们拖船，再点名海龙，读者是跟着她的眼睛慢慢认出来的。","先别记名字，先看动作：拖船这件事本身就说明 Sorcellia 的生物多不普通。"))
blocks.append((until(57,"Found only in Sorcellia.’"),"Shikha 笑说它们是 Eastern White Hydrakes、又名 oyster dragons，无翅、绿褶如珍珠母，只在 Sorcellia 有。","Eastern White Hydrakes、oyster dragons、wingless、mother-of-pearl","名字一出，前面那两条拖船的活物就有了来历。oyster dragons 这个俗名很贴切：无翅、闪着珍珠光，像把牡蛎壳长在了身上。作者借 Shikha 之口补上“只在 Sorcellia”，把这艘船和目的地牢牢绑在一起。","俗名比学名更好记；下一章若再出现海龙，先在脑子里把珍珠光对上。"))
blocks.append((until(65,"slurped the doorframe, oddly silently."),"烟色动物先探出食蚁兽长嘴、长舌无声舔门框，挤进来的是象耳、河狸蹼足与卷尾猕猴尾的拼凑体，像反射一样半透明。","smoke-coloured、aardvark、slurped、insubstantial","这是她在船上见到的第一只 faunaura，作者先写它怎么穿门，再写它由什么部件拼成。像水面倒影一样没有实体，却有木烟、麝香和泪水的咸味，细节把“幻影”写得既怪又真。读者会先被它的拼凑感逗住，再被它消失的速度惊到。","记住它的气味；这只动物靠味道而不是靠外形被记住。"))
blocks.append((until(68,"created them to eat nightmares."),"Shikha 澄清它们不吃梦；Sorcellia 的孩子造它们，是为了吃掉噩梦。","harmless、don’t actually feed on dreams、eat nightmares","这句把 faunaura 的设定落到实处：不是天上掉下来的怪兽，而是孩子们为了不做噩梦造出来的帮手。harmless 一词安抚了前面穿门那一幕的惊悚感，也让读者明白这类生物的善意。作者在这里第一次让“需求造生物”有了具体的脸。","回头看序章那头蓝毛鹿：它也是这样被需要造出来的，只是那次的故事更久远。"))
blocks.append((P(94),"她的背包从椅子上跳起、落地、再弹，落在地上还扭动伸展。","leapt off the chair、hit the floor、bounced、wriggling and stretching","章末用一个会动的背包收束：里面装着二十三只鸟，它当然想出来。作者把危险写成滑稽的弹跳，读者刚松口气又被提醒：船舱里带着一群不该放出来的鸟。下一章的麻烦，就藏在这只包里。","最后一行是钩子；鸟飞不飞、谁能管住它们，下一章马上要回答。"))

head="""---
状态: 未读
modified: "2026-12-12"
---

# 07. Chapter 6

## 本章导航
- **一句话概括**：登船当天，Sorcellian Council 要求须有常住者书面负责雪精灵鸟，庇护所又在忙 faunaura，于是一行人四处写信求人；Shikha 在厨房熬汤时收到 Sage City 教授 Takanashi 的信答应收鸟（31 日前到），他们赶着登上由星光帆与海龙拖曳的大船，船舱里还遇见会穿墙吃噩梦的 phanteater，背包里的二十三只鸟开始在房里乱跳。
- **情感弧线位置**：出发前的最后一道关。拒绝、流言、赶船为难之后终于上船，情绪从被卡住转到被奇观接住，最后又被包里的鸟搅回紧张。
- **Tropes 兑现/反转**：兑现「启程关卡」「船上奇遇」「第一只 faunaura」；反转「收养机构无所不能」——庇护所也有忙不过来的时候；反转「船只是交通工具」——它本身就是一船活物。
- **人物弧线**：Aloysia 从躲在图书馆查双尾，到接下带鸟远行、赶时间上船；Shikha 从熬汤惹祸变成找到收养人的人。
- **叙事手法**：文书关卡（信与签）与视觉奇观（星帆、海龙、phanteater）交替；以厨房闹剧揭晓关键信件，再用赶船排比压缩时间。

## 精读

"""
parts=[head]
for idx,(q,zh,kw,why,tip) in enumerate(blocks,1):
    wc=len(q.split())
    print(idx,wc)
    parts.append(f"""> **原句 {idx}:** "{q}"

**中文理解**：{zh}
**关键词**：{kw}
**为什么这样写**：{why}
**读者视角提示**：{tip}

""")
vocab="""## 本章词汇

### ⭐⭐⭐ 高级

| 词/短语 | 释义 | 例句 |
|---|---|---|
| resident | 常住的；居住者 | ‘The Sorcellian Council requires that you have someone resident in the country to take written responsibility for the snow fairies,’ Ivy explained. |
| sanctuaries | 庇护所 | ‘What about one of the sanctuaries?’ Aloysia suggested. |
| licence | 执照；许可证 | Anyone whose animals seem to be struggling has to be shown to be making every effort to redress the situation, or their employer could lose their licence. |
| disgrace | 耻辱；失体面 | She was leaving in disgrace and taking the flock with her. |
| scour | 彻底搜查；翻遍 | Here she continued to scour every book with an even faintly relevant title for any hint at an explanation for her cat dragon’s twin tails. |

### ⭐⭐ 进阶

| 词/短语 | 释义 | 例句 |
|---|---|---|
| holed | 躲藏；窝着 | Aloysia holed up in a corner of the library. |
| smugly | 自鸣得意地 | And then she’d looked at Aloysia smugly as she struggled to keep each of them still while the woman painstakingly hand-wrote and attached paper tags to their legs. |
| starlight | 星光 | The ship’s sails were made of starlight: midnight blue-black scattered with flecks of silver. |
| tethered | 被拴住；被系着 | They must have been tethered by magic to the great ship, since their efforts were dragging it into the dock. |
| oyster | 牡蛎 | ‘Also known as “oyster dragons”.’ |

### ⭐ 常用

| 词/短语 | 释义 | 例句 |
|---|---|---|
| soup | 汤 | ‘It’s just a little mushroom soup! |
| cages | 笼子 | What was wrong was that the harbourmistress had made her take the snow fairies out of their pack. And out of their cages. |
| nightmares | 噩梦 | The children of Sorcellia created them to eat nightmares. |
| tongue | 舌头 | It must have found a tiny insect that Aloysia couldn’t see, because its long, thin tongue emerged and slurped the doorframe, oddly silently. |

## 一句话总结
被 Council 的书面负责、庇护所的忙碌和一连串拒绝卡住之后，Shikha 在厨房收到 Takanashi 教授的收养信，一行人赶着登上星光帆、海龙拖曳的大船，船舱里第一次遇见穿墙吃噩梦的 faunaura，而怀里二十三只鸟的背包已经开始在房里乱跳。
"""
parts.append(vocab)
open(f"{base}/ch07 chapter 6.md","w",encoding="utf-8").write("".join(parts))
print("done", len(blocks))
