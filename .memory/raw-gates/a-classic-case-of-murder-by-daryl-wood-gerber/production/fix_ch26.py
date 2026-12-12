import pathlib
p=pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch26.py")
lines=p.read_text().splitlines()
def setcn(prefix,new):
    for i,l in enumerate(lines):
        if prefix in l:
            lines[i]=' "'+new+'",'; print("OK",prefix[:24]); return
    print("MISS",prefix[:40])
setcn('Kiki demanded What are you doing', 'Kiki 追问你们在做什么，Allie 说发现了 novella 就是你们藏在这里的那本；Kiki 反问你到底在说什么，眉毛抬得高高的；Allie 说你的头发丝在 novella 里，你和 Yale 是在 tandem 里合作的，Kiki 说你疯了；Yale 大喊 Kiki 向右移，冲上前把茶杯里的东西向 Allie 泼去，好在热液体落偏了。')
# block11 cn prefix may differ; find by 'popped out of Kiki' in cn? cn starts Kiki startled...
setcn('Kiki startled', 'Kiki 追问你们在做什么，Allie 说发现了 novella 就是你们藏在这里的那本；Kiki 反问你到底在说什么，眉毛抬得高高的；Allie 说你的头发丝在 novella 里，你和 Yale 是在 tandem 里合作的，Kiki 说你疯了；Yale 大喊 Kiki 向右移，冲上前把茶杯里的东西向 Allie 泼去，好在热液体落偏了。')
setcn('Allie 继续说 Gilbert entering', 'Allie 继续复盘：Gilbert 进来取一杯茶时 Kiki 到了，她看见 Yale 在做什么便立刻行动，抄起 Dickens 半身像把他砸了；Kiki 呜咽了一声；Allie 说 Yale 你拿走了 novella 并把它藏进 antique stool，Yale 没有反驳。')
setcn('Allie 说 Yale have had it in for Freddy', 'Allie 说 Yale 多年来一直对 Freddy 有积怨，因为他拒绝帮他写 law school scholarships 的 essays；她又想起另一个细节：Yale 曾说自己本该当 Internet tech 而不是 process server，薪水会更好，Yale 没有反驳；她问你是否 clandestinely 给警方发了 email，让他们再次聚焦 Freddy 复杂的财务状况，Yale 没有回答。')
setcn('Allie 说 You were low on cash', 'Allie 说 Yale 当时 low on cash，连 reputable jeweler 的 ring 都买不起，却 jovially 地告诉 J.J. 自己马上要来一笔钱；Ozzie 从 J.J. 那里 wheedled 出这条 tidbit 后，推断他偷了 novella，搜遍各处没找到仍约他见面并声称有 proof of your crime；Yale moaned；Allie 又看向 Kiki 问你有枪吗，她摇头但 rapid blinking 出卖了她；Allie 说你们其中一个刮掉了 serial number 并用那把枪杀了 Ozzie，到底是谁；Kiki slumped 到 sofa 上，Yale 精疲力竭地 nestled 在她身边，arm around her。')
p.write_text("\n".join(lines)+"\n"); print("done")
