import pathlib
p=pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch27.py")
lines=p.read_text().splitlines()
def setcn(prefix,new):
    for i,l in enumerate(lines):
        if prefix in l:
            lines[i]=' "'+new+'",'; print("OK",prefix[:24]); return
    print("MISS",prefix[:40])
setcn('Scroggie 引用 Ebenezer Scroggie himself would say', 'Scroggie 引用 Ebenezer 自己 would say 的台词：轻如羽毛、幸福如天使、快乐如学童、兴奋如醉汉，随即 full-throated 大笑说让 merriment 开始、信将展示出来，它分享着家族的 wonderful history，这是值得珍藏的一刻，你们尽管用吧；Allie 接上 A merry Christmas to everybody。')
setcn('Others making beeline', '其他人直冲进 dining room 去品尝 Helga 与 Pippa 准备的 magnificent feast，里面有 Vanna 获奖级的 roast goose、Brussels sprouts 和 cranberry sauce；Allie 把自己提供的 dozens cookies、one hundred individual figgy puddings 和 one hundred cranberry gingersnap tarts 摆进 living room，她在 ghost kitchen 花了整整一天才把这一切弄好，Darcy 是她忠实的陪伴。')
setcn('Tegan sipped punch', 'Tegan 抿了一口 punch 后说 Mmm 真美味，Mom 对 turnout 高兴极了，人们反复说明天就会打电话为自己或家人预订未来几个月的房间。')
setcn('One of ghosts swept up', '一个 ghost 以 ethereal 的方式向我们 swept up 过来，仿佛在冰面上滑行；Allie 判断他是 Ghost of Christmas Present，他穿着 white fur trim 的 green velvet robe，腰间系着 fake pinecones 与 ivy 做的 belt，头戴 holly wreath、手持 LED torch，带着 jovial Santa energy 微笑。')
setcn('Zach 请 Allie no more investigations', 'Zach 请 Allie 不要再做任何把她置于 harm 危险中的调查了；Allie 低声说她会尽力，但她不能保证什么也不会发生。')
t="\n".join(lines)+"\n"
t=t.replace('lion head cane','head cane')
filt='blocks=[b for b in blocks if not b[0].startswith("Well, count me in")]\n'
if 'blocks=[b for b in blocks if not b[0].startswith("Well,' not in t:
    t=t.replace("out=[]", filt+"out=[]",1)
p.write_text(t); print("done")
