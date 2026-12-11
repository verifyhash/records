#!/usr/bin/env python3
"""Regenerate README.md from records.json, so the counts and tables never disagree with the data."""
import json, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
db = json.load(open(os.path.join(HERE, "records.json"), encoding="utf-8"))
R, F = db["records"], db["families"]
st = collections.Counter(r["standing"] for r in R)
held = st["listed-best"] + st["ahead"]
first = st["first-published"]
others = collections.Counter(r["holder"] for r in R if r["standing"] == "listed-other")
n_ch = sum(r["kind"] == "addition-chain" for r in R)
n_ci = sum(r["kind"] == "circuit" for r in R)
AC = db["sources"]["additionchains"]["url"]

def cell(s): return str(s).replace("|", "\\|").replace("\n", " ")

def status(r):
    s = r["standing"]
    if s == "listed-best": return f"**VerifyHash**, listed at additionchains.com since {r['listed']['listed_since']}"
    if s == "listed-other":
        l = r["listed"]; return f"**{l['name']}**: shorter, {l['length']} = {l['S']}S + {l['M']}M (additionchains.com)"
    if s == "ahead": return "**VerifyHash**, ahead of all published circuits we found"
    if s == "first-published": return "**VerifyHash**, first published (no comparable circuit found)"
    return "listed, not a record"

def cmp_(r):
    c = r["compared_with"]
    if isinstance(c, str): return cell(c)
    return "<br>".join(cell(x["text"]) + (" *(counted by us)*" if x.get("recounted") else " *(as published)*") for x in c) or "—"

out = [f"""# VerifyHash records

Everything [VerifyHash](https://verifyhash.com/research/) has published (addition chains and Boolean circuits), with who holds the best result we know of for each one.

- **{held} held by VerifyHash**: {st['listed-best']} addition chains whose entry at [additionchains.com]({AC}) is ours, and {st['ahead']} circuit targets where no published circuit we found is better on gates and depth together.
- **{first} first published**: circuits with no comparable published circuit we could find. Shown, not counted as held.
- **{st['listed-other']} shorter since, by others**: {', '.join(f'{n} ({c})' for n, c in others.most_common())}.
- {n_ch} addition chains and {n_ci} circuit targets in total. Records last updated {db['updated']}.

The same data drives https://verifyhash.com/research/ (also served as [records.json](https://verifyhash.com/research/records.json)). The result of the daily check is at https://verifyhash.com/research/status.json.

## We can be wrong

These standings are only as good as our search and our counting.

- A shorter chain or a smaller circuit may already exist in a paper, a library or a list we did not find.
- Circuit comparisons marked *as published* quote the number from the source; we did not count those circuits ourselves.
- Our own counts can contain mistakes, even though every result was re-checked with a separate evaluator before it was listed here.
- "Held" means "best we know of on the date shown", not a proof that nothing better exists.

Every result comes with a standalone verifier in its own repository, so you do not have to trust this list: run it. If you know a better result, or find an error here, please [open an issue](https://github.com/verifyhash/records/issues) or write to research@verifyhash.com. We will check it, correct the record and name you as the holder.

## How it is kept up to date

- `check.py` fetches additionchains.com/LargeChains.html **once a day** (a conditional GET; nothing else is fetched and visitors cannot trigger fetches), compares every row that carries a VerifyHash chain with `records.json` and writes `out/status.json`. `parse_ac.py` reads the rows.
- The check **never edits `records.json`**. A change is shown as "being verified" until we have re-run the verifier on the new chain; only then is `records.json` updated here and on the site.
- Circuit standings have no public list to watch. They are as checked on the date in each record and are re-checked by hand when we publish something new or learn of a better circuit.
- `make_readme.py` rebuilds this README from `records.json`.

Try the check on a saved copy of the page: `VH_AC_FILE=page.html python3 check.py`.

## Counting rules

""" + "\n".join(f"- {x}" for x in db["rules"]) + "\n"]

for f in F:
    rows = [r for r in R if r["family"] == f["id"]]
    if not rows: continue
    links = []
    if f.get("release"): links.append(f"[GitHub](https://github.com/verifyhash/{f['release']})")
    if f.get("doi"): links.append(f"[doi:{f['doi']}](https://doi.org/{f['doi']})")
    if f.get("page"): links.append(f"[release page](https://verifyhash.com{f['page']})")
    out.append(f"\n## {f['title']}\n\n{f['intro']}" + (f" {' · '.join(links)}" if links else "") + "\n")
    if f["kind"] == "chain":
        out.append("| Field | Computes | Our chain | Compared with | Holder |\n|---|---|---|---|---|")
        for r in rows:
            o = r["ours"]
            out.append(f"| {cell(r['field'])} | {cell(r['computes'])} | {o['length']} = {o['S']}S + {o['M']}M | {cell(r['compared_with'])} | {status(r)} |")
    else:
        out.append("| Target | Our circuits | Compared with | Holder |\n|---|---|---|---|")
        for r in rows:
            t = cell(r["target"])
            if r.get("commit"): t = f"[{t}](https://github.com/verifyhash/{r['release']}/tree/{r['commit']})"
            pts = "<br>".join(cell(p) for p in r.get("points") or []) or cell(r["ours"])
            out.append(f"| {t} | {pts} | {cmp_(r)} | {status(r)} |")

out.append("\n## License\n\nMIT (see LICENSE). The chains and circuits themselves are in their own repositories, each with its own license and verifier.\n")
open(os.path.join(HERE, "README.md"), "w", encoding="utf-8").write("\n".join(out))
print("README.md:", dict(held=held, first=first, others=dict(others), chains=n_ch, circuits=n_ci))
