"""Example 7 (motivation): the existing approach and the proposed one drawn with the SAME geometry, so the only thing
that differs is the thing the paper changes. The failure is marked where it happens and named in words; the same spot is
marked in the proposed row. Replace every text with the paper's terms; the failure must be one the paper shows evidence for.
Usage: python example_motivation.py OUT_DIR [THEME]"""
import sys
from pathlib import Path
import figkit as kit
from figkit import *
import themes
th = themes.get(sys.argv[2] if len(sys.argv) > 2 else themes.DEFAULT)
kit.scene.clear(); kit.FONT = th.font; kit.LABEL = False
m = lambda s: f"<m>{s}</m>"
def T(x, y, w, t, size=14, align="c", color=None, h=20): return text(x, y, w, h, t, size=size, align=align, color=color or th.ink)
def blk(slot, t, fill=None, line=None, size=15):
    fill = fill or th.block_fill
    return box(*slot, t, fill=fill, line=line or th.block_line, lw=th.lw_block, r=th.radius, size=size, color=themes.text_on(fill, th))
def ph(x, y, w, h, t="image"): return box(x, y, w, h, t, fill="FFFFFF", line=th.muted, lw=1, size=12, color=th.muted, name="image placeholder")
def flow(a, b, **k): return connect(a, b, color=th.arrow, lw=th.lw_arrow, name="data flow", **k)

W, H = 900, 372
def rowpanel(y, tag, title, mid_text, mid_fill, mid_line, note, ok):
    box(6, y, W - 12, 172, fill=th.panel_fill, line=th.frame, lw=th.lw_frame, r=8, dash=th.dash_frames, name="panel frame")
    T(22, y + 10, 500, f"<b>{tag}</b>  {title}", size=16, align="l", h=22)
    r = row(40, y + 52, [150, 170, 190, 150], 64, gap=40)
    a = blk(r[0], "Input", fill=th.soft_fill); b = blk(r[1], "Shared step"); c = blk(r[2], mid_text, fill=mid_fill, line=mid_line); d = blk(r[3], "Output", fill=th.soft_fill)
    for p, q in ((a, b), (b, c), (c, d)): flow(p, q)
    T(r[2][0] - 60, y + 128, r[2][2] + 120, note, size=13, color=(th.ink if ok else th.accent), h=34)
    return c
rowpanel(6, "a", "Existing approach", "Step that fails", th.accent_fill, th.accent, "Name the failure in the paper's words, and what it costs (error, time, data)", False)
rowpanel(194, "b", "Proposed", "What replaces it", th.fills[0], th.block_line, "Name the change, and the consequence the experiments show", True)
kit.scene.sort(key=lambda k: 0 if k["name"].endswith("frame") else 1)

if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else "."); o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("7", "Motivation", kit.FONT, W, H, list(kit.scene))]; to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
