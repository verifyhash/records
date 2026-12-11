#!/usr/bin/env python3
"""Daily records check for verifyhash.com (one fetch per day for all records).

Reads records.json (our verified state), fetches additionchains.com/LargeChains.html once
(conditional GET), and writes:
  out/status.json   public: counts, who holds what, last check, unverified changes
  out/targets.md    internal: what others hold / what to try next
  out/ALERT         present only when a NEW change appeared (wrapper pushes it, then deletes it)
records.json is never changed here: a change stays 'being verified' until a person re-runs the
verifier and updates records.json by hand.
"""
import json, os, sys, time, urllib.request, urllib.error, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from parse_ac import parse, parse_others
OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
URL = "https://additionchains.com/LargeChains.html"
UA = "verifyhash-records-check/1.0 (+https://verifyhash.com/research/)"
now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

def fetch():
    meta_p, page_p = os.path.join(OUT, "ac.meta.json"), os.path.join(OUT, "ac.html")
    meta = json.load(open(meta_p)) if os.path.exists(meta_p) and os.path.exists(page_p) else {}
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    if meta.get("etag"): req.add_header("If-None-Match", meta["etag"])
    if meta.get("last_modified"): req.add_header("If-Modified-Since", meta["last_modified"])
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read().decode("utf-8", "replace")
            open(page_p, "w", encoding="utf-8").write(body)
            json.dump(dict(etag=r.headers.get("ETag"), last_modified=r.headers.get("Last-Modified"), fetched=now), open(meta_p, "w"))
            return body, 200
    except urllib.error.HTTPError as e:
        if e.code == 304: return open(page_p, encoding="utf-8").read(), 304
        raise

def main():
    db = json.load(open(os.path.join(HERE, "records.json"), encoding="utf-8"))
    recs = db["records"]
    allch = [r for r in recs if r["kind"] == "addition-chain"]
    chains = [r for r in allch if r.get("standing") != "others-only"]
    open_rows = [r for r in allch if r.get("standing") == "others-only"]
    prev_p = os.path.join(OUT, "status.json")
    prev = json.load(open(prev_p)) if os.path.exists(prev_p) else {}
    st = dict(schema=1, checked_at=now, source=URL, records_updated=db["updated"])
    changes, error = [], None
    try:
        if os.environ.get("VH_AC_FILE"): page, code = open(os.environ["VH_AC_FILE"], encoding="utf-8").read(), "test"
        else: page, code = fetch()
        st["http"] = code
        live = {r["our_file"]: r for r in parse(page)}
        if len(live) < 0.8 * len(chains):
            raise RuntimeError(f"only {len(live)} of {len(chains)} rows found: page layout changed?")
        known = {r["source_key"] for r in chains}
        for f in sorted(set(live) - known):
            changes.append(dict(id=f, kind="new-listing", now=f"{live[f]['holder']} {live[f]['length']}"))
        for r in chains:
            L, want = live.get(r["source_key"]), r["listed"]
            if L is None:
                changes.append(dict(id=r["id"], kind="missing", was=f"{want['name']} {want['length']}")); continue
            if want["name"] == "VerifyHash":
                if not L["ours_listed"] or L["length"] != r["ours"]["length"]:
                    changes.append(dict(id=r["id"], kind="ours-replaced", was=f"VerifyHash {r['ours']['length']}",
                                        now=f"{L['holder']} {L['length']} ({L['sm']})"))
            elif L["ours_listed"]:
                changes.append(dict(id=r["id"], kind="ours-listed-again", now=f"VerifyHash {L['length']}"))
            elif L["length"] != want["length"]:
                changes.append(dict(id=r["id"], kind="holder-changed", was=f"{want['name']} {want['length']}",
                                    now=f"{L['holder']} {L['length']} ({L['sm']})"))
        oth = parse_others(page)
        for r in open_rows:
            L, want = oth.get(r["source_key"]), r["listed"]
            if L is None:
                if r["source_key"] not in {x["label"].split(" | ")[0] for x in live.values()}:
                    changes.append(dict(id=r["id"], kind="missing", was=f"{want['name']} {want['length']}"))
                continue
            if L["length"] != want["length"] or want["name"] not in L["holder"]:
                changes.append(dict(id=r["id"], kind="holder-changed", was=f"{want['name']} {want['length']}",
                                    now=f"{L['holder']} {L['length']} ({L['sm']})"))
    except Exception as e:
        error = f"{type(e).__name__}: {e}"
    # keep the first-seen date of a change across days
    seen = {(c["id"], c["kind"], c.get("now")): c.get("first_seen") for c in prev.get("changes", [])}
    fresh = []
    for c in changes:
        k = (c["id"], c["kind"], c.get("now"))
        c["first_seen"] = seen.get(k) or now
        if k not in seen: fresh.append(c)
    holders = collections.Counter(r["listed"]["name"] for r in allch)
    stand = collections.Counter(r.get("standing") for r in recs)
    st.update(ok=error is None, error=error,
        counts=dict(held=stand["listed-best"] + stand["ahead"], chains=len(chains), chains_ours_listed=holders["VerifyHash"],
                    chains_others_listed=len(chains) - holders["VerifyHash"], others_only=len(open_rows), circuits_ahead=stand["ahead"],
                    first_published=stand["first-published"], not_a_record=stand["not-a-record"]),
        holders=dict(holders.most_common()),
        changes=changes if error is None else prev.get("changes", []))
    if error: st["last_good_check"] = prev.get("checked_at") if prev.get("ok") else prev.get("last_good_check")
    else: st["last_good_check"] = now
    tmp = prev_p + ".tmp"; json.dump(st, open(tmp, "w", encoding="utf-8"), indent=1, ensure_ascii=False); os.replace(tmp, prev_p)
    # internal solve list: rows others hold (gap to beat), then our ties on length (cost-only edge)
    lines = [f"# What to solve next (generated {now} from records.json + additionchains.com)", "",
             "## Held by others: beat the listed length", "", "| record | ours | listed | gap |", "|---|---|---|---|"]
    others = sorted((r for r in chains if r["listed"]["name"] != "VerifyHash"), key=lambda r: r["ours"]["length"] - r["listed"]["length"])
    for r in others:
        lines.append(f"| {r['id']} | {r['ours']['length']} | {r['listed']['length']} ({r['listed']['name']}) | {r['ours']['length'] - r['listed']['length']} |")
    lines += ["", "## Listed by others, no chain from us yet", "", "| record | listed |", "|---|---|"]
    lines += [f"| {r['id']} ({r['computes']}) | {r['listed']['length']} = {r['listed']['S']}S + {r['listed']['M']}M ({r['listed']['name']}) |"
              for r in sorted(open_rows, key=lambda r: r["listed"]["length"])]
    lines += ["", "## Unverified changes from the daily check", ""]
    lines += [f"- {c['kind']}: {c['id']} was {c.get('was','-')} now {c.get('now','-')} (seen {c['first_seen']})" for c in st["changes"]] or ["- none"]
    if error: lines += ["", f"**Check failed:** {error}"]
    open(os.path.join(OUT, "targets.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    if fresh or (error and prev.get("ok", True)):
        msg = "; ".join(f"{c['kind']} {c['id']}: {c.get('now', c.get('was'))}" for c in fresh) or f"check failed: {error}"
        open(os.path.join(OUT, "ALERT"), "w", encoding="utf-8").write(msg[:400])
    print(now, "ok" if not error else error, st["counts"], len(st["changes"]), "changes", len(fresh), "new")

if __name__ == "__main__":
    main()
