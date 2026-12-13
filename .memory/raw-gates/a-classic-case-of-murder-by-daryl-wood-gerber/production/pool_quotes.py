import pathlib, re
base = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
out = []
for md in sorted(base.glob("ch*.md")):
    for m in re.finditer(r'^> \*\*原句 (\d+):\*\* "(.*)"$', md.read_text(), re.M):
        out.append(f"{md.name} #{m.group(1)}: {m.group(2)}")
pathlib.Path("/Users/jcxs2014/.hermes/cache/scratch/quotes_pool.txt").write_text("\n".join(out))
print("total", len(out))
for kw in ["showbox","wintergreen","bust","vial","asthma","framed","avatar","sounded horrible","seal the deal","stepping stool","mortified","sole heir","bullet hole","hot potato","potential buyer","Bingo","Red hair","stone of help","Dickens Society for posterity","filled to capacity","kissed me softly","promise anything","secret treasure","bupkes","fertil","suppressor","better man","punch"]:
    hits = [l for l in out if kw.lower() in l.lower()]
    print(kw, len(hits), hits[0][:110] if hits else "")
