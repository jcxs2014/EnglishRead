import re
txt_path = "notes/books/novels/cursekeeper-by-alexandra-christo/text/ch32_chapter_31_thalia.txt"
txt = open(txt_path, encoding="utf-8").read()
paras = [p.strip() for p in re.split(r"\n\s*\n", txt) if p.strip()]
flat = re.sub(r"\s+", " ", txt)
flat_nq = flat.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
def norm(s):
    s = re.sub(r"\s+", " ", s).strip().strip('"')
    return s.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
def wc(q):
    return len([t for t in re.split(r"\s+", q) if t.strip('.,;:!?"“”')])

blocks = {}
blocks["B1"] = paras[3] + " " + paras[4] + " " + paras[5]
blocks["B2"] = paras[15]
blocks["B3"] = paras[24] + " " + paras[25]
blocks["B4"] = paras[36] + " " + paras[37]
blocks["B5"] = paras[41] + " " + paras[42] + " " + paras[43]
blocks["B6"] = paras[49] + " " + paras[50]
blocks["B7"] = paras[56] + " " + paras[57]
blocks["B8"] = paras[58] + " " + paras[59] + " " + paras[60]
blocks["B9"] = paras[106] + " " + paras[107] + " " + paras[108]
blocks["B10"] = paras[111] + " " + paras[112] + " " + paras[113] + " " + paras[114].split(". “")[0] + "."
blocks["B11"] = paras[115]
blocks["B12"] = paras[118] + " " + paras[119] + " " + paras[120]
blocks["B13"] = paras[125]
blocks["B14"] = paras[127] + " " + paras[128] + " " + paras[129] + " " + paras[130]
blocks["B15"] = paras[131] + " " + paras[132] + " " + paras[133]
for k in sorted(blocks, key=lambda x: int(x[1:])):
    v = blocks[k]
    print(k, "hit=", norm(v) in flat_nq, "words=", wc(v))
    print("   ", v[:100].replace("\n", " "))
