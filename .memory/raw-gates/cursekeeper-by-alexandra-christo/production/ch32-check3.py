import re
txt_path = "notes/books/novels/cursekeeper-by-alexandra-christo/text/ch32_chapter_31_thalia.txt"
txt = open(txt_path, encoding="utf-8").read()
paras = [p.strip() for p in re.split(r"\n\s*\n", txt) if p.strip()]
flat = re.sub(r"\s+", " ", txt)
def norm(s):
    return re.sub(r"\s+", " ", s).strip().strip('"')
def wc(q):
    return len([t for t in re.split(r"\s+", q) if t.strip('.,;:!?"“”')])

for i in [21,22,23,24,25,27,28]:
    print(f"P{i:02d}: {paras[i]!r}")

candidates = []
# Block1: P03 full (40w) + P04? no; try P03+P04+P05 truncated: P03 + P05 sentence1 only fails earlier due P04 missing.
# Try P03 40w block alone + P05 block alone (26w). Chinese pad separately.
candidates.append(paras[3])  # P03
candidates.append(paras[5])  # P05
candidates.append(paras[21] + " We reached the top of the entrance steps and I listened out, ensuring I’d got the timing of the guard patrols right.")
candidates.append("We reached the top of the entrance steps and I listened out, ensuring I’d got the timing of the guard patrols right. When no footsteps sounded, I creaked open the doors and stepped onto the balcony overlooking the central pit.")
candidates.append('I read the paragraph aloud, translating it easily in my mind. “‘The Curses of Malev contains every curse the Demon Lord let loose during the Shadow War. In order: the Curse of Eternal Darkness, the Falling of Firstborns, the Plague of Delirium, the Decimation of Agriculture, and the Curse of the Resurrecting Beast.’”')
candidates.append('All the ills that had befallen the world when Malev waged war. That’s what the Lighteater had stolen. In a single book, he had access to five curses that could destroy us.')
candidates.append('I continued. “‘The final curse was used to resurrect Malev multiple times during the Shadow War, before the human armies, alongside the High King of Fae, were able to dismember him and scatter the pieces in magically sealed chests across the realm.’”')
candidates.append(paras[124] + " I struggled to continue, the words blurring on the page as I read them in horror.")
candidates.append('Doubt crept into Soren’s eyes. “We can’t know that for sure.” “It says right here that the tomb is where Malev powered his curses.')

for c in candidates:
    print(norm(c) in flat, wc(c), c[:80])
