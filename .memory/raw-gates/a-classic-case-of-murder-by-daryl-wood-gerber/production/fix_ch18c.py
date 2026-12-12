import pathlib
p = pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch18.py")
t = p.read_text()
reps = [
# seal start revert + kw remove Zoom once
('("I have done the Zoom once. I did not allow the video.",', '("But Miss Blair is elegant. Professional.",'),
(", Zoom once", ""),
# Xenia start trim
('("Xenia shot upright on the far side of the piano looking mortified,"', '("I was checking out this old stool."'),
("Xenia shoot upright 在 piano 远侧、mortified、cheeks crimson 如 cranberry sweater；她 jutted hand 向 wedged 在 piano 与 pedestal 间的 stepping stool（曾放 novella），称在 checking stool、爱它、想买回 bookstore 帮 customers 够 upper shelves（ladders precarious），找 designer’s mark 想 purchase 一样的，无 mark，问 Noeline 是否会 sell this one。",
 "她称在 checking stool、爱它、想买回 bookstore 帮 customers 够 upper shelves（ladders precarious），找 designer’s mark 想 purchase 一样的，无 mark，问 Noeline 是否会 sell this one。"),
("shot upright, far side of the piano, mortified, crimson dreadful", "checking out this old stool"),
# forced laugh end extend
('"tied in a knot.”"', '"look presentable, don’t you?”"'),
# Ozzie end extend + capital Give handled by end change
('"give me a three-step ladder any day.”"', '"pitted the boys against each other while they were growing up? Had Scroggie?"'),
]
for a,b in reps:
    if a not in t: print("MISS", a[:80])
    t = t.replace(a,b,1)
# Xenia kw shot etc remove manually
t = t.replace("shot upright, far side of the piano, mortified, crimson, stepping stool wedged between the piano and pedestal, checking out this old stool, designer’s mark, purchase one, upper bookshelves, ladders, precarious, sell this one to me",
 "checking out this old stool, designer’s mark, purchase one, upper bookshelves, ladders, precarious, sell this one to me")
t = t.replace("shot upright 的弹射动作把 Xenia 的躲藏写成受惊的弹簧，wedge between 的楔入位置随即把 stool 写成凶案现场的道具；designer’s mark 的寻找借口则把她的停留写成购物而非搜寻，cheeks crimson 却出卖了她的心虚。",
 "checking out 的借口把她的停留写成购物而非搜寻，designer’s mark 的缺失则让这个借口落空。")
p.write_text(t)
print("done")
