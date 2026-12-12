import pathlib
p = pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch14.py")
t = p.read_text()
reps = [
('"buzzed, Got time,', '"Got time,'),
# Milne block cn/kw parking removal
("；她把 van 停在 North Mountain Road 与 East Main Street 交汇的 public parking lot，近 rec center 与 Bramblewood Park，下车前 swathed lip gloss。", "。"),
(", public parking lot, junction, swathed on lip gloss", ""),
# timeline start extend
('("Mine was vertical. His ran horizontally.",', '("Zach’s office sported windows sans slatted blinds, but there were no holiday decorations.",'),
# clues block start trim
('("Murder weapon: bust of Dickens",', '("Note: Noeline Merriweather provided a list of items",'),
# business block start trim
('("“None. Those who knew him said he was the nicest guy in the world.”"', '("None. Those who knew him said he was the nicest guy in the world.”"'),
]
for a,b in reps:
    if a not in t: print("MISS", a[:70])
    t = t.replace(a,b,1)
# clues cn/kw trim: replace cn sentence
old_cn_start = "板上 Clues and Evidence 下写：Murder weapon bust of Dickens、Missing item novella、Suspect item guard's cup of tea、Evidence red blond dark gray hairs、insignificant unidentifiable fibers、无指纹于 murder weapon 与 case、Great Expectations 是 Noeline Merriweather 给 guard 的；Note 说 Noeline 提供空间内常见物品清单、全部 accounted numbered、nothing else stolen；Suspects 问 Everyone at inn? Possible intruder? Outside conspirator?，Motive 写 financial gain 与 other，Person of interest Freddy Bobb、motive debt。"
new_cn = "Note 说 Noeline 提供空间内常见物品清单、全部 accounted numbered、nothing else stolen；Suspects 问 Everyone at inn? Possible intruder? Outside conspirator?，Motive 写 financial gain 与 other，Person of interest Freddy Bobb、motive debt。"
t = t.replace(old_cn_start, new_cn)
t = t.replace("Murder weapon, Missing item, Suspect item, Evidence, Insignificant unidentifiable fibers, No fingerprints, accounted for, numbered, Nothing else stolen, Possible intruder, Outside conspirator, Person of interest, motive debt",
 "accounted for, numbered, Nothing else stolen, Possible intruder, Outside conspirator, Person of interest, motive debt")
# business block cn/kw trim questions/fences
t = t.replace("Allie 问 Gilbert 有无 known business enemies 或 former clients reviled 他，Zach 说 none、认识他的人说他是 nicest guy in the world（mimed quotation marks）、他 alone 工作无 employees；问 novella 找到没，Zach shake head；问是否问过 known fences，答 Bates focusing on that angle；Allie 问指纹，Zach 说全屋都有但 none on novella case、none on bust、tea urn、guard's mug。",
 "Zach 说 none、认识他的人说他是 nicest guy in the world（mimed quotation marks around nicest guy）、他 alone 工作无 employees；Allie 问指纹，Zach 说全屋都有但 none on novella case、none on bust、tea urn、guard's mug。")
t = t.replace("business enemies, former clients, reviled him, nicest guy in the world, quotation marks, worked alone, No employees, fences, focusing on that angle, all over the room, none on the novella case, tea urn, guard’s mug",
 "nicest guy in the world, quotation marks, worked alone, No employees, all over the room, none on the novella case, tea urn, guard’s mug")
# business block why/reader mention enemies/fences - trim
t = t.replace("quotation marks 的手势把 nicest guy 写成引用的套话，worked alone 随即把 Gilbert 的工作关系缩到零；all over the room 与 none on 四个关键物证的对照，把擦拭的范围精确到只剩凶器链。",
 "quotation marks 的手势把 nicest guy 写成引用的套话，worked alone 随即把 Gilbert 的工作关系缩到零；指纹的缺席一致把擦拭范围精确到凶器链。")
# vocab floor row fix
t = t.replace('("floor","地板","the young woman left the room")', '("door","门","The customer shepherded her children toward the door.")')
p.write_text(t)
print("done")
