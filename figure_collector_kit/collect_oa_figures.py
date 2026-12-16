#!/usr/bin/env python3
"""Collect figures from OPEN-ACCESS medical-AI papers through the Europe PMC web service, for figure_survey.py.

Run this on a computer with normal internet access (Python 3.8+, no extra packages needed):

    python collect_oa_figures.py --out figs_medical_ai --target 1000
    python figure_survey.py figs_medical_ai/images --out figs_medical_ai/survey --label "medical AI, Nature and IEEE open access"

What it does
  1. Searches Europe PMC for open-access research articles on AI in medicine in the journals listed in JOURNALS,
     with a CC BY (or CC0) licence, newest first.
  2. Reads each article's full-text XML and keeps the figures whose caption suggests a method, overview, pipeline,
     architecture, framework, workflow or study-design figure (use --all-figures to keep every figure).
  3. Downloads those figure images and writes metadata.csv: one row per figure with the article id, journal, year,
     licence, figure label, caption, image address and local file name.

Rules it follows
  - Open-access articles with a reuse licence only. Nothing behind a paywall is touched, and publisher sites
    (nature.com, ieeexplore.ieee.org) are never contacted: IEEE Xplore's terms forbid systematic downloading.
  - At most a few requests per second (--delay), with a contact address in the User-Agent if you pass --email.
  - The collection is for measuring and studying. Keep it private; do not redistribute the images. Reuse of any single
    figure needs the credit its licence asks for (see metadata.csv).

Status: the search call and its response fields were checked against the live service on 16 Dec 2026. The full-text
and image downloads could not be run where this was written, so the two image routes below are best knowledge:
the script tries one, then the other, and reports how many figures each route delivered. Use --dry-run first."""
import argparse, csv, io, json, re, sys, time, urllib.parse, urllib.request, zipfile
import xml.etree.ElementTree as ET
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path

API = "https://www.ebi.ac.uk/europepmc/webservices/rest"
JOURNALS = {   # Europe PMC journal-title abbreviations; edit freely
    "nature": ["Nat Med", "Nat Commun", "NPJ Digit Med", "Nat Biomed Eng", "Nat Mach Intell", "Sci Rep", "Commun Med (Lond)", "Nat Methods"],
    "nature_top": ["Nat Med", "Nat Biomed Eng"],
    "ieee": ["IEEE J Biomed Health Inform", "IEEE Trans Med Imaging", "IEEE J Transl Eng Health Med", "IEEE Access", "IEEE Trans Biomed Eng",
             "IEEE Open J Eng Med Biol", "IEEE Trans Neural Syst Rehabil Eng"],
}
TOPIC = ('TITLE_ABS:("deep learning" OR "machine learning" OR "artificial intelligence" OR "neural network" OR "foundation model" OR "vision-language")'
         ' AND TITLE_ABS:(medical OR clinical OR patient OR patients OR surgery OR surgical OR radiology OR pathology OR diagnosis OR disease)')
# TITLE_ABS: terms must be in the title or abstract; a plain search also matches the body and reference list, which lets in unrelated papers
KEEP = re.compile(r"overview|pipeline|architecture|framework|workflow|flow ?chart|flow diagram|study design|schematic|"
                  r"illustration of (the|our)|proposed (method|model|network|approach)|model structure|network structure", re.I)
CHART = re.compile(r"\broc\b|auroc|auprc|precision[- ]recall|bar (plot|chart|graph)|box ?plot|violin|scatter|kaplan|survival|calibration|"
                   r"confusion matri|forest plot|bland[- ]altman|histogram|heat ?map|t-?sne|umap|shap|decision curve|performance|"
                   r"accuracy|correlation|distribution|curves?\b|comparison of", re.I)
XLINK = "{http://www.w3.org/1999/xlink}href"


def get(url, email, binary=False, tries=6, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": f"figure-style-survey/1.0 ({email or 'no-contact-given'})"})
    for k in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read(); return data if binary else data.decode("utf-8", "replace")
        except Exception as e:
            if k == tries - 1 or getattr(e, "code", 500) in (400, 403, 404): raise
            time.sleep(2 + 3 * k)          # Europe PMC answers 503 now and then: wait and try again


def build_query(journals, year_from, licence=True):
    js = " OR ".join(f'JOURNAL:"{j}"' for j in journals)
    q = f"({js}) AND {TOPIC} AND OPEN_ACCESS:Y AND HAS_FT:Y AND PUB_TYPE:\"research-article\" AND PUB_YEAR:[{year_from} TO 2100]"
    if licence: q += ' AND (LICENSE:"cc by" OR LICENSE:"cc0")'
    return q


def search(query, email, delay, limit):
    """Yield result dicts (id, pmcid, journalTitle, pubYear, title, ...) newest first."""
    cursor, seen = "*", 0
    while seen < limit:
        url = f"{API}/search?" + urllib.parse.urlencode(dict(query=query, format="json", resultType="lite", pageSize=100, cursorMark=cursor, sort="P_PDATE_D desc"))
        js = json.loads(get(url, email)); res = js.get("resultList", {}).get("result", [])
        if not res: return
        for r in res:
            if r.get("pmcid"): seen += 1; yield r
        nxt = js.get("nextCursorMark")
        if not nxt or nxt == cursor: return
        cursor = nxt; time.sleep(delay)


def text_of(el): return re.sub(r"\s+", " ", " ".join(el.itertext())).strip() if el is not None else ""


def figures_in(xml_text):
    """[(label, caption, href)] for every <fig> of a JATS full text; licence string as second return value."""
    root = ET.fromstring(xml_text.encode("utf-8")); figs = []
    for fig in root.iter("fig"):
        g = fig.find(".//graphic"); href = g.get(XLINK) if g is not None else None
        if href: figs.append((text_of(fig.find("label")), text_of(fig.find("caption")), href))
    lic = ""
    for l in root.iter("license"):
        lic = (l.get(XLINK) or "") or text_of(l)[:120]; break
    return figs, lic


IMG_EXT = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".tif", ".tiff")
S3 = "https://pmc-oa-opendata.s3.amazonaws.com"


def is_image(data):
    return data[:3] in (b"\xff\xd8\xff", b"GIF") or data[:4] in (b"\x89PNG", b"II*\x00", b"MM\x00*") or (data[:4] == b"RIFF" and data[8:12] == b"WEBP")


def s3_index(pmcid, email):
    """{image stem: key, 'xml': key} for the newest version of an article in NCBI's PMC Open Access dataset on AWS
    (public bucket pmc-oa-opendata). Much faster than Europe PMC's fullTextXML, which takes 7 to 18 s and sometimes 503s."""
    idx = {}
    try:
        x = get(f"{S3}/?list-type=2&prefix={pmcid}.&max-keys=1000", email, tries=3)
        ver = lambda k: int(re.match(r"PMC\d+\.(\d+)", k).group(1)) if re.match(r"PMC\d+\.(\d+)", k) else 0
        for key in sorted(re.findall(r"<Key>([^<]+)</Key>", x), key=ver):     # later versions overwrite earlier ones
            if key.lower().endswith(IMG_EXT): idx[Path(key).stem.lower()] = key
            elif key.endswith(f"{pmcid}.{ver(key)}.xml"): idx["xml"] = key
    except Exception: pass
    return idx


def image_from_s3(pmcid, href, email, idx):
    """Route 1: the figure file in the AWS dataset. europepmc.org/articles/.../bin/ is not used: it sits behind a
    Cloudflare bot check that answers 403."""
    key = idx.get(Path(href.rsplit("/", 1)[-1]).stem.lower())
    if not key: return None, None
    try:
        data = get(f"{S3}/{urllib.parse.quote(key)}", email, binary=True, tries=3)
        return (data, Path(key).name) if is_image(data) else (None, None)
    except Exception: return None, None


def images_from_zip(pmcid, email, cache):
    """Route 2 (fallback, slow: the bundle holds the supplementary data too): the article's file bundle from the supplementaryFiles service, fetched once per article."""
    if pmcid not in cache:
        cache[pmcid] = {}
        try:
            z = zipfile.ZipFile(io.BytesIO(get(f"{API}/{pmcid}/supplementaryFiles?includeInlineImage=true", email, binary=True, tries=2, timeout=300)))
            for n in z.namelist():
                if n.lower().endswith(IMG_EXT): cache[pmcid][Path(n).stem.lower()] = (n, z.read(n))
        except Exception: pass
    return cache[pmcid]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="figs_medical_ai"); ap.add_argument("--target", type=int, default=1000, help="figures to collect in total")
    ap.add_argument("--groups", default="nature,ieee", help="keys of JOURNALS to use; the target is split evenly between them")
    ap.add_argument("--year-from", type=int, default=2021); ap.add_argument("--per-article", type=int, default=2, help="most figures kept from one article")
    ap.add_argument("--charts", action="store_true", help="keep chart and results figures instead of method figures")
    ap.add_argument("--exclude", default="", help="metadata.csv files whose figures (article + label) are skipped, comma-separated")
    ap.add_argument("--all-figures", action="store_true", help="keep every figure, not only method and overview figures")
    ap.add_argument("--delay", type=float, default=0.4, help="seconds between requests"); ap.add_argument("--email", default="", help="contact address for the User-Agent")
    ap.add_argument("--any-licence", action="store_true", help="do not require CC BY or CC0 (open access only)")
    ap.add_argument("--workers", type=int, default=4, help="articles processed at the same time")
    ap.add_argument("--zip-fallback", action="store_true", help="when a figure is missing from the AWS dataset, try Europe PMC's file bundle (slow)")
    ap.add_argument("--dry-run", action="store_true", help="search and count only; download nothing")
    a = ap.parse_args(); out = Path(a.out); img = out / "images"; img.mkdir(parents=True, exist_ok=True)
    groups = [g for g in a.groups.split(",") if g in JOURNALS]; share = a.target // max(len(groups), 1)
    stats = dict(s3=0, zip=0, missed=0, articles=0)
    meta = out / "metadata.csv"; fields = ["group", "pmcid", "journal", "year", "title", "licence", "label", "caption", "source", "file"]
    done = {r["pmcid"] for r in csv.DictReader(open(meta, encoding="utf-8"))} if meta.exists() else set()
    skip = {(r["pmcid"], r["label"]) for m in a.exclude.split(",") if m for r in csv.DictReader(open(m, encoding="utf-8"))}
    if not meta.exists() and not a.dry_run:
        with open(meta, "w", newline="", encoding="utf-8") as f: csv.DictWriter(f, fieldnames=fields).writeheader()

    def article(g, r):
        """Read one article and fetch its kept figures. Returns [(file name, bytes, metadata row, route)] and misses."""
        pmcid = r["pmcid"]; idx = s3_index(pmcid, a.email); xml = None
        if idx.get("xml"):
            try: xml = get(f"{S3}/{urllib.parse.quote(idx['xml'])}", a.email, tries=3)
            except Exception: pass
        if xml is None:                                   # not in the AWS dataset yet: Europe PMC (slow, sometimes 503)
            try: xml = get(f"{API}/{pmcid}/fullTextXML", a.email)
            except Exception: return None, 0
        try: figs, lic = figures_in(xml)
        except Exception: return None, 0
        pat = CHART if a.charts else KEEP
        kept = [f for f in figs if (a.all_figures or pat.search(f[1])) and (pmcid, f[0]) not in skip][: a.per_article]; res, miss, zc = [], 0, {}
        for label, cap, href in kept:
            data, name = image_from_s3(pmcid, href, a.email, idx); route = "s3"
            if data is None and a.zip_fallback:
                hit = images_from_zip(pmcid, a.email, zc).get(Path(href).stem.lower()); route = "zip"
                if hit: name, data = Path(hit[0]).name, hit[1]
            time.sleep(a.delay)
            if data is None: miss += 1; continue
            fn = f"{g}_{pmcid}_{re.sub(r'[^A-Za-z0-9]+', '', label.replace('Extended Data', 'ED').replace('Supplementary', 'S'))[:16] or Path(name).stem[:24]}{Path(name).suffix.lower() or '.jpg'}"
            res.append((fn, data, dict(group=g, pmcid=pmcid, journal=r.get("journalTitle", ""), year=r.get("pubYear", ""), title=r.get("title", ""), licence=lic,
                                       label=label, caption=cap[:600], source=f"https://europepmc.org/article/PMC/{pmcid}", file=fn), route))
        return res, miss

    for g in groups:
        q = build_query(JOURNALS[g], a.year_from, not a.any_licence); got = 0
        print(f"[{g}] query: {q}")
        if a.dry_run:
            js = json.loads(get(f"{API}/search?" + urllib.parse.urlencode(dict(query=q, format="json", pageSize=1)), a.email)); print(f"[{g}] articles found: {js.get('hitCount')}"); continue
        todo = (r for r in search(q, a.email, a.delay, limit=share * 6) if r["pmcid"] not in done)
        with ThreadPoolExecutor(a.workers) as ex:
            pending = set()
            while got < share:
                while len(pending) < a.workers * 2:
                    r = next(todo, None)
                    if r is None: break
                    pending.add(ex.submit(article, g, r))
                if not pending: break
                fin, pending = wait(pending, return_when=FIRST_COMPLETED)
                for fu in fin:
                    res, miss = fu.result(); stats["missed"] += miss
                    if res is None: continue
                    stats["articles"] += 1; new_rows = []
                    for fn, data, row, route in res:
                        if got >= share: break
                        (img / fn).write_bytes(data); stats[route] += 1; got += 1; new_rows.append(row)
                        if got % 25 == 0: print(f"[{g}] {got}/{share} figures from {stats['articles']} articles", flush=True)
                    with open(meta, "a", newline="", encoding="utf-8") as f: csv.DictWriter(f, fieldnames=fields).writerows(new_rows)
            for fu in pending: fu.cancel()
        print(f"[{g}] collected {got}", flush=True)
    if not a.dry_run:
        print(f"\nfigures saved: {stats['s3'] + stats['zip']} (PMC open data: {stats['s3']}, file bundle: {stats['zip']}); not retrievable: {stats['missed']}; articles read: {stats['articles']}")
        print(f"images in {img}; metadata in {out / 'metadata.csv'}")
        if stats["s3"] + stats["zip"] == 0: print("No image could be downloaded: both image routes failed. Send this output back so the routes can be corrected.")


if __name__ == "__main__":
    main()
