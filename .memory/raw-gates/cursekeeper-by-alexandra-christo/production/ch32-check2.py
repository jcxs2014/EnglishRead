import re
txt_path = "notes/books/novels/cursekeeper-by-alexandra-christo/text/ch32_chapter_31_thalia.txt"
txt = open(txt_path, encoding="utf-8").read()
paras = [p.strip() for p in re.split(r"\n\s*\n", txt) if p.strip()]
flat = re.sub(r"\s+", " ", txt)
def norm(s):
    return re.sub(r"\s+", " ", s).strip().strip('"')
def wc(q):
    return len([t for t in re.split(r"\s+", q) if t.strip('.,;:!?"“”')])

# Show exact paragraph indices for key paras
for i in [2,3,4,5,11,15,21,24,27,36,37,41,42,49,50,54,58,60,64,87,90,108,111,114,115,118,119,120,121,124,131,132,133]:
    p = paras[i]
    print(f"P{i:02d} {wc(p)}w: {p[:100]}")

print("--- separator tests ---")
tests = [
    "I yawned, stretching out within the empty space beside me. A chill whirled through the open window. I hadn’t noticed it the previous night, with my body folded into Soren’s, but now the winds of Winter sank into my skin. I pulled the thick sheets up high, glancing around the room to see where my clothes were strewn across the floor. As I made to rise, the door opened. Soren held a plate of pastries, thick with lashings of cream, and a steaming mug of jasmine tea.",
    'Bringing both a Fallen and the High Spring Prince into the Library was not sanctioned. But neither was sneaking in under the cloak of midnight using my as-of-yet-unrevoked access. We reached the top of the entrance steps and I listened out, ensuring I’d got the timing of the guard patrols right. When no footsteps sounded, I creaked open the doors and stepped onto the balcony overlooking the central pit.',
    'The Book of Records is in the small office on the upper balcony,” I said, as the flickering grew more urgent. “So we need to—” The lights went from dim to glaringly bright as nearly twenty Scions stepped out into the pit.',
    'Dorian, listen to me,” I started. “Minva is not who you think she is. She and Alto—” “On your knees, Morrow,” Dorian repeated. He looked around at the other Scions. “Everyone here has been given permission to kill you if you resist, so just… don’t.”',
    'I watched as Oriel hunched over, and from his skin great tufts of fur emerged, his teeth sharpening and growing to become fangs. “Oh my fucking God,” one of the Scions said. I couldn’t have put it better myself. “It’s an Unguibus!” another yelled. They were half right. High Spring’s speciality was shapeshifting and glamour, but even I hadn’t expected Oriel to turn into a damn wolf.',
    'Oriel stepped back into the pit, his form returned. Behind him he dragged a trail of Scions trussed up in vines. He stretched out his hands and more vines crawled from his fingertips, gathering the fear-frozen Scions in their clutches and binding their hands to their sides. Thorns sliced any who tried to wriggle free. “What the—?” Dorian began. “You go,” Oriel said to Soren and me. “I’ll keep an eye on them.”',
    'I kept my eyes on the text. “This isn’t helping my focus,” I protested half-heartedly. Reference code 74992600… Soren’s hand slid to my breasts and I arched into him, warming at his touch. I couldn’t help but think this was serving as a distraction for him, too. A way to take his mind off his curse lingering somewhere in these stacks.',
    'I pointed at the small paragraph of text. Soren leaned over my shoulder, one hand braced on the small of my back and the other pressed against the desk. “I can’t read that,” he reminded me. Right, the cipher only Scions knew. I read the paragraph aloud, translating it easily in my mind.',
]
for t in tests:
    print(norm(t) in flat, wc(t), t[:70])
