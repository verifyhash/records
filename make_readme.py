#!/usr/bin/env python3
"""Regenerate README.md from records.json, so the counts and tables never disagree with the data."""
import json, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
db = json.load(open(os.path.join(HERE, "records.json"), encoding="utf-8"))
R, F = db["records"], db["families"]
st = collections.Counter(r["standing"] for r in R)
held = st["listed-best"] + st["ahead"]
first = st["first-published"]
others = collections.Counter(r["holder"].split(" (")[0] for r in R if r["standing"] in ("listed-other", "others-only", "other-public"))
n_ch = sum(r["kind"] == "addition-chain" and r["ours"] is not None for r in R)
n_ci = sum(r["kind"] != "addition-chain" for r in R)
AC = db["sources"]["additionchains"]["url"]

def cell(s): return str(s).replace("|", "\\|").replace("\n", " ")

def fmtn(x, unit=""):
    if isinstance(x, int): return f"{x:,}"
    if unit == "radius": return f"{x:.12f}"
    return f"{x:g}"

def ratio(b, a, higher=False):
    x = (a / b) if higher else (b / a)
    if round(x, 2) != 1.0: return f"{x:.2f}×"
    if round(x, 3) != 1.0: return f"{x:.3f}×"
    if round(x, 4) != 1.0: return f"{x:.4f}×"
    return f"{x:.3f}×"

def gain(b, a, unit, higher=False):
    if higher:
        pct = (a - b) / b * 100
        if unit == "radius":
            delta = a - b
            if pct >= 0.01:
                p = f"{pct:.1f}" if pct >= 1 else f"{pct:.2f}"
                return f"{fmtn(b, unit)} → {fmtn(a, unit)} {unit}: +{delta:.3e} (+{p}%, {ratio(b, a, True)})"
            return f"{fmtn(b, unit)} → {fmtn(a, unit)} {unit}: +{delta:.3e} larger"
        p = f"{pct:.1f}" if pct >= 1 else f"{pct:.2f}"
        word = "higher" if unit in ("d", "length N") else "more"
        return f"{fmtn(b, unit)} → {fmtn(a, unit)} {unit}: +{p}% {word}, {ratio(b, a, True)}"
    pct = (b - a) / b * 100
    return f"{fmtn(b, unit)} → {fmtn(a, unit)} {unit}: " + (f"{pct:.1f}" if pct >= 1 else f"{pct:.2f}") + f"% fewer, {ratio(b, a)}"

def tree_url(r):
    sub = "/" + r["subdir"].strip("/") if r.get("subdir") else ""
    return f"https://github.com/verifyhash/{r['release']}/tree/{r['commit']}{sub}"

def status(r):
    s = r["standing"]
    if s == "listed-best":
        p = r["previous_best"]; d = r["ours"]["length"] - p["length"]
        vs = f"[{p['by']}]({p['src']})" if p.get("src") else p["by"]
        pr = r["proof"]; gp = f" · [Proof: VerifyHash](https://github.com/verifyhash/{pr['repo']}/blob/{pr['commit']}/{pr['file']})"
        if d < 0: return f"**VerifyHash**: {gain(p['length'], r['ours']['length'], 'steps')} (vs {vs}){gp}"
        cb, ca = 0.8 * p["S"] + p["M"], 0.8 * r["ours"]["S"] + r["ours"]["M"]
        return f"**VerifyHash**: cost {cb:.1f} → {ca:.1f}: {(cb - ca) / cb * 100:.2f}% lower, {ratio(cb, ca)}, same length (vs {vs}){gp}"
    if s == "other-public":
        b = r["better"]
        if r.get("kind") != "addition-chain":
            src = f" ([source]({b['url']}))" if b.get("url") else ""
            pr = f" · [Proof: {b['name']}]({b['file']})" if b.get("file") else ""
            return f"**{b['name']}**: {cell(b.get('summary') or b.get('where') or 'verified better result')}{src}{pr}"
        return f"**{b['name']}**: {r['ours']['length']} → {b['length']} steps: {(r['ours']['length'] - b['length']) / r['ours']['length'] * 100:.2f}% fewer, {ratio(r['ours']['length'], b['length'])} (vs VerifyHash; [open pull request]({b['url']}), not listed at additionchains.com) · [Proof: {b['name']}]({b['file']})"
    if s in ("listed-other", "others-only"):
        if r.get("kind") != "addition-chain":
            b = r.get("better") or {}
            name = b.get("name") or r.get("holder") or "External"
            src = f" ([source]({b['url']}))" if b.get("url") else ""
            pr = f" · [Proof: {name}]({b['file']})" if b.get("file") else ""
            return f"**{name}**: {cell(b.get('summary') or b.get('where') or 'published best')}{src}{pr}"
        l = r["listed"]; pr = f" · [Proof: {l['name'].split(' (')[0]}](https://additionchains.com/{l['file']})" if l.get("file") else ""
        return f"**{l['name']}**: {l['length']} = {l['S']}S + {l['M']}M" + pr
    if s == "ahead":
        h = r["headline"]; unit = "levels" if h["metric"] == "depth" else h["metric"]
        higher = bool(h.get("higher")) or (h["after"] > h["before"])
        gp = f" · [Proof: VerifyHash]({tree_url(r)})" if r.get("commit") else ""
        dp = f" · [DOI](https://doi.org/{r['doi']})" if r.get("doi") else ""
        return f"**VerifyHash**: {gain(h['before'], h['after'], unit, higher=higher)} (vs [{h['by']}]({h['src']}){', ' + h['note'] if h['note'] else ''}){gp}{dp}"
    if s == "first-published":
        gp = f" · [Proof: VerifyHash]({tree_url(r)})" if r.get("commit") else ""
        dp = f" · [DOI](https://doi.org/{r['doi']})" if r.get("doi") else ""
        return f"**VerifyHash**, first published (no comparable result found){gp}{dp}"
    return "listed, not a record"

def cmp_(r):
    c = r["compared_with"]
    if isinstance(c, str): return cell(c)
    return "<br>".join(cell(x["text"]) + (" *(counted by us)*" if x.get("recounted") else " *(as published)*") for x in c) or "—"

out = [f"""# VerifyHash records

Everything [VerifyHash](https://verifyhash.com/research/) has published (addition chains, Boolean circuits, codes, designs and packings), with who holds the best result we know of for each one.

- **{held + first} best known by VerifyHash**, of which **{held} beat a published result**: {st['listed-best']} addition chains where ours is the entry listed at [additionchains.com]({AC}) and we know of nothing shorter, and {st['ahead']} other targets where no published result we found beats ours.
  The other **{first} are first published**: targets with no comparable published construction we could find, so ours is the best known until an earlier or better one turns up.
- **{sum(others.values())} held by others**: {', '.join(f'{n} ({c})' for n, c in others.most_common())}. That is {st['listed-other']} rows where a shorter chain was listed after ours, {st['other-public']} where a better result is public elsewhere, and {st['others-only']} rows held by others with no VerifyHash entry.
- {n_ch} addition chains and {n_ci} other targets in total. Records last updated {db['updated']}.

The same data drives https://verifyhash.com/research/ (also served as [records.json](https://verifyhash.com/research/records.json)). The result of the daily check is at https://verifyhash.com/research/status.json.

## We can be wrong

These standings are only as good as our search and our counting.

- A shorter chain, smaller circuit or better construction may already exist in a paper, a library or a list we did not find.
- Comparisons marked *as published* quote the number from the source; we did not re-count those constructions ourselves.
- Our own counts can contain mistakes, even though every result was re-checked with a separate evaluator before it was listed here.
- "Held" means "best we know of on the date shown", not a proof that nothing better exists.

Each row reads before → after, then the improvement in percent (or delta) and as a ratio. Circuit/chain rows are operation counts (steps or gates), not measured run times.\n\nEvery result comes with a standalone verifier in its own repository, so you do not have to trust this list: run it. If you know a better result, or find an error here, please [open an issue](https://github.com/verifyhash/records/issues) or write to research@verifyhash.com. We will check it, correct the record and name you as the holder.

## Check a chain yourself

Each chain record has a `proof` entry: the repository, the pinned commit, the steps file (`k i j` per line, meaning a[k] = a[i] + a[j], starting from a[0] = 1), the modulus `m` and a `formula` for the exponent: `m-2`, `m-3`, `(m+1)/4`, `(m-3)/4`, `(m+2)/9`, `(m-7)/9`, `(2m+1)/9`, `(m-4)/9`, `t` = (T - 1)/2 where m - 1 = 2^s * T with T odd, or `invK` = K^-1 mod (m - 1). Replay the steps, count i = j as a squaring and anything else as a multiplication, and compare the last value with the formula. The [results page](https://verifyhash.com/research/) does exactly this in your browser, and also accepts a pasted chain (for example the one listed at additionchains.com) to compare it with ours.

## How it is kept up to date

- `check.py` fetches additionchains.com/LargeChains.html **once a day** (a conditional GET; nothing else is fetched and visitors cannot trigger fetches), compares every row that carries a VerifyHash chain with `records.json` and writes `out/status.json`. `parse_ac.py` reads the rows.
- The check **never edits `records.json`**. A change is shown as "being verified" until we have re-run the verifier on the new chain; only then is `records.json` updated here and on the site.
- Non-chain standings have no single public list to watch. They are as checked on the date in each record and are re-checked by hand when we publish something new or learn of a better result.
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
            ours = f"{o['length']} = {o['S']}S + {o['M']}M" if o else "—"
            out.append(f"| {cell(r['field'])} | {cell(r['computes'])} | {ours} | {cell(r.get('compared_with') or '—')} | {status(r)} |")
    else:
        col2 = "Our circuits" if f["kind"] == "circuit" else "Our result"
        out.append(f"| Target | {col2} | Compared with | Holder |\n|---|---|---|---|")
        for r in rows:
            t = cell(r["target"])
            if r.get("commit"): t = f"[{t}]({tree_url(r)})"
            pts = "<br>".join(cell(p) for p in r.get("points") or []) or (cell(r["ours"]) if r.get("ours") else "—")
            out.append(f"| {t} | {pts} | {cmp_(r)} | {status(r)} |")

out.append("\n## License\n\nMIT (see LICENSE). The chains, circuits and constructions themselves are in their own repositories, each with its own license and verifier.\n")
open(os.path.join(HERE, "README.md"), "w", encoding="utf-8").write("\n".join(out))
print("README.md:", dict(held=held, first=first, others=dict(others), chains=n_ch, other_targets=n_ci))
