"""Keep the user's answers about look and venue in one file per paper, so they are asked once and confirmed after that.
  python style_profile.py show  [PROFILE.json]          print the saved answers, or say that none are saved
  python style_profile.py save  PROFILE.json key=value ...   add or change answers
  python style_profile.py missing [PROFILE.json]        list the questions not answered yet
Keys: references (files the user dropped in), likes (what they like in them), theme (bundled name or a theme JSON path),
colours (hex list they gave), font, venue (nature/ieee/miccai/icdar/iccv/... as in venues.json), width_in, panel_tags (a or A), grayscale (yes/no),
density (airy/balanced/dense), block_style (filled/outlined), corners (square/rounded), arrows (thin/block), language,
avoid (things they dislike), text_pt (the user's own text size when it differs from the venue), content_source
(paper+code / paper / description / none), images (own / search-open / schematic / placeholder), criteria (the numbered
list of what the user asked for, checked in review round 3), source (asked / default-unattended).
A profile records what the user said; never fill a key with a guess. Venue details (font, panel tags, sizes) default
from venues.json and are confirmed in one line, so they are not separate questions."""
import json, sys
from pathlib import Path
REQUIRED = ["references", "theme", "venue", "width_in", "content_source", "images", "avoid"]
QUESTION = dict(
    references="Which figures do you like the look of? Drop in one to three (any paper, poster or your own).",
    likes="What do you like in each: colours, density, block style, arrows, typography?",
    theme="Which colours: your own hex values or palette, the colours of a reference, or one of the bundled themes?",
    font="Which font does the paper body use, and should the figure match it or use a sans-serif?",
    venue="Which venue or journal, and is it print, screen or both?",
    width_in="How wide will the figure be in the paper (one column, two columns, or inches)?",
    panel_tags="Panel tags as a, b, c or A, B, C, or (a), (b), (c)?",
    grayscale="Must it survive greyscale printing or colour-blind reading?",
    density="Airy, balanced or dense?",
    block_style="Filled blocks or outlined blocks; square or rounded corners?",
    avoid="Anything you dislike and want avoided (icons, gradients, a colour, dashed frames)?",
    content_source="What can you share about the method: the paper, a description, the codebase (config, model, training script)?",
    images="Real images in the figure: your own, open-licensed ones I search for, a schematic, or placeholders to confirm later?",
    text_pt="Text size: the venue's (Nature 5-7 pt, IEEE about 9-10 pt, MICCAI/ICDAR at least 6 pt, ICCV close to the body text) or larger?",
    criteria="Anything else the figure must do or must not do?")


def missing(prof):
    """Required keys still unanswered. 'references' counts as answered when the user picked a style card or a bundled theme."""
    return [k for k in REQUIRED if not prof.get(k) and not (k == "references" and prof.get("theme"))]


def load(p): return json.loads(Path(p).read_text()) if p and Path(p).exists() else {}


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"; path = sys.argv[2] if len(sys.argv) > 2 else "figure_profile.json"; prof = load(path)
    if cmd == "save":
        for kv in sys.argv[3:]:
            k, _, v = kv.partition("="); prof[k.strip()] = v.strip()
        Path(path).write_text(json.dumps(prof, indent=2, ensure_ascii=False)); print("saved", path)
    if cmd in ("show", "save"):
        if not prof: print("no saved answers: ask the user (references/intake-ask-first.md) before drawing"); return
        for k, v in prof.items(): print(f"  {k}: {v}")
    miss = missing(prof)
    if cmd in ("missing", "show", "save") and miss:
        print("\nnot answered yet, ask before drawing:")
        for k in miss: print(f"  - {QUESTION[k]}")
    elif cmd == "missing": print("every question is answered; confirm the profile with the user in one line and go on")


if __name__ == "__main__":
    main()
