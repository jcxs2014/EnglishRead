import pathlib, re
p=pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch24.py")
t=p.read_text()
reps=[
('Do you have a suspect in mind?','But we will. You, in particular.” She tapped the side of her nose.'),
('Allie call suspect mind？Magda 此前 leaned in conspiratorially 问 who killed Ozzie（Allie stunning 因未向 Chloe 提 victim 名、Magda 说 Helga keeping us apprised、Allie 心 Helga had to be counseled not to talk 且 Pippa 是否 chatting、Allie judiciously 说 police prefer didn’t speculate、Magda chortled Of course they would But we will tapped side of nose You in particular，闲谈段略），她说 Ozzie wasn’t beloved member community、didn’t arrange best policies for clients、always trying to cut corners and save a buck；Allie 此句后暗想 Had he cut a corner today and paid the price。','Magda 说 Of course they would、But we will、You in particular（tapped side of nose），并追问 suspect mind；她说 Ozzie wasn’t beloved member community、didn’t arrange best policies for clients、always trying to cut corners and save a buck；Allie 暗想 Had he cut a corner today and paid the price。'),
('old-timey way of saying a heck of a time','old-timey way of saying, heck of a time'),
('little girl crawling from beneath the Christmas tree','little girl who was crawling from beneath the Christmas tree'),
('exhausted.”','exhausted.'),
]
for a,b in reps:
    if a not in t: print("MISS",a[:60])
    t=t.replace(a,b,1)
# remove parenthetical meta notes containing 略
t=re.sub(r'（[^）]*略[^）]*）','',t)
# remove 此前 clauses in cn strings: pattern ；此前...。 (up to next 。) keep Evelyn block14? That cn 此前 Santa met... clause is before segment - remove all ；此前...。
t=re.sub(r'；此前[^。]*。','。',t)
t=re.sub(r'此前[^。]*。','',t)
p.write_text(t); print("done")
