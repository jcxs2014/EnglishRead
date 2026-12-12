import pathlib, re, ast
base = pathlib.Path("notes/books/mystery-thriller/a-classic-case-of-murder-by-daryl-wood-gerber")
# --- ch15 fixes ---
p = base/"ch15 chapter 14.md"
t = p.read_text()
t = t.replace(
 "**为什么这样写**：done in a flash 与 running for the hills 的速度对照把 Lillian 的童年专长写成逃避家务的本能，",
 "**为什么这样写**：done in a flash 与 running for the hills 的速度对照把 Lillian 的童年专长写成逃避家务的本能，缝娃娃衣快如闪电、帮做晚饭却逃之夭夭的对照，正是她成年后请 Allie 做 catering 的根源。")
t = t.replace(
 "**中文理解**：Evelyn 问 Xenia 是否对 Dickens novella 同样 to have and to hold 当个人享受。",
 "**中文理解**：Evelyn 反问 Xenia 是否对 Dickens 的中篇也有同样的占有欲，像婚礼誓言那样把它占为己有、只供自己私下享用。")
p.write_text(t)
# --- ch19 fix (Dalton why) ---
p = base/"ch19 chapter 18.md"
t = p.read_text()
t = t.replace(
 "**为什么这样写**：fifty-five 与 awards 的履历把 Dalton 写成有分量的人。",
 "**为什么这样写**：五十五岁的年纪与诸多奖项的履历，把 Dalton 写成一个有分量、有资历的人，而非 Scroggie 口中的 wannabe。")
p.write_text(t)
# --- ch20 tongue in cheek example ---
p = base/"ch20 chapter 19.md"
t = p.read_text()
t = t.replace(
 "| tongue in cheek | 开玩笑地 | tongue in cheek |",
 "| tongue in cheek | 开玩笑地 | He said it tongue in cheek, slipped his thumbs beneath the lapel of his waistcoat, and grinned. |")
p.write_text(t)
# --- ch11 dict-repr vocab examples ---
p = base/"ch11 chapter 10.md"
flat = re.sub(r"\s+", " ", (base/"text/ch11_chapter_10.txt").read_text())
lines = p.read_text().splitlines()
for i, l in enumerate(lines):
    if "{'s':" in l and l.startswith("|"):
        # cells: | word | gloss | {'s': ..., 'e': ...} |
        cells = l.split("|")
        # find dict cell
        for j, c in enumerate(cells):
            cs = c.strip()
            if cs.startswith("{'s':"):
                d = ast.literal_eval(cs)
                s, e = d["s"], d["e"]
                si = flat.index(s); ei = flat.index(e, si) + len(e)
                excerpt = flat[si:ei]
                cells[j] = " " + excerpt + " "
                print("FIXED", lines[i].split("|")[1].strip(), excerpt[:60])
        lines[i] = "|".join(cells)
p.write_text("\n".join(lines) + "\n")
print("done")
