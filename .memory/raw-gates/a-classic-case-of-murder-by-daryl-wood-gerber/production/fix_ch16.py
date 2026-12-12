import pathlib
p = pathlib.Path(".memory/raw-gates/a-classic-case-of-murder-by-daryl-wood-gerber/production/build_ch16.py")
t = p.read_text()
reps = [
# vocab theorizing -> theories
('("theorizing","推测",{"s":"because I intended to continue theorizing.","e":"continue theorizing."})',
 '("theories","推测，理论",{"s":"I didn’t come up with any new theories.","e":"any new theories."})'),
# block6 Nepal cn/kw trim
("；Fern 来电考 Nepal：唯一 nonrectangular flag 的国家、两重叠三角象征 sun and moon 持久，Buddha 出生地，Allie 竞答正确。", "。"),
(", nonrectangular flag, two overlapping triangles, birthplace of Buddha", ""),
# block7 Evelyn end extend
('"I admitted that the end of our friendship was my doing.”"', '"married to facts and figures and mathematical enigmas."'),
# block8 forgiven start trim
('("She’s forgiven me for running off with the love of her life.”"', '("Evelyn thanked me,” Fern continued, “saying she and he would’ve been completely wrong for one another.",'),
("Fern 说 Evelyn 已 forgiven 她 running off with love of her life，Jamie 不需要知道；两人年轻时 barely out of college、同游美国、break up 后她 dumped every vestige、阁楼相册找不到合照；Evelyn 感谢她说二人 completely wrong for one another，自己生活很好并 encouraged Fern 也如此；Fern sigh 问 hold on to past fierceness 是否 silly、anger 是否应是 driving force。",
 "Evelyn 感谢她说二人 completely wrong for one another，自己生活很好并 encouraged Fern 也如此；Fern sigh 问 hold on to past fierceness 是否 silly、anger 是否应是 driving force。"),
("forgiven me, running off with the love of her life, barely out of college, traveled the United States together, dumped every last vestige, encouragement, hold on to our past, driving force",
 "completely wrong for one another, made quite a life for herself, encouraged me to do the same, hold on to our past, driving force"),
# block10 mutual end trim to get people talk (already end?) - kw remove observant/get/once handled in cn below
# block11 Zach date start trim
('("A thrill of excitement swizzled through me, and my fatigue vanished.",', '("I was wondering if we could have a date soon.”",'),
("Zach 无 preamble 来电问能否 soon date，Allie thrill swizzled through、fatigue vanished、说 I’d love it；", "Zach 无 preamble 来电问能否 soon date，Allie 说 I’d love it；"),
("thrill of excitement swizzled, fatigue vanished, date soon,", "date soon,"),
# block12 Tegan start segment end trim to intrude
('"referred to me as Sherlock.”"', '"decided to intrude.”"'),
# block13 applauded end trim
('"At the wrong place at the wrong time.” I started rolling out the chilled dough."', '"point the finger at Freddy.”"'),
# vocab print remove
('        print("VOCAB",w)\n', ''),
]
for a,b in reps:
    if a not in t: print("MISS", a[:80])
    t = t.replace(a,b,1)
# block12 cn/kw trim demanded/concurs/Sherlock clauses
t = t.replace("；Tegan 服从后 demanded answers、问 motive，Allie 转述 Zach concurs murder 因 thief caught in act、theft most likely financial 但 board 上 other 加问号，Tegan 问二人和否、他是否 mind seeking answers，Allie 说他 teasingly 叫她 Sherlock。", "。")
t = t.replace("sentry at attention, demanded answers, concurs, caught in the act, other with a question mark, Sherlock", "sentry at attention")
# block13 cn/kw guard trim
t = t.replace("；Tegan 认为 guard 不是 viable suspect，Allie 同意他更像 victim、wrong place wrong time，开始 roll chilled dough。", "。")
t = t.replace(", viable suspect, victim, wrong place at the wrong time", "")
# block10 cn/kw trim observant/get/once if present
t = t.replace("，观察要主动；once in a blue moon 的自白则为 Fern 读小说留了口子。", "。")
p.write_text(t)
print("done")
