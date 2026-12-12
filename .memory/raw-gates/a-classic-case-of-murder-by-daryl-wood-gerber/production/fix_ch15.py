import pathlib
p = pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch15.py")
t = p.read_text()
reps = [
# 1 precinct start later, cn bitten clause removal handled below
('("When I left the precinct, I felt so much better about my relationship with Zach.",', '("They would, of course, because I intended to continue theorizing.",'),
("离开 precinct 后 Allie 对与 Zach 关系感觉好多了：他没 bitten off her head，她相信未来 offer thoughts 时他会 open；她当然继续 theorizing：", "她当然继续 theorizing："),
("felt so much better, hadn’t bitten off my head, open to me offering thoughts, continue theorizing,", "continue theorizing,"),
("bitten off my head 的粗暴比喻把盘问的严厉写成口咬，fresh pair of eyes 随即把继续推理定位成帮忙而非越界，Allie 的自我许可在这一段完成。",
 "fresh pair of eyes 把继续推理定位成帮忙而非越界，Allie 的自我许可在这一段完成。"),
# 2 appetizers end trim
('"loved their sweets."', '"pot stickers."'),
("；Christmasy 主题下有 cranberry-studded cheese ball 与 Christmas tree 形 charcuterie board（meats olives nuts sliced cheeses、red grapes 作 ornaments、kale 作 base），另做 few desserts 因 invited women 爱 sweets。", "。"),
("cheese ball, charcuterie board, kale for the base", "pot stickers"),
# 3 Lillian house end trim
('"Greensleeves” was playing softly through a Bluetooth speaker."', '"focusing on the winter blooms."'),
("，cinnamon candles 香气弥漫，Greensleeves 在 Bluetooth speaker 轻播。", "。"),
# 5 Tegan start extend + end extend
('("“I came to help”—she raised a glass of wine—“myself to a beverage.”",', '("Hey, you,” Tegan said, entering from the dining room, wearing a kitschy Christmas sweater over leggings.",'),
('"What else did you bring?”"', '"second trip to the van.”"'),
# 6 kw insisting
("insisted her guests dress in merry outfits", "insisting her guests dress in merry outfits"),
# 7 festivities end extend
('"Nothing fancy.”"', '"Heaven.”"'),
# 8 toast kw/cn trim buttonholes etc
("，母亲一月教会她 buttonholes 与 wraparound skirts、她一直 sense of style。", "。"),
(", buttonholes, wraparound skirts, sense of style", ""),
# 9 spill start trim
('("So,” Stella said slyly, breaking the calm, “spill, Allie.”"', '("Stella guffawed. “Don’t be coy."'),
("Stella slyly 打破 calm 说 spill, Allie，Allie 装傻问是否 spill 了东西，Stella guffaw 说别 coy、", "Stella guffaw 说别 coy、"),
("slyly, breaking the calm, spill, coy,", "guffawed, coy,"),
# 10 Xenia start trim + cn trim collector/Wolfe clauses
('("I heard Xenia Blair was at the inn at the time. Is she a suspect?"', '("Is it possible she felt the same about Dickens’s novella?” Evelyn asked.",'),
# 12 bank end extend
('"In front of everyone.”"', '"aversion to him."'),
# 13 crush end fix
('"remain tight-lipped."', '"remained tight-lipped."'),
]
for a,b in reps:
    if a not in t: print("MISS", a[:80])
    t = t.replace(a,b,1)
# Xenia block cn/kw: remove collector/Heyer/Wolfe clauses (they are before Evelyn question now excluded)
t = t.replace("Candace 与 Noeline shake head，Magda 说自己是 collector、找到 first edition Jane Austen 必 cry Sold；Stella 说她投资 Georgette Heyer、藏有 first edition The Grand Sophy（1950s、military father 养大、去 London 震惊 cousins）；Allie 暗惊这本书单很能 telling about a person、想约 Stella 咖啡；Magda 说 Xenia 不仅 deal rare books 还爱谈分享 historical anecdotes，得到 Thomas Wolfe 的 Look Homeward, Angel first edition 时 nearly fainted，Asheville native 的故居成纪念馆、她绝不会 part with it；Evelyn 问 Xenia 是否对 Dickens novella 同样 to have and to hold 当个人享受。",
 "Evelyn 问 Xenia 是否对 Dickens novella 同样 to have and to hold 当个人享受。")
t = t.replace("suspect, shop, collector, first edition Jane Austen, cry ‘Sold’ every time, invested in Georgette Heyer novels, first edition of The Grand Sophy, witty, historical anecdotes, nearly fainted, won’t ever part with it, personal enjoyment",
 "felt the same, Dickens’s novella, to have and to hold, personal enjoyment")
t = t.replace("cry Sold 的拍卖口吻把 Magda 的 collector 身份写成竞价本能，won’t part with it 的拒绝随即把 Xenia 的收藏欲写成绝对占有；to have and to hold 的婚誓句式被借来形容盗书动机，玩笑的仪式感正对着严肃的指控。",
 "to have and to hold 的婚誓句式被借来形容盗书动机，玩笑的仪式感正对着严肃的指控，Xenia 的占有欲由此被推到台前。")
p.write_text(t)
print("done")
