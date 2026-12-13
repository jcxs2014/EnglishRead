import re
md_path = "notes/books/novels/cursekeeper-by-alexandra-christo/ch32 chapter 31 thalia.md"
txt_path = "notes/books/novels/cursekeeper-by-alexandra-christo/text/ch32_chapter_31_thalia.txt"
md = open(md_path, encoding="utf-8").read()
txt = open(txt_path, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", txt)

def norm(s):
    return re.sub(r"\s+", " ", s).strip().strip('"')

def wc(q):
    return len([t for t in re.split(r"\s+", q) if t.strip('.,;:!?"“”')])

for m in re.finditer(r'^> \*\*原句 (\d+):\*\* "(.*)"', md, flags=re.M):
    n, q = m.group(1), m.group(2)
    hit = norm(q) in flat
    print(f"{n} hit={hit} words={wc(q)} {q[:55]}")

adds = [
    'I yawned, stretching out within the empty space beside me. A chill whirled through the open window. I hadn’t noticed it the previous night, with my body folded into Soren’s, but now the winds of Winter sank into my skin. As I made to rise, the door opened. Soren held a plate of pastries, thick with lashings of cream, and a steaming mug of jasmine tea.',
    'Soren laughed and my heart swelled at the sound. It felt utterly bizarre to be standing opposite him now, his smile lazy and casual, as though just hours ago we weren’t tearing each other’s clothes off.',
    'I thought we could finally go to the Library,” he said, plucking a berry from my plate. “Search the Book of Records for what the Lighteater stole.”',
    'Bringing both a Fallen and the High Spring Prince into the Library was not sanctioned. But neither was sneaking in under the cloak of midnight using my as-of-yet-unrevoked access. We reached the top of the entrance steps and I listened out, ensuring I’d got the timing of the guard patrols right. When no footsteps sounded, I creaked open the doors and stepped onto the balcony overlooking the central pit.',
    'I half expected the alarms to blare, but as we descended into the pit, we were met with quiet. Just the soft strum of the books inside—the shaking of the curses that begged to be freed.',
    'The Book of Records is in the small office on the upper balcony,” I said, as the flickering grew more urgent. “So we need to— The lights went from dim to glaringly bright as nearly twenty Scions stepped out into the pit.',
    'Dorian, listen to me,” I started. “Minva is not who you think she is. She and Alto— On your knees, Morrow,” Dorian repeated. He looked around at the other Scions. “Everyone here has been given permission to kill you if you resist, so just… don’t.”',
    'I barely blinked before the brothers lashed out, like whips. Their magic salted the air, ice coating every blow Soren dealt as they rampaged through the Scions, knocking three off their feet at a time. There was the thud of swords against bone, the yelling of Formations! and then suddenly a roar as mighty as any I’d heard.',
    'I watched as Oriel hunched over, and from his skin great tufts of fur emerged, his teeth sharpening and growing to become fangs. They were half right. High Spring’s speciality was shapeshifting and glamour, but even I hadn’t expected Oriel to turn into a damn wolf.',
    'Oriel stepped back into the pit, his form returned. Behind him he dragged a trail of Scions trussed up in vines. He stretched out his hands and more vines crawled from his fingertips, gathering the fear-frozen Scions in their clutches and binding their hands to their sides. Thorns sliced any who tried to wriggle free.',
    'I shot Dorian a sympathetic look, but I didn’t hesitate before leading Soren up the staircase to the back office. If we wanted to find that book, we needed to hurry.',
    'I kept my eyes on the text. “This isn’t helping my focus,” I protested half-heartedly. Reference code 74992600… I couldn’t help but think this was serving as a distraction for him, too. A way to take his mind off his curse lingering somewhere in these stacks.',
    'We were in the middle of a damn heist. At any moment someone could escape and sound the alarms.',
    'I shot him a look and turned back to the desk, laying the book flat. My heart still pounded from his touch but this—this was what we’d been waiting for.',
    'I pointed at the small paragraph of text. Soren leaned over my shoulder, one hand braced on the small of my back and the other pressed against the desk. I read the paragraph aloud, translating it easily in my mind.',
    'All the ills that had befallen the world when Malev waged war. That’s what the Lighteater had stolen. In a single book, he had access to five curses that could destroy us.',
    'The eclipse was the Curse of Eternal Darkness and it happened on the night of Alto’s ball,” I said. “Which coincided with the Spring Equinox, just like it says here.” “Summer Solstice is in just over a week,” Soren said. “The Lighteater must be planning to unleash the Falling of Firstborns then.”',
    'The very idea sent a shiver through my spine. Every firstborn child in the realm would be killed, just like during the Shadow War. If Evren was still alive, that meant him, too. Hundreds of thousands, dead in an instant. And we would have no way to stop it.',
    'I noted it and moved to the next volume to find the Record Notes.',
    'I was right about this, I knew I was. Evren was there, and after months of searching, I could get him back. My eyes met Soren’s, almost pleading. Trust me, I urged him. Help me. Soren drew in a breath. “We leave at dawn.”',
]
print("--- merged candidates ---")
for c in adds:
    hit = norm(c) in flat
    print(hit, wc(c), c[:70])
