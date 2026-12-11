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
def parse_others(page):
    """Rows with a chain download but no VerifyHash download, keyed by their label (first cell)."""
    out = {}
    for row in re.findall(r"<tr>(.*?)</tr>", page, re.S):
        if "LargeChains/VerifyHash/" in row or ".txt" not in row: continue
        tds = re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)
        if len(tds) < 3: continue
        cells = [" ".join(text(x)) for x in tds]
        if cells[0] in out: continue
        length = next((int(m.group(1)) for c in cells[1:] for m in [re.fullmatch(r"(\d+)(?: \(optimal\))?", c)] if m), None)
        sm = next((c for c in cells if re.fullmatch(r"\d+ \+ \d+", c)), None)
        last = cells[-1].replace("download", "").strip()
        holder = last or cells[-2]
        files = re.findall(r'href="([^"]+\.txt)"', row)
        out[cells[0]] = dict(label=cells[0], length=length, sm=sm, holder=holder, file=files[0] if files else None)
    return out

if __name__ == "__main__":
    rows = parse(open(sys.argv[1], encoding="utf-8").read())
    for r in rows: print(json.dumps(r, ensure_ascii=False))
    print(len(rows), "rows,", sum(r["ours_listed"] for r in rows), "ours listed", file=sys.stderr)
