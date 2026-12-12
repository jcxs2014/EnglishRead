import pathlib
p = pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch18.py")
t = p.read_text()
reps = [
# seal block start extend + end extend, kw remove ashamed
('("But Miss Blair is elegant. Professional.",', '("I have done the Zoom once. I did not allow the video.",'),
('"simply questioned an alibi."', '"Good job.”"'),
(", ashamed, Zoom once", ", Zoom once"),
# Xenia block start trim Darcy intro
('("Xenia shot upright on the far side of the piano looking mortified,"', '("Xenia shot upright on the far side of the piano looking mortified,"'),
("Darcy darted 进 parlor 跳上 piano bench 再 leaped 到 piano 顶，Allie snap Stop before knock metronome；女人 shrieked，Xenia shoot upright 在 piano 远侧、mortified、cheeks crimson 如 cranberry sweater；",
 "Xenia shoot upright 在 piano 远侧、mortified、cheeks crimson 如 cranberry sweater；"),
# forced laugh start extend + end trim
('("She forced a laugh. “I couldn’t possibly let her see me like that, right?"', '("I felt like I was coming down with a cold, so I soaked my face with warm compresses."'),
('"hurried from the room."', '"tied in a knot.”"'),
("；她眨眼说 heavens late must go、grab leather backpack sling 过肩 hurried 出房，Allie 判定她 definitely up to something。", "。"),
(", blinked rapidly, leather backpack, hurried from the room", ""),
]
for a,b in reps:
    if a not in t: print("MISS", a[:80])
    t = t.replace(a,b,1)
p.write_text(t)
print("done")
