import pathlib
p = pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch17.py")
t = p.read_text()
reps = [
# 9 murder start trim
('("A murder occurred at the inn.”"', '("Really?” The woman’s gray eyes lit up with an eagerness I’d seen in horror movies."'),
("Allie throat went dry 后告知 A murder occurred at the inn，", ""),
(", bustled toward the door, bumping into, cane tucked under one arm, soured, Bah", ""),
("，bustling 向门走几乎 bump 进 Scroggie，croon Merry Christmas，Scroggie expression soured 回 Bah", ""),
# 10 overbearing start extend
('("She’s overbearing. For years she ran roughshod over Aunt Marigold, but of course Auntie would never say so."',
 '("Tegan peeked from the archway and beckoned me."'),
('"clocked her on a couple of occasions.”"', '"rally.”"'),
# 11 apology start extend
('("I’d like to buy a special book for your mother. As an apology."',
 '("I greeted Scroggie as he approached the sales counter using his cane for support. “Welcome, sir.”"'),
# 12 Pickwick end extend
('"It will do for now.”"', '"appreciate the gesture.”"'),
# 13 Dickens lecture start extend
('("He lectured, particularly about those pirating his works."',
 '("He was a creature of capitalism.”"'),
# 14 alibi start extend
('("After dinner, I fell ill and went to urgent care."',
 '("The police questioned me,” he said, abruptly switching gears."'),
('"stayed the entire time.”"', '"Don’t be such a cynic."'),
# 15 Scroggie suspects start extend
('("Don’t believe a word of it,” Scroggie groused."',
 '("I don’t trust the woman. She’s haughty."'),
]
for a,b in reps:
    if a not in t: print("MISS", a[:80])
    t = t.replace(a,b,1)
# block9 cn throat/bustled clauses already handled partly; ensure kw throat removed
t = t.replace("throat went dry, ", "")
p.write_text(t)
print("done")
