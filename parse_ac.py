#!/usr/bin/env python3
"""Parse additionchains.com/LargeChains.html: every table row that mentions a VerifyHash download."""
import re, sys, json, html as H
def text(s): return H.unescape(re.sub(r"<[^>]+>", " ", s)).split()
def parse(page):
    out = []
    for row in re.findall(r"<tr>(.*?)</tr>", page, re.S):
        if "LargeChains/VerifyHash/" not in row: continue
        tds = re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)
        if not tds: continue
        last = tds[-1]
        links = re.findall(r'<a href="([^"]+)">(.*?)</a>', last, re.S)
        files = [h for h, t in links if h.endswith(".txt")]
        ours = [h for h in files if h.startswith("LargeChains/VerifyHash/")]
        primary = files[0] if files else None
        # holder: first <small> credit in the Chain cell, else the "Found by" column (scalar table)
        small = re.findall(r"<small>(.*?)</small>", last, re.S)
        holder = " ".join(text(small[0])) if small else " ".join(text(tds[-2]))
        length = next(int(t) for t in (" ".join(text(x)) for x in tds) if t.isdigit())
        sm = next((" ".join(text(x)) for x in tds if re.fullmatch(r"\d+ \+ \d+", " ".join(text(x)))), None)
        label = " | ".join(" ".join(text(x)) for x in tds[:2])
        out.append(dict(our_file=ours[0].split("/")[-1], primary=primary, ours_listed=primary in ours,
                        length=length, sm=sm, holder=holder, label=label))
    return out
if __name__ == "__main__":
    rows = parse(open(sys.argv[1], encoding="utf-8").read())
    for r in rows: print(json.dumps(r, ensure_ascii=False))
    print(len(rows), "rows,", sum(r["ours_listed"] for r in rows), "ours listed", file=sys.stderr)
