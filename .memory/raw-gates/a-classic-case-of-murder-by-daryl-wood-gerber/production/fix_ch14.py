import pathlib
p = pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch14.py")
t = p.read_text()
reps = [
# block2 end extend
('"sprigs of holly."', '"browsed titles."'),
# block4 start extend + end to door, trim cn/kw donation part handled below
('("Mom said the guests at the inn weren’t eating much",', '("On the table in front of the counter was a gorgeous array of fruit and cheese and a spray of red flowers.",'),
('"Happy reading, kids!”"', '"toward the door."'),
# block6 start extend
('("Do you have a Miss Havisham getup?"', '("Lillian swept into the store carrying zippered dress bags.",'),
('"I won’t let you wear it.”"', '"donated time to good causes."'),
# block7 end extend
('"not to tell her husband.”"', '"played for pennies."'),
# block8 end extend
('"Pretty please?”"', '"ready for filling.”"'),
# block9 start/end extend
('("Got time?"', '("My cell phone buzzed. To my surprise it was Zach texting. Had he picked up on my mental anguish?",'),
('"Precinct. Now."', '"unicorns are real."'),
]
for a,b in reps:
    if a not in t: print("MISS", a[:70])
    t = t.replace(a,b,1)
# block4 cn/kw donation trim
t = t.replace("；Allie 捐 cookies 作 dessert，放 Darcy 到 office 再回来说 let the party begin，nibbled gouda 配 apple slice。", "。")
t = t.replace(", shepherded her children, donation, Dessert, let the party begin, nibbled gouda", ", shepherded her children toward the door")
t = t.replace("perishables 的易腐词把分享的理由写成功能性的，shepherded 的牧羊动作把母亲带孩子写成牧群移动；let the party begin 的宣布随即把书店转成派对现场。",
 "perishables 的易腐词把分享的理由写成功能性的，shepherded 的牧羊动作把母亲带孩子写成牧群移动。")
# block5 kw trim
t = t.replace("coffee maybe, playing dumb, wingman, check him out, nothing casual, let it go, pinched my arm", "dressed up, wingman, check him out, let it go, pinched my arm")
t = t.replace("Tegan playing dumb 说 you don't know him；", "Tegan 说 you don't know him；")
t = t.replace("playing dumb 把装傻写成战术，wingman 的自封随即被 pinched 的身体回击封口；nothing casual 四个词说得越轻，越显得那晚不轻。",
 "wingman 的自封随即被 pinched 的身体回击封口；let it go 的拒绝说得越轻，越显得那晚不轻。")
p.write_text(t)
print("done")
