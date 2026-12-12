import pathlib
p = pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch18.py")
t = p.read_text()
reps = [
('"nodding hello"', '"nodded hello"'),
# block5 Helga sugar end extend
('"out of sight."', '"and tea.”"'),
# block6 mistletoe start trim + cn/kw
('("So far we have half of your order."', '("I must’ve missed seeing it when I arrived."'),
("Allie 把 carton 递给 Imogen 说只有 half order、delivery late、会 speedily supply 其余；Imogen set box 在 counter、peering parlor 时发现 mistletoe，race 到 arch 下 puckered lips，说 love allure of mistletoe、wish 有 true love 来吻；",
 "Imogen set box 在 counter、peering parlor 时发现 mistletoe，race 到 arch 下 puckered lips，说 love allure of mistletoe、wish 有 true love 来吻；"),
("half of your order, delivery was late, supply the others as speedily as possible, Mistletoe,", "missed seeing it, Mistletoe,"),
# block7 Helga secret start trim
('("I cannot bear to keep the secret any longer.”"', '("She sounded horrible. Raspy."'),
("Helga stand akimbo、duster jutting out like broken wing，说不能再守秘密：今早 Miss Blair 的 client 来电找她、cell 没接、说 Zoom 那晚 Blair 没 feeling well、声音 horrible raspy 不像自己；Helga informed 她在 walk 可代 message，client 问 health；Helga 重复 sounded 一词，点明 Blair 在 call 上 not visible、只用 avatar，她开始 wonder Blair 是否根本没上 call、是否有人 acted in her stead。",
 "Helga 转述 client 说声音 horrible raspy 不像自己，重复 sounded 一词点明 Blair 在 call 上 not visible、只用 avatar，她开始 wonder Blair 是否根本没上 call、是否有人 acted in her stead。"),
("bear to keep the secret, akimbo, broken wing, rang this morning, didn’t answer, on a walk, take a message, hadn’t been feeling well, sounded horrible, Raspy, not visible on the call, avatar, acted in her stead",
 "sounded horrible, Raspy, not at all like herself, Sounded, not visible on the call, avatar, acted in her stead"),
# block8 seal end fix period
('"You have simply questioned an alibi.”"', '"simply questioned an alibi."'),
]
for a,b in reps:
    if a not in t: print("MISS", a[:80])
    t = t.replace(a,b,1)
p.write_text(t)
print("done")
