import pathlib
p=pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch24.py")
lines=p.read_text().splitlines()
def setcn(prefix, new):
    for i,l in enumerate(lines):
        if prefix in l:
            lines[i]=' "'+new+'",'; print("OK",prefix[:30]); return
    print("MISS",prefix[:40])
setcn('Allie call suspect mind', 'Magda 说当然会猜、而且你尤其会猜，Allie 心中有没有嫌疑人；她说 Ozzie 从来不是社区里受人爱戴的人，给客户办的保单也从来不是最好的，他总是想抄近路省一美元；Allie 暗想他今天是否就是抄了这条近路才付出代价。')
setcn('synopsis brief，opening line', '节目单上的剧情简介很短，开头一句说 Dickens 这个词既指 Charles Dickens，也指老派说法里热闹非凡的一段时光；奇怪的是没有演员表，Allie 不禁猜这些演员是不是都想匿名演出。')
setcn('Evelyn resembled female version', 'Evelyn 站在右侧看着兴奋的观众，一只手撑着另一只手臂，另一只手的指节托着下巴，看起来像女版的思考者；她年轻时曾想当演员，但母亲和恋人一起旅行回来后，那种焦虑毁了她的舞台演出，她说自己总是哭；后来她转去做压力小得多的行政工作，反而找到了快乐；Allie 猜是不是因为缺乏创作的出口，才让她写出了这出戏。')
setcn('Rising above village square', '村庄广场上方升起两层楼梯分别伸向左右：左边是温暖舒适的家，里面有圣诞树和礼物；右边是挂满彩灯的屋顶，屋顶上两个扮成驯鹿的演员站在圣诞老人空荡荡的雪橇旁，一个穿红衣的男人——大概就是圣诞老人——弯腰趴在烟囱上，脸被遮住了；一个穿绿金色衣服的恶作剧精灵从屋顶蹦跳出场，手里抱着一根荒诞的巨型拐杖糖。')
setcn('chimney man cried Help', '烟囱里的男人喊救命，精灵窃笑着说哎呀哎呀，圣诞老人本人呀，有技术困难吗大个子；圣诞老人求他把自己弄出来，精灵说好好好我来并连拉了两下；终于把圣诞老人拉出来时，他滚下楼梯到了舒适的客厅里，观众哄堂大笑；站在一旁的 Evelyn 一动不动，嘴角却弯起笑意，脸上的如释重负很明显——这记滑稽摔倒成功了。')
setcn('elf tiptoed down stairs offered', '精灵踮着脚下楼，伸手拉圣诞老人站起来，圣诞老人拍掉裤子上的灰时 Allie 认出他就是 Quinlan O’Leary，心想他可真能应付特技；精灵指着圣诞老人身后说糟了，从圣诞树下面爬出来的小女孩发现了我们——我们有个窥视者，十二点钟方向。')
setcn('reindeer silently shrugged shoulders', '一只驯鹿默默耸肩，把蹄子向外转，表示不是我；另一只从口袋里掏出信封说我有封写给圣诞老人的信，这不是魔法吗，圣诞老人抱怨说不够好；首席精灵气喘吁吁地跑遍楼梯，抢过信封扔进烟囱，驯鹿喊它要烧了，精灵漫不经心地说尘归尘，我有票——会跳舞的糖李子魔法；四十五分钟闹剧后 Rudolph 用晚安吻救了场，演员们对表演 ecstatic 却精疲力竭。')
setcn('Vanna 已 left', 'Vanna 已经离开我们，正在和也来看戏的 Stevenson councilman 聊天；Allie 端着潘趣酒和 Tegan 站在饮料桌旁，正告诉她 Quinlan 演圣诞老人演得有多好，心边忽然有什么痒了一下；她脱口而出：楼梯！')
t="\n".join(lines)+"\n"
# block7 trim start
t=t.replace('("But we will. You, in particular.” She tapped the side of her nose.",','("Ozzie Crockett wasn’t a beloved member of the community.",')
t=t.replace('suspect in mind, ','')
# block9 kw split old-timey
t=t.replace('old-timey way of saying a heck of a time','old-timey way of saying, heck of a time')
# block14 trim start at other reindeer + cn clause adjustments
t=t.replace('("One reindeer silently shrugged its shoulders, hooves turned outward in a gesture of not me.",','("The other reindeer pulled an envelope from its pocket.",')
t=t.replace('一只驯鹿默默耸肩，把蹄子向外转，表示不是我；','')
t=t.replace('silently shrugged its shoulders, hooves turned outward, gesture of not me, ','')
t=t.replace('Dear Santa letter','Dear Santa')
p.write_text(t); print("done")
