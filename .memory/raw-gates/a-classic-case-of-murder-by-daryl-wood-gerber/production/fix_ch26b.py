import pathlib
p=pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch26.py")
t=p.read_text()
# remove two tuples by filtering after blocks definition: insert filter before out=[]
filt = "blocks=[b for b in blocks if not b[0].startswith((\"It’s the perfect size\", \"Yale and Kiki were in on\"))]\n"
if "blocks=[b for b in blocks if not b[0].startswith" not in t:
    t=t.replace("out=[]", filt+"out=[]",1)
# expand hurtled cn
lines=t.splitlines()
for i,l in enumerate(lines):
    if "Kiki dodged Tegan hurtled toward Allie" in l:
        lines[i]=' "Kiki 躲开 Tegan 向 Allie 冲来，Yale 也冲了上来；Helga 像扔飞盘一样把托盘掷向 Kiki，正中她胸口；Vanna 从 Pippa 手里抢过 brownies 托盘把点心倒在地板上，挥着托盘像棒球棒一样打中 Yale 的肚子；Yale 向 pedestal 倒去撞上 Kiki，两人一起坐倒在地。",'
        print("OK hurtled")
        break
t="\n".join(lines)+"\n"
# trim last block start
t=t.replace('("You were low on cash.",','("When Ozzie wheedled that tidbit out of him,')
t=t.replace('Allie 说 Yale 当时 low on cash，连 reputable jeweler 的 ring 都买不起，却 jovially 地告诉 J.J. 自己马上要来一笔钱；Ozzie 从 J.J. 那里 wheedled 出这条 tidbit 后，推断他偷了 novella，搜遍各处没找到仍约他见面并声称有 proof of your crime；','Ozzie 从 J.J. 那里 wheedled 出这条 tidbit 后，推断他偷了 novella，搜遍各处没找到仍约他见面并声称有 proof of your crime；')
# the cn line after setcn is Chinese version; handle both forms
t=t.replace('Allie 说 Yale 当时 low on cash，连 reputable jeweler 的 ring 都买不起，却 jovially 地告诉 J.J. 自己马上要来一笔钱；','')
t=t.replace('low on cash, afford a ring from a reputable jeweler, coming into some money soon, ','')
p.write_text(t); print("done")
