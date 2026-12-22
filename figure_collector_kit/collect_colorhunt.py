"""Collect colour palettes from Color Hunt (https://colorhunt.co), politely, as references for figure colours.
Uses the same feed the website uses (POST /php/feed.php, allowed by robots.txt), one request every 3 s.
Stores only the four hex codes, the like count, the tags it was found under and the link to the palette page.
Usage: python collect_colorhunt.py OUT.json [--pages 30] [--tag-pages 5]"""
import argparse, json, time, urllib.parse, urllib.request
from pathlib import Path

FEED = "https://colorhunt.co/php/feed.php"
TAGS = ["pastel", "vintage", "retro", "neon", "light", "dark", "warm", "cold", "nature", "earth",
        "sea", "sky", "sunset", "gold", "cream", "coffee"]
UA = "Mozilla/5.0 (compatible; paper-figures palette reference collector)"

def page(step, tag=""):
    data = urllib.parse.urlencode(dict(step=step, sort="popular", tags=tag, timeframe=4000)).encode()
    req = urllib.request.Request(FEED, data=data, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--pages", type=int, default=30)
    ap.add_argument("--tag-pages", type=int, default=5); ap.add_argument("--delay", type=float, default=3.0)
    a = ap.parse_args()
    out = Path(a.out); pal = json.loads(out.read_text()) if out.exists() else {}
    jobs = [("", s) for s in range(a.pages)] + [(t, s) for t in TAGS for s in range(a.tag_pages)]
    for i, (tag, step) in enumerate(jobs):
        try: items = page(step, tag)
        except Exception as e: print("skip", tag, step, e); time.sleep(a.delay * 3); continue
        for it in items:
            c = it["code"]
            if len(c) != 24: continue
            p = pal.setdefault(c, dict(code=c, colors=[c[k:k + 6].upper() for k in range(0, 24, 6)], likes=0, tags=[],
                                       url=f"https://colorhunt.co/palette/{c}", age=it.get("date", "")))
            p["likes"] = max(p["likes"], int(str(it.get("likes", 0)).replace(",", "") or 0))
            if tag and tag not in p["tags"]: p["tags"].append(tag)
        print(f"{i + 1}/{len(jobs)} {tag or 'popular'} step {step}: {len(items)} items, {len(pal)} palettes", flush=True)
        out.write_text(json.dumps(pal, indent=1))
        if not items: continue
        time.sleep(a.delay)

if __name__ == "__main__":
    main()
