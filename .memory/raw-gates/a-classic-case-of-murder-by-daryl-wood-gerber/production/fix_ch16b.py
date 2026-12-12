import pathlib
p = pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch16.py")
t = p.read_text()
reps = [
# forgiven end extend
('"encouraged me to do the same.”"', '"driving force to carry us through life?”"'),
# mutual end trim to get people talk (already end?) remove once kw
(", once in a blue moon", ""),
("；once in a blue moon 的自白则为 Fern 读小说留了口子。", "。"),
# Zach date end trim
('"can’t wait.”"', '"solved the crime,”"'),
("；她说 I am、commit 说 hike sounds perfect，他提议 barbecue at my place，她说 better yet、can't wait。", "。"),
(", commit, hike sounds perfect, barbecue at my place, Better yet, can’t wait", ""),
# Tegan sentry kw remove
("sentry at attention, demanded answers,", "demanded answers,"),
("Darcy resigned 坐 haunches 外 like sentry at attention；", ""),
# applauded end fix period
('"point the finger at Freddy.”"', '"point the finger at Freddy."'),
# applauded cn/kw/why trim impulsive/viable/victim
("，Allie 应 impulsive。", "。"),
(", impulsive", ""),
("viable suspect 的法律词随即被 victim 的替换否定，guard 的定位在对话里完成翻转。", "point the finger 的指控动作把 Ozzie 的动机写成明确指向。"),
# AboutMe start extend
('("His ‘About Me’ page is interesting.",', '("If a customer wishes, he’ll give them a quote, file a claim, and make a payment.”",'),
]
for a,b in reps:
    if a not in t: print("MISS", a[:80])
    t = t.replace(a,b,1)
# mutual end: ensure end anchor is get people to talk (it is) - remove observant cn clause if needed handled by kw
# Xenia/Yale split: replace append block with two appends + pop Kiki block
old_append_start = 'blocks.append(("Look up Xenia Blair,” I said.",'
idx = t.find(old_append_start)
if idx == -1:
    print("MISS append start")
else:
    # find the closing of append: "\nblocks=[b for"
    j = t.find("\nblocks=[b for", idx)
    new_blocks = '''blocks.append(("I took a peek at the website.",
 "Nope. Not there. Good try.”",
 "Allie 让查 Xenia Blair：Magda 与 Stella 都是她 customers，想知还有多少 Bramblewood clients 去她 shop；她猜 Xenia 可能事前认识 Smith 并 corralled 他入 scheme、让他争取 security guard gig；Tegan 搜出 shop 网站似 old church（high ceilings、arched woodwork、books everywhere、ladders、staircase 去 attic），Allie 猜 attic 藏 novella，Tegan 想打电话 ask collectible 被 Allie 制止 voice trail，改 screenshot cart zoom 查 novella 是否 hiding in plain sight，结果 nope。",
 "took a peek at the website, old church, High ceilings, arched woodwork, books everywhere, ladders, attic, hide a certain novella, voice trail, screenshot, hiding in plain sight, Not there",
 "voice trail 的克制把电话行动降级为截图行动，hiding in plain sight 的猜测随即被 nope 否决，old church 的空间感让藏书猜测有了建筑出处。",
 "Xenia 的 attic 猜想被截图否决先记。她的 shop 空间越大，藏书的可能性越多，后面核实要回到这张截图。"))
blocks.append(("Serve Process Now dot-com,” she recited.",
 "including Freddy.”",
 "Tegan 搜 Yale 网站 Serve Process Now：buttons place an order、courthouses 列表含 Asheville、Biltmore、Montrose、Black Mountain，cartoons 像 Monopoly community service cards 显得 goofy；Yelp link 显示他 legit、well liked，却 doesn’t like many people including Freddy。",
 "Serve Process Now, place an order, courthouses, Asheville, Biltmore, Montrose, Black Mountain, cartoons, legit, well liked, doesn’t like many people",
 "legit 与 well liked 的好评和 doesn't like many people 的性格注脚并置，Yale 的口碑与积怨被劈成两半，好评掩不住他对 Freddy 的敌意。",
 "Yale 的 well liked 与不喜欢 Freddy 的并置，是后面盘问他时要拆的一对矛盾。"))
blocks.pop(2)
'''
    t = t[:idx] + new_blocks + t[j+1:]
p.write_text(t)
print("done")
