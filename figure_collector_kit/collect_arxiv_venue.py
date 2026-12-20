#!/usr/bin/env python3
"""Collect papers accepted at one venue (MICCAI, ICCV, ICDAR) from their arXiv versions, for a private style survey.

    python collect_arxiv_venue.py --venue iccv --out venue_library/iccv --papers 140
    python collect_arxiv_venue.py --venue miccai --out venue_library/miccai --papers 190 --only-search

What it does
  1. Searches the arXiv API for papers whose comment or journal reference names the venue and a year
     (MICCAI 2023-2025, ICCV 2021/2023/2025, ICDAR 2017-2025: arXiv holds few ICDAR papers). Main-conference papers only:
     comments that say "submitted", "under review" or "workshop" are left out unless they also say accepted.
  2. Samples papers evenly across years (fixed seed), downloads each PDF from export.arxiv.org and reads its
     licence from the arXiv OAI-PMH record. No licence statement means arXiv's default licence.
  3. Writes papers.csv: arXiv id, venue, year, title, comment, licence, PDF file.

Rules kept
  - Only export.arxiv.org is contacted (the address arXiv asks programs to use), one request every 3 seconds.
    Publisher sites (Springer, IEEE Xplore, CVF) are never contacted.
  - The PDFs and figure crops stay on this computer. They are used to measure and label figure style; no image
    is redistributed. The skill keeps only labels, measurements and links.
"""
import argparse, csv, random, re, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

API = "https://export.arxiv.org/api/query"
OAI = "https://export.arxiv.org/oai2"
UA = {"User-Agent": "figure-style-survey/1.0 (private research; low rate)"}
NS = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}

VENUES = {
    "miccai": dict(years=[2023, 2024, 2025], query='co:MICCAI OR jr:MICCAI',
                   names=[r"\bmiccai\b", r"medical image computing and computer[- ]assisted intervention"]),
    "iccv": dict(years=[2021, 2023, 2025], query='co:ICCV OR jr:ICCV',
                 names=[r"\biccv\b", r"international conference on computer vision"]),
    "icdar": dict(years=[2017, 2019, 2021, 2023, 2024, 2025], query='co:ICDAR OR jr:ICDAR',
                  names=[r"\bicdar\b", r"document analysis and recognition"]),
}
NOT_ACCEPTED = re.compile(r"submitted|under review|in review|submission|preprint version of a submission", re.I)
ACCEPTED = re.compile(r"accept|to appear|camera[- ]ready|published|proceedings|oral|poster|spotlight|highlight", re.I)
EXCLUDE = re.compile(r"workshop|challenge|\biccvw\b|tutorial|doctoral consortium|competition", re.I)
_last = [0.0]


def get(url, binary=False, tries=8):
    """One polite GET: at least 3 s after the previous request; retries on 429/503 with the server's Retry-After."""
    for k in range(tries):
        wait = 3.5 - (time.time() - _last[0])
        if wait > 0: time.sleep(wait)
        _last[0] = time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                data = r.read()
                return data if binary else data.decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                time.sleep(max(int(e.headers.get("Retry-After") or 0), 30 * (k + 1)) + 1); continue
            if e.code == 404: return None
            time.sleep(10 * (k + 1))
        except Exception:
            time.sleep(10 * (k + 1))
    return None


def year_of(text, years):
    hits = [int(y) for y in re.findall(r"(20\d\d)", text) if int(y) in years]
    return hits[0] if hits else None


def search(venue, workshops=False):
    v = VENUES[venue]; out = {}
    start = 0
    while True:
        q = urllib.parse.urlencode({"search_query": v["query"], "start": start, "max_results": 200,
                                    "sortBy": "submittedDate", "sortOrder": "descending"})
        xml = get(f"{API}?{q}")
        if not xml: break
        root = ET.fromstring(xml); entries = root.findall("a:entry", NS)
        if not entries: break
        for e in entries:
            pid = re.sub(r"v\d+$", "", e.find("a:id", NS).text.rsplit("/abs/", 1)[-1])
            com = (e.findtext("x:comment", "", NS) or "") + " " + (e.findtext("x:journal_ref", "", NS) or "")
            com = " ".join(com.split())
            low = com.lower()
            if not any(re.search(n, low) for n in v["names"]): continue
            track = "main"
            if EXCLUDE.search(com):
                if not (workshops and re.search(r"workshop", com, re.I)): continue
                track = "workshop"
            if NOT_ACCEPTED.search(com) and not ACCEPTED.search(com): continue
            y = year_of(com, v["years"])
            if not y and re.search(r"accept|to appear|camera", low):              # "accepted at ICDAR" without a year
                py = int((e.findtext("a:published", "", NS) or "0")[:4] or 0)
                y = py if py in v["years"] else None
            if not y: continue
            out[pid] = dict(pid=pid, venue=venue, track=track, year=y, title=" ".join((e.findtext("a:title", "", NS) or "").split()),
                            comment=com[:300], primary=(e.find("x:primary_category", NS).get("term") if e.find("x:primary_category", NS) is not None else ""))
        start += len(entries)
        total = int(root.findtext("{http://a9.com/-/spec/opensearch/1.1/}totalResults") or 0)
        print(f"  searched {start}/{total}, kept {len(out)}", flush=True)
        if start >= total or start >= 10000: break
    return list(out.values())


def licence(pid):
    xml = get(f"{OAI}?verb=GetRecord&identifier=oai:arXiv.org:{pid}&metadataPrefix=arXiv")
    if not xml: return "unknown"
    m = re.search(r"<license>([^<]+)</license>", xml)
    return m.group(1).strip() if m else "arxiv-default (http://arxiv.org/licenses/assumed-1991-2003/ or nonexclusive-distrib)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--venue", required=True, choices=sorted(VENUES))
    ap.add_argument("--out", required=True)
    ap.add_argument("--papers", type=int, default=150, help="papers to download, spread evenly over the years")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--only-search", action="store_true")
    ap.add_argument("--workshops", action="store_true", help="also take the venue's workshop papers (track=workshop), e.g. when arXiv holds too few main-conference papers")
    a = ap.parse_args()
    out = Path(a.out); (out / "pdf").mkdir(parents=True, exist_ok=True)
    cand_f = out / ("candidates_ws.csv" if a.workshops else "candidates.csv")
    if cand_f.exists():
        cands = list(csv.DictReader(open(cand_f, encoding="utf-8")))
    else:
        print(f"searching arXiv for {a.venue} ...", flush=True)
        cands = search(a.venue, a.workshops)
        if not cands: raise SystemExit("search returned nothing (rate limit?); run again later")
        with open(cand_f, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(cands[0])); w.writeheader(); w.writerows(cands)
    by_year = {}
    for c in cands: by_year.setdefault(int(c["year"]), []).append(c)
    print({y: len(v) for y, v in sorted(by_year.items())}, flush=True)
    if a.only_search: return
    rng = random.Random(a.seed)
    for v in by_year.values(): v.sort(key=lambda c: c["pid"]); rng.shuffle(v)
    # round-robin over years so every year is represented equally until one runs out
    order, i = [], 0
    while len(order) < sum(len(v) for v in by_year.values()):
        for y in sorted(by_year):
            if i < len(by_year[y]): order.append(by_year[y][i])
        i += 1
    pf = out / "papers.csv"
    done = {r["pid"]: r for r in csv.DictReader(open(pf, encoding="utf-8"))} if pf.exists() else {}
    rows = list(done.values())
    for c in order:
        if len(rows) >= a.papers: break
        if c["pid"] in done: continue
        fn = out / "pdf" / (c["pid"].replace("/", "_") + ".pdf")
        if not fn.exists():
            data = get(f"https://export.arxiv.org/pdf/{c['pid']}", binary=True)
            if not data or not data.startswith(b"%PDF"):
                print("  no pdf:", c["pid"], flush=True); continue
            fn.write_bytes(data)
        r = dict(c, licence=licence(c["pid"]), pdf=fn.name)
        rows.append(r); done[c["pid"]] = r
        with open(pf, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(dict.fromkeys(k for x in rows for k in x))); w.writeheader(); w.writerows(rows)
        print(f"  {len(rows)}/{a.papers} {c['pid']} {c['year']} {r['licence'][:40]}", flush=True)


if __name__ == "__main__":
    main()
