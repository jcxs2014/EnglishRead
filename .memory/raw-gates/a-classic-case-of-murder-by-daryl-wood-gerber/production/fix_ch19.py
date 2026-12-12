import pathlib
p=pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch19.py")
t=p.read_text()
reps=[
#1 extend end
('"crossing the threshold."','"purred loudly enough for the neighbor’s cat to hear."'),
#2 extend end to mesh cap clause end (orders intro) - use phrase before orders list
('"We would confer again soon."','"slipped on a mesh chef’s cap, and reviewed tomorrow’s orders:"'),
#3 extend end
('"staying home."','"crossed to my computer."'),
#5 Dalton 214 trim: start later at I knew... actually block5 (index4) Dalton segment; change start to he’d whispered... handled in block6 merge? Keep block5 start Dalton... end grown child. (trim end)
('"what had peeved Scroggie?"','"had a grown child, not exactly a wannabe."'),
#7 Kiki 174 trim start at gaudy? change start to scroll phrase: use "She also posted photos of her sculptures." guess - safer start at "The images made me wriggle" 
('"Unlike Felicity, she had quite a presence."','"The images made me wriggle with unease."'),
# its kw trim handled below by replacements in kw string
(", quite a presence, loved clothes, new outfit, receiving the fashions from designers, influencer, spending her own money, Often, in need of funds", ""),
#8 Ozzie 144 trim start at Health Markets
('"I couldn’t frost either for quite a while, so I resumed my research."','"He also had a page on Health Markets Worldwide and one on Facebook."'),
(", legitimate insurance agent, no bad reviews, no testimonials at all, meticulous about deleting them", ""),
#9 stool 136 trim start at rasped? start at The stool rasped
('"As I blended the eggs and sugar that I intended to add to the cooked cranberries,"','"“The stool!” I rasped."'),
(", blended the eggs and sugar, cooked cranberries, sneaking around the parlor, bunch of malarkey, missing piece of jewelry, struck Gilbert, hidden the novella, retrieve it", ""),
#11 Zach start earlier
('"Fondly, he tucked a strand of hair behind my ear and kissed my forehead,"','"wheeling a delivery cart outside the Joint"'),
#12 inserted block end fix
('"dusk until dawn, so that’s why I was wearing a diamond ring.”"','"particularly from dusk until dawn.”"'),
]
for a,b in reps:
    if a not in t: print("MISS",a[:70])
    t=t.replace(a,b,1)
# Kiki cn trim first clause
t=t.replace("与 Felicity 不同，Kiki 网上有 quite presence、显然爱 clothes、Instagram 多是自己新 outfit 照片，非 designer 赠品也非 influencer，意味着自费频频；Allie 疑她是否如 Vanna 所说 in need of funds；scroll 后见她 post sculptures 照片，多是 gaudy ogre-like clay heads 而非 charming animal paw prints，令 Allie wriggle unease，tag #amateursculptor 且说不打算 sell works，与 Joint 所说矛盾，或她自知 unmarketable、只当 affordable hobby 不 drain income；然而 thin 却 strong arms，强到能用 Dickens bust 杀人。",
 "Kiki post sculptures 照片，多是 gaudy ogre-like clay heads 而非 charming animal paw prints，令 Allie wriggle unease，tag #amateursculptor 且说不打算 sell works，与 Joint 所说矛盾，或她自知 unmarketable、只当 affordable hobby 不 drain income；Allie 认为她 thin 却 strong arms，强到能用 Dickens bust 杀人。")
# Ozzie cn trim first clauses
t=t.replace("Allie 不能立刻 frost 任一甜点，resume research 查 Ozzie：Tegan 已看过他网站、说他是 legitimate insurance agent 且无 bad reviews 只因根本没有 testimonials，她 wonder 是否 meticulous 删除；他还有 Health Markets Worldwide 与 Facebook，页面 very professional、almost pristine、只有 mere ten followers、无 personal photos，slick 一词浮现，但那不必然意味着 untrustworthy。",
 "Ozzie 还有 Health Markets Worldwide 与 Facebook，页面 very professional、almost pristine、只有 mere ten followers、无 personal photos，slick 一词浮现，但那不必然意味着 untrustworthy。")
# stool cn trim
t=t.replace("Allie 一边 blend eggs 与 sugar 待加 cooked cranberries，一边 picturing Xenia sneaking around parlor：stool story 是 bunch of malarkey，她是否在搜 jewelry（掉落时击中 Gilbert）或藏 novella 在 police 未看处待 retrieve；她 rasped The stool! 若 stool 有 secret compartment 就发短信问 Noeline，秒回 Yes，她再问 look inside novella 是否在，回 No，她想 rats、worth a shot。",
 "Allie rasped The stool! 若 stool 有 secret compartment 就发短信问 Noeline，秒回 Yes，她再问 look inside novella 是否在，回 No，她想 rats、worth a shot。")
t=t.replace("malarkey 的胡扯词把 stool story 定性为谎言，secret compartment", "secret compartment")
# Dalton block (index4) cn trim clauses after grown child: remove beef/whispered/sentimental/across/peeved clauses and kw
t=t.replace("；Allie note 他 not exactly wannabe，问 Scroggie 对他 beef 为何；她想起 Dalton 在 Freddy 公布保额时 whispered I knew it 并 whistled，被问时 brush off as nothing，但 what if it was something；Scroggie 在 inn 与书店都称 novella sentimental value，Allie 猜里面藏 Dickens hair 或 beloved trinket 吸引 Dalton 跨大西洋，keen interest 或是 Scroggie peeved 的原因。",
 "；Allie note 他 not exactly wannabe，问 Scroggie 对他 beef 为何。")
t=t.replace(", wannabe, beef with Dalton Frasier, whispered and whistled, brush it off as nothing, sentimental value, lock of Dickens’s hair, trinket from his beloved, across the Atlantic, peeved Scroggie", ", wannabe, beef with Dalton Frasier")
t=t.replace("wannabe 的贬称被 fifty-five 与 awards 的履历当场推翻，whispered I knew it 的低语随即把保额知情写成 Dalton 的把柄；lock of hair 与 trinket 的藏物猜测则把跨大西洋的keen interest落到可触的遗物上，Scroggie 的 peevish 有了对象。",
 "wannabe 的贬称被 fifty-five 与 awards 的履历当场推翻。")
# Asheville inserted block trim: start at proxy denial area? Segment Tale->dusk includes lots (wedding, boss, schmooze...). Trim start to "I’ve heard that Xenia is staying at the inn" unknown. Instead change end to boss sentence and keep schmooze for later? Simpler: end at "she’s staying at the inn because there was a murder.”" unknown exact. We'll set start to wedding phrase and end dawn, and remove early kw.
t=t.replace('("I’m looking for a first edition of A Tale of Two Cities by Charles Dickens.",','("Your Instagram—is that you?","')
t=t.replace("first edition of A Tale of Two Cities, no collectibles by Dickens, coveted, stolen the novella because she’d wanted it for herself, collector had requested it, top dollar, look familiar, Instagram, caterer, boss isn’t here, proxy, never acted as my employer on a Zoom, impossible, trying for a baby, fertile window, dusk until dawn",
 "look familiar, Instagram, caterer, proxy, never acted as my employer on a Zoom, impossible, trying for a baby, fertile window, dusk until dawn")
t=t.replace("Allie 谎称找 Tale of Two Cities first edition，Udita 说无 Dickens collectibles（coveted）；Allie 猜 Xenia 自盗或 collector top dollar 委托；Udita 认出她是 Instagram 上的 caterer、谈 wedding celebration，问目的说 boss 不在、住 inn 出 murder；Allie 探 Zoom，Udita assert it was 她、refuse proxy：never acted as employer on Zoom、that night impossible 因 trying for a baby、fertile window 在 dusk until dawn。",
 "Udita 认出她是 Instagram 上的 caterer；Allie 探 Zoom，Udita assert it was 自己、refuse proxy：never acted as employer on Zoom、that night impossible 因 trying for a baby、fertile window 在 dusk until dawn。")
p.write_text(t); print("done")
