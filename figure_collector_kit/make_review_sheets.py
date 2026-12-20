#!/usr/bin/env python3
"""Contact sheets for the visual review: 12 figures per sheet, each tile labelled with its fid, plus a caption file.

    python make_review_sheets.py venue_library/iccv [--calib 0.1]
    python make_review_sheets.py venue_library/miccai --only-new topup1   # after adding papers: unlabelled figures only

Writes review/sheets/sheet_NNN.jpg and sheet_NNN.txt (fid, label and caption of each tile). Figures marked by the
automatic triage (auto_drop) are left out. With --calib, a random share of the figures is also put on separate
calibration sheets (review/calib/), to be labelled by a different reviewer so agreement can be measured.
"""
import argparse, csv, json, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

TW, TH, COLS, ROWS = 560, 400, 3, 4


def font(size):
    for p in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        try: return ImageFont.truetype(p, size)
        except Exception: pass
    return ImageFont.load_default()


def sheet(rows, base, out_img, out_txt):
    S = Image.new("RGB", (COLS * TW, ROWS * TH), "white"); d = ImageDraw.Draw(S); f = font(20)
    for i, r in enumerate(rows):
        x, y = (i % COLS) * TW, (i // COLS) * TH
        im = Image.open(base / "images" / r["file"]).convert("RGB"); im.thumbnail((TW - 16, TH - 40))
        S.paste(im, (x + (TW - im.width) // 2, y + 34 + (TH - 40 - im.height) // 2))
        d.rectangle([x + 2, y + 2, x + TW - 3, y + TH - 3], outline="#B0B0B0", width=2)
        d.rectangle([x + 2, y + 2, x + 250, y + 30], fill="#1F3A5F"); d.text((x + 10, y + 5), r["fid"], fill="white", font=f)
    S.save(out_img, quality=85)
    with open(out_txt, "w", encoding="utf-8") as t:
        for r in rows:
            t.write(f"{r['fid']} | {r['label']} of paper {r['pid']} ({r['venue'].upper()} {r['year']}) | {r['caption'][:260]}\n")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("base"); ap.add_argument("--calib", type=float, default=0.1)
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--only-new", default=None, metavar="NAME", help="only figures without a label yet; sheets go to review/NAME and review/NAME_calib")
    a = ap.parse_args(); base = Path(a.base)
    rows = [r for r in csv.DictReader(open(base / "index.csv", encoding="utf-8")) if not r["auto_drop"]]
    sd, cd = base / "review" / "sheets", base / "review" / "calib"
    if a.only_new:
        done = set()
        for p in (base / "review").glob("labels_*.jsonl"):
            for ln in p.read_text(encoding="utf-8").splitlines():
                if ln.strip().startswith("{"):
                    try: done.add(json.loads(ln.strip().rstrip(","))["fid"])
                    except (ValueError, KeyError): pass
        rows = [r for r in rows if r["fid"] not in done]
        sd, cd = base / "review" / a.only_new, base / "review" / f"{a.only_new}_calib"
    sd.mkdir(parents=True, exist_ok=True); cd.mkdir(parents=True, exist_ok=True)
    for i in range(0, len(rows), COLS * ROWS):
        n = i // (COLS * ROWS) + 1
        sheet(rows[i:i + COLS * ROWS], base, sd / f"sheet_{n:03d}.jpg", sd / f"sheet_{n:03d}.txt")
    rng = random.Random(a.seed); cal = rng.sample(rows, int(len(rows) * a.calib)); rng.shuffle(cal)
    for i in range(0, len(cal), COLS * ROWS):
        n = i // (COLS * ROWS) + 1
        sheet(cal[i:i + COLS * ROWS], base, cd / f"calib_{n:03d}.jpg", cd / f"calib_{n:03d}.txt")
    print(f"{len(rows)} figures on {len(list(sd.glob('*.jpg')))} sheets; {len(cal)} calibration figures on {len(list(cd.glob('*.jpg')))} sheets")


if __name__ == "__main__":
    main()
