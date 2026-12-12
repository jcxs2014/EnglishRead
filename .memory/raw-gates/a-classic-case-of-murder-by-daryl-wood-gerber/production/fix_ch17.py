import pathlib
p = pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch17.py")
t = p.read_text()
reps = [
# block3 EVENT end extend
('"comp tickets for it."', '"financial support.”"'),
# block4 spur end extend
('"I invited them to stay with me.”"', '"release my hurt feelings?"'),
# block5 Dickens end trim
('"like him, believed secrets were better kept hidden.”"', '"tore apart the very fabric of his family.”"'),
# block6 Imogen start extend + end trim
('("“Young lady,” she said.",', '("Literally parading. Given her floppy white bonnet,",'),
('"A great lady. A brilliant mind. A heart of gold.”"', '"for, lo, twenty-odd years.”"'),
# block7 wealthy end extend
('"wouldn’t you agree?”"', '"donate to the library.”"'),
# block8 book list end trim
('"Amber Lantern.”"', '"fetch my order?”"'),
]
for a,b in reps:
    if a not in t: print("MISS", a[:80])
    t = t.replace(a,b,1)
# block5 cn/kw letters trim
t = t.replace("他给 mistress 写 many letters、对朋友家人与 periodical contributors 也 voluminous，却 reputation for burning most correspondence、怕 private missives 被公众看、no airing dirty laundry，mistress 也 destroyed all letters、secrets better kept hidden。",
 "")
t = t.replace(", voluminous letter writer, burning most of the correspondence, private missives, dirty laundry, destroyed all their letters, secrets were better kept hidden", "")
t = t.replace("burning correspondence 的销毁动作与 destroyed all letters 的对称，则把秘密的保存写成两人的共谋。",
 "obsessive affair 的痴迷随即把家庭撕裂写成这段关系的代价，后面 Dickens 的私密习惯会成为盗书占有欲的注脚。")
# block6 cn/kw heart gold trim
t = t.replace("，称她 great lady、brilliant mind、heart of gold。", "，称她 great lady、brilliant mind。")
t = t.replace(", heart of gold", "")
# block8 cn/kw Tied/deliver/Amber trim
t = t.replace("；首选 Ngaio Marsh Tied Up in Tinsel，Allie 提议 deliver、问住哪，她说 Amber Lantern。", "。")
t = t.replace(", Tied Up in Tinsel, deliver the books, too heavy to carry, Amber Lantern", "")
p.write_text(t)
print("done")
