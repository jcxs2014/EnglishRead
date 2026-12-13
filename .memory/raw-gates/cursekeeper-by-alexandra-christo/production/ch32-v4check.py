import re
txt = open("notes/books/novels/cursekeeper-by-alexandra-christo/text/ch32_chapter_31_thalia.txt", encoding="utf-8").read()
paras = [p.strip() for p in re.split(r"\n\s*\n", txt) if p.strip()]
flat = re.sub(r"\s+", " ", txt)
def norm(s):
    return re.sub(r"\s+", " ", s).strip().strip('"').replace("“", '"').replace("”", '"')
flatn = norm(flat)
def wc(q):
    return len([t for t in re.split(r"\s+", q) if t.strip('.,;:!?"“”')])
for i in [87, 88, 89, 90, 125, 126, 127, 128, 129, 130, 131, 132, 133]:
    print(f"P{i} {wc(paras[i])}w: {paras[i]!r}")
    print()
B8 = " ".join(paras[i] for i in [87, 88, 89, 90])
B14 = " ".join(paras[i] for i in [127, 128, 129, 130])
B15 = " ".join(paras[i] for i in [131, 132, 133])
for name, b in [("B8", B8), ("B14", B14), ("B15", B15)]:
    print(name, norm(b) in flatn, wc(b))
