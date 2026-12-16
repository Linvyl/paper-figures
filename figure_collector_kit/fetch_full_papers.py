#!/usr/bin/env python3
"""Download the full text (PDF and JATS XML) of a sample of the articles collect_oa_figures.py already took figures from.

    python fetch_full_papers.py figs_medical_ai --per-group 25
    python fetch_full_papers.py figs_medical_ai --pmcids PMC123,PMC456      # a hand-picked list

Picks articles from figs_medical_ai/metadata.csv (so every one has at least one method or overview figure),
round-robin over journals so one journal does not fill the sample, newest first. Files come from NCBI's PMC Open
Access dataset on AWS (public bucket pmc-oa-opendata); no publisher site and no Europe PMC call is made.
Writes figs_medical_ai/papers/<group>_<pmcid>.pdf and .xml, and papers.csv (article, journal, year, licence, files).
Every article in metadata.csv is open access under CC BY or CC0: keep the folder private, credit when reusing."""
import argparse, csv, re, time, urllib.parse, urllib.request
from collections import defaultdict
from pathlib import Path

S3 = "https://pmc-oa-opendata.s3.amazonaws.com"


def get(url, binary=True, tries=4):
    req = urllib.request.Request(url, headers={"User-Agent": "figure-style-survey/1.0"})
    for k in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                d = r.read(); return d if binary else d.decode("utf-8", "replace")
        except Exception as e:
            if k == tries - 1 or getattr(e, "code", 500) in (403, 404): raise
            time.sleep(2 + 3 * k)


def latest_files(pmcid):
    """{'.pdf': key, '.xml': key} for the newest version of the article in the bucket."""
    x = get(f"{S3}/?list-type=2&prefix={pmcid}.&max-keys=1000", binary=False)
    keys = re.findall(r"<Key>([^<]+)</Key>", x)
    ver = lambda k: int(re.match(r"PMC\d+\.(\d+)/", k).group(1)) if re.match(r"PMC\d+\.(\d+)/", k) else 0
    out = {}
    for k in sorted(keys, key=ver):
        for ext in (".pdf", ".xml"):
            if k.endswith(f".{ver(k)}{ext}") and Path(k).name.startswith(pmcid): out[ext] = k
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", help="output folder of collect_oa_figures.py (holds metadata.csv)")
    ap.add_argument("--per-group", type=int, default=25)
    ap.add_argument("--pmcids", default="", help="comma-separated PMC ids to fetch (for a hand-picked list); --per-group is then ignored"); ap.add_argument("--delay", type=float, default=0.3)
    a = ap.parse_args(); root = Path(a.folder); dst = root / "papers"; dst.mkdir(exist_ok=True)
    arts = {}
    for r in csv.DictReader(open(root / "metadata.csv", encoding="utf-8")): arts.setdefault(r["pmcid"], r)
    done = {r["pmcid"] for r in csv.DictReader(open(dst / "papers.csv", encoding="utf-8"))} if (dst / "papers.csv").exists() else set()
    rows = []
    if a.pmcids:
        want = [p.strip() for p in a.pmcids.split(",") if p.strip()]
        arts = {p: arts[p] for p in want if p in arts}; a.per_group = len(want)
    for g in sorted({r["group"] for r in arts.values()}):
        by_j = defaultdict(list)
        for r in sorted((r for r in arts.values() if r["group"] == g), key=lambda r: r["year"], reverse=True): by_j[r["journal"]].append(r)
        queue = []
        while any(by_j.values()):                      # round-robin over journals
            for j in sorted(by_j): queue += [by_j[j].pop(0)] if by_j[j] else []
        got = sum(1 for p in done if arts.get(p, {}).get("group") == g)
        for r in queue:
            if got >= a.per_group: break
            if r["pmcid"] in done: continue
            try:
                files = latest_files(r["pmcid"])
                if ".pdf" not in files: print(f"  {r['pmcid']}: no PDF in the dataset, skipped"); continue
                saved = []
                for ext, key in files.items():
                    fn = f"{g}_{r['pmcid']}{ext}"; (dst / fn).write_bytes(get(f"{S3}/{urllib.parse.quote(key)}")); saved.append(fn); time.sleep(a.delay)
            except Exception as e:
                print(f"  {r['pmcid']}: {e}"); continue
            got += 1; print(f"[{g}] {got}/{a.per_group} {r['journal']} {r['year']}: {r['title'][:70]}")
            rows.append(dict(group=g, pmcid=r["pmcid"], journal=r["journal"], year=r["year"], title=r["title"], licence=r["licence"][:80],
                             source=r["source"], files=" ".join(saved)))
    if rows:
        new = not (dst / "papers.csv").exists()
        with open(dst / "papers.csv", "a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader() if new else None; w.writerows(rows)
    print(f"\n{len(rows)} papers saved in {dst}")


if __name__ == "__main__":
    main()
