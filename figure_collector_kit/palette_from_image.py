"""Read the colours of a reference figure the user likes and turn them into a theme.
Usage: python palette_from_image.py REFERENCE.png [--out my_theme.json] [--colors 10]
Prints the dominant colours with their share of the image and writes a theme file that
themes.custom_from_file() and theme_gallery.py accept. The mapping of colours to roles is a first guess:
show the user the preview and let them correct it. Only style is taken from a reference, never its content."""
import argparse, colorsys, json
import numpy as np
from PIL import Image


def dominant_colours(path, colors=10):
    """(background hex, [dict(hex, share, h, l, s), ...]) for an image. The background (most frequent colour)
    and near-white are left out, so small coloured blocks count. Shares are of the remaining pixels."""
    im = Image.open(path).convert("RGB"); im.thumbnail((480, 480)); px = np.asarray(im).reshape(-1, 3).astype(int)
    keys, counts = np.unique(px // 8, axis=0, return_counts=True); bg = keys[counts.argmax()] * 8 + 4
    fg = px[(np.abs(px - bg).sum(axis=1) > 36) & (px.min(axis=1) < 244)]
    if len(fg) < 50: fg = px
    strip = Image.fromarray(fg.astype("uint8").reshape(-1, 1, 3), "RGB")
    q = strip.quantize(colors=max(colors * 3, 24), method=Image.Quantize.FASTOCTREE); pal = q.getpalette(); n = len(fg)
    raw = [[count, np.array(pal[idx * 3: idx * 3 + 3], dtype=float)] for count, idx in sorted(q.getcolors(), reverse=True)]
    merged = []                         # anti-aliasing produces many in-between shades: merge near-identical clusters
    for count, c in raw:
        for m in merged:
            if np.abs(m[1] - c).sum() < 42: m[1] = (m[1] * m[0] + c * count) / (m[0] + count); m[0] += count; break
        else: merged.append([count, c])
    rows = []
    for count, c in sorted(merged, key=lambda m: -m[0])[:colors]:
        if count / n < 0.004: continue
        r, g, b = (int(round(v)) for v in c); h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        rows.append(dict(hex=f"{r:02X}{g:02X}{b:02X}", share=count / n, h=h, l=l, s=s))
    return "".join(f"{int(v):02X}" for v in bg), rows


def roles(bg, rows):
    """First guess at theme roles from dominant colours."""
    ink_c = [c for c in rows if c["l"] < 0.30]; ink = min(ink_c, key=lambda c: c["l"] + c["s"] * 0.1)["hex"] if ink_c else "111111"
    col = sorted((c for c in rows if c["s"] > 0.20 and 0.14 < c["l"] < 0.84 and c["hex"] != ink), key=lambda c: -(c["s"] * (0.3 + c["share"])))
    fills = []
    for c in col:                       # keep colours whose hues differ
        if all(min(abs(c["h"] - f["h"]), 1 - abs(c["h"] - f["h"])) > 0.06 or abs(c["l"] - f["l"]) > 0.25 for f in fills): fills.append(c)
    tints = sorted((c for c in rows if 0.82 <= c["l"] < 0.97 and c["s"] > 0.08), key=lambda c: -c["share"])
    theme = dict(label="From your reference", ink=ink, frame=ink, block_line=ink, arrow=ink)
    if fills:
        mean_h = sum(f["h"] for f in fills) / len(fills)
        acc = max(fills, key=lambda c: min(abs(c["h"] - mean_h), 1 - abs(c["h"] - mean_h))) if len(fills) > 2 else fills[-1]
        rest = [f for f in fills if f is not acc] or fills
        r, g, b = (int(acc["hex"][i:i + 2], 16) for i in (0, 2, 4))
        theme.update(fills=[f["hex"] for f in rest][:4], categorical=[f["hex"] for f in fills][:6], accent=acc["hex"],
                     accent_fill="".join(f"{int(v + (255 - v) * .78):02X}" for v in (r, g, b)))
    if tints: theme.update(soft_fill=tints[0]["hex"])
    v = [int(bg[i:i + 2], 16) for i in (0, 2, 4)]
    if sum(v) < 735 and min(v) > 200: theme.update(panel_fill=bg)
    return theme, bool(fills)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("image"); ap.add_argument("--out", default=None); ap.add_argument("--colors", type=int, default=10)
    a = ap.parse_args()
    bg, rows = dominant_colours(a.image, a.colors)
    print(f"background taken as {bg} and left out")
    print("dominant colours (hex, share of the rest, lightness, saturation):")
    for c in rows: print(f"  {c['hex']}  {c['share'] * 100:5.1f}%  L={c['l']:.2f}  S={c['s']:.2f}")
    theme, ok = roles(bg, rows)
    print("\nfirst guess at the roles (show the preview to the user and correct it with them):")
    print(json.dumps(theme, indent=2))
    if not ok: print("\nno saturated colours found: the reference is close to monochrome; consider the ink-mono theme with its accent changed.")
    if a.out: json.dump(theme, open(a.out, "w"), indent=2); print("wrote", a.out)


if __name__ == "__main__":
    main()
