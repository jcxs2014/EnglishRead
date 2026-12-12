import pathlib
p = pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch13.py")
t = p.read_text()
reps = [
# block4 crash diet trim end at yells, remove Zach chill cn clause
('"yells at the chef and kitchen staff.”"', '"yells at the chef and kitchen staff.”"'),
("，她像 honeybee 在桌间 whirlwind，可 honeybee 会 sting，她对 chef 与 kitchen staff yells；Zach heard suggested word，Jenny 让他 chill、自认同龄时一样 tart but sweet、feisty when pressed、会 grow out of short temper。",
 "，她像 honeybee 在桌间 whirlwind，可 honeybee 会 sting，她对 chef 与 kitchen staff yells。"),
# block5 curious extend end
('"she gets a break in about five minutes.”"', '"what they need.”"'),
# block6 fit extend end
('"it was a wonder they ate a thing.”"', '"pinched the novella in a fit of pique.”"'),
# block7 knock extend end
('"needed help.”"', '"knock me over with a feather.”"'),
# block8 rare blood extend end
('"lose the love of your life.”"', '"piece herself together after her second husband"'),
# block9 internet extend start
('"I think Erwin is sweet on her.”"', '"I’m not much of an Internet enthusiast,"'),
# block10 Becky trim start
('("When he lost Becky,” she went on",', '("I worried he wouldn’t recover,” Jenny said.",'),
]
for a,b in reps:
    if a not in t: print("MISS", a[:70])
    t = t.replace(a,b,1)
# block4 end anchor in tuple is actually yells... check
# Becky cn/kw trim
t = t.replace("Jenny 说 Becky 之死 cut Zach 的 heart in two，他 shut down 不让任何人进入；Allie 补充 Becky 是高中 sweetheart、毕业即结婚、二人知她 COPD 不想浪费一刻、她一年后去世；Jenny 说担心他 recover 不了，但他 youthful strong，army 给了他 perspective 与 world of good，再遇 Allie 便 returned to land of the living。",
 "Jenny 说担心他 recover 不了，但他 youthful strong，army 给了他 perspective 与 world of good，再遇 Allie 便 returned to land of the living。")
t = t.replace("cut his heart in two, shut down, let anyone in, high school sweetheart, married immediately after graduation, COPD, waste a moment, a year later, perspective, returned to the land of the living",
 "recover, youthful, strong, army, perspective, returned to the land of the living")
t = t.replace("cut in two 与 shut down 把丧偶写成心脏层面的切断与关门，waste a moment 则把婚姻的短暂写成抢时间；land of the living 的归来一词把 Allie 的出现写成复活点，Jenny 的叙事在感激里收尾。",
 "recover 与 perspective 把恢复写成军队给他的转折，land of the living 的归来一词把 Allie 的出现写成复活点，Jenny 的叙事在感激里收尾。")
# Kiki block trim kw/cn to sculpture part only (Archipenko part will be appended as new block)
t = t.replace("；Vanna chortle 提 Archipenko，一听是 Ukrainian American avant-garde artist 与 sculptor，Vanna 说 art history 是她大学 major（UNC），Allie 才知；Kiki 说试过 college 不成，母亲说不打算 earn degree 就不 throw good money after bad，eyes clouded 又 sobered shrug 说 dreams are for children、现在 serve tables，钱 one day at a time。",
 "。")
t = t.replace("avant-garde artist, art history, major in college, throw good money after bad, Dreams are for children, serve tables, One day at a time", "sculptures")
t = t.replace("lit up 的脸与 pipe dream 的冷水在同一段对撞，art history 的专业背景随即让 Vanna 的 chortle 有了行家底气；throw good money after bad 的母亲经济学把梦想的终止写成一句投资谚语，sobered shrug 则把泪收回肩膀里。",
 "lit up 的脸与 pipe dream 的冷水在同一段对撞，sculpture 清单越具体，Yale 的 chide 越显得残忍。")
# crash diet block end trim: ensure end anchor is yells (it already is) - remove Zach kw if present
t = t.replace(", Zach heard her once and suggested I have a word with her", "")
# append Archipenko block before filter line
t = t.replace("blocks=[b for b in blocks if b[2]!=\"x\"]",
"""blocks.append(("Tell that to Archipenko.”",
 "One day at a time.”",
 "Vanna chortle 让她去跟 Archipenko 说，Kiki 问 who’s he，Vanna 说 Ukrainian American avant-garde artist 与 sculptor、已故多年但她 loves his stuff，art history 是她大学 major，Allie 知道她去了 UNC 却不知所学；Kiki 说试过 college 不成，母亲说不打算 earn degree 就不 throw good money after bad，eyes clouded 又 sobered shrug 说 dreams are for children、现在 serve tables，钱 one day at a time。",
 "Tell that to Archipenko, Ukrainian American avant-garde artist, sculptor, art history, major in college, throw good money after bad, Dreams are for children, serve tables, One day at a time",
 "avant-garde 与 sculptor 两词把 Archipenko 的行家身份说清，art history 的专业背景随即让 Vanna 的 chortle 有了底气；throw good money after bad 的母亲经济学把梦想的终止写成投资谚语。",
 "Kiki 的梦想与放弃同框存档：sculpture 是她真心想要的东西，serve tables 是现实落点。后面她若为钱越界，动机有了出处。"))
blocks=[b for b in blocks if b[2]!="x"]""")
p.write_text(t)
print("done")
