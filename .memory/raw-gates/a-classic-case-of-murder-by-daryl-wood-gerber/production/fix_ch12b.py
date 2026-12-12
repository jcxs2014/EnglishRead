import pathlib
p = pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch12.py")
t = p.read_text()
reps = [
# home end + cn
('"I liked to be inspired."', '"state-of-the-art kitchen."'),
("；父母买下时已 furnished shabby chic 家具，她加了 rocking chair 并以玩笑挂上书语，她喜欢被 inspired。", "。"),
("shabby chic, rocking chair, as a lark, be inspired", "state-of-the-art kitchen"),
# councilman end + cn/kw
('"are winners,” I added."', '"There’s nothing to spill.”"'),
("Allie 备好咖啡问 Councilman Stevenson——Is he the boy who’s a man？Vanna stammer 后说没什么可 spill，Allie 说她 known 他、very handsome，Vanna 问真觉得吗，Allie 说 wavy hair 与 easy smile 是 winners。",
 "Allie 问 Councilman Stevenson 是否 boy who’s a man，Vanna stammer 后说没什么可 spill。"),
("boy who’s a man, first-name basis, spill, handsome, winners, wavy hair, easy smile, day trader", "boy who’s a man, first-name basis, spill"),
# hashtag end + cn/kw
('"with those columns you make.”"', '"dubbed the ringleader."'),
("；Vanna 指 counter 上的 laptop 说 create list of suspects、用你那些 columns。", "。"),
("suspect list, columns", "ringleader"),
# orders end extend (blocks[4] assignment end)
('"Jukebox Joint.”"', '"washed her hands.”"'),
# family rundown kw
("rundown, passed away", "passed away"),
# Yale start anchor
("She eyed the document on the computer screen.", "Yes. He works as a process server."),
]
for a,b in reps:
    if a not in t: print("MISS", a[:70])
    t = t.replace(a,b,1)
# home why/reader mention shabby/rocking/bookish - trim why sentence
t = t.replace("cabin 的昵称与 cul-de-sac 的尽头位置把家写成退隐角落，shabby chic 与 rocking chair 则显示这份退隐是布置过的生活；buy books 的墙语把她的书痴写在墙上。",
 "cabin 的昵称与 cul-de-sac 的尽头位置把家写成退隐角落，skylights 与 stone fireplace 则显示这份退隐是布置过的生活。")
# councilman why handsome/winners removal
t = t.replace("first-name basis 的推断链把 Parker 的名字变成关系证据，winners 的评价随即被 Vanna 的 day trader 补充拉回现实身份，八卦与履历在同一段完成交接。",
 "first-name basis 的推断链把 Parker 的名字变成关系证据，nothing to spill 的否认随即把八卦挡回去，越挡越显得有内容。")
t = t.replace("Parker 的三重身份先记：councilman、day trader、handsome。后面 Vanna 的 source 信息都出自这个人。",
 "Parker 的 councilman 身份先记。后面 Vanna 的 source 信息都出自这个人。")
# hashtag why columns removal
t = t.replace("ringleader 的封号随即解释 Allie 在三人组中的推理位置；columns 一词把她的工作方法预告出来。",
 "ringleader 的封号随即解释 Allie 在三人组中的推理位置。")
# home reader wall sayings removal
t = t.replace("家是 Allie 的基线：父母周游世界、她独居工作。后面的烘焙与推理都从这间小屋出发，读者先记住它的位置与摆设。",
 "家是 Allie 的基线：父母周游世界、她独居工作。后面的烘焙与推理都从这间小屋出发，读者先记住它的位置。")
p.write_text(t)
print("done")
