"""Draw themes side by side on the same small diagram so the user can judge by looking.
Usage: python build.py theme_gallery.py OUT_DIR [my_theme.json ...]   (figure_preview.png is the sheet to show the user)
Theme files (from palette_from_image.py or typed from the user's colours) are drawn first, before the bundled themes."""
import sys, textwrap
from pathlib import Path
import figkit as kit
from figkit import *
import themes
kit.scene.clear(); kit.FONT = "Arial"; kit.LABEL = False
TH = [(Path(p).stem, themes.custom_from_file(p)) for p in sys.argv[2:]] + [(n, themes.get(n)) for n in themes.names()]
CW, CH, GAP = 560, 250, 16; NC = 2; NR = -(-len(TH) // NC)
W, H = NC * CW + (NC + 1) * GAP, NR * CH + (NR + 1) * GAP
m = lambda s: f"<m>{s}</m>"
for i, (n, th) in enumerate(TH):
    x0, y0 = GAP + (i % NC) * (CW + GAP), GAP + (i // NC) * (CH + GAP)
    F = dict(font=th.font)
    def B(x, y, w, h, t="", **k):
        b = box(x0 + x, y0 + y, w, h, t, **k); b["font"] = th.font; return b
    B(0, 0, CW, CH, fill=th.panel_fill or "FFFFFF", line=th.frame, lw=th.lw_frame, r=14, dash=th.dash_frames, name="theme frame")
    B(18, 12, 520, 24, f"<b>{th.label}</b>   <i>{n}</i>", size=17, color=th.ink, align="l")
    for j, ln in enumerate(textwrap.wrap(th.description, 78)[:2]): B(18, 38 + 17 * j, CW - 36, 17, ln, size=12.5, color=th.muted, align="l")
    for j, ln in enumerate(textwrap.wrap("Best for: " + th.best_for, 78)[:2]): B(18, 206 + 16 * j, CW - 36, 16, ln, size=12, color=th.muted, align="l")
    def blk(x, w, t, fill, line=None, h=64, y=104):
        return B(x, y, w, h, t, fill=fill, line=line or th.block_line, lw=th.lw_block, r=th.radius, size=15, color=themes.text_on(fill, th))
    a = blk(18, 92, "Input " + m("x"), th.soft_fill); b_ = blk(144, 112, "Encoder " + m("f"), th.fills[0]); d = blk(374, 104, "Head " + m("g"), (th.fills * 4)[2])
    e = blk(450 + 54, 44, m(hat("y")), th.accent_fill, th.accent, h=44, y=114)
    for j, c in enumerate((th.fills * 4)[:4]): B(288 + (j % 2) * 30, 108 + (j // 2) * 30, 26, 26, fill=c, line=th.block_line, lw=1.2, r=5, name="token")
    for p, q in (((110, 136), (144, 136)), ((256, 136), (284, 136)), ((346, 136), (374, 136)), ((478, 136), (504, 136))):
        arrow([(x0 + p[0], y0 + p[1]), (x0 + q[0], y0 + q[1])], color=th.arrow, lw=th.lw_arrow, name="flow")
    arrow([(x0 + 64, y0 + 168), (x0 + 64, y0 + 190), (x0 + 426, y0 + 190), (x0 + 426, y0 + 168)], color=th.arrow, lw=th.lw_arrow, dash=True, name="training only")
kit.scene.sort(key=lambda k: 0 if k["name"] == "theme frame" else 1)
if __name__ == "__main__":
    o = Path(sys.argv[1] if len(sys.argv) > 1 else "."); o.mkdir(parents=True, exist_ok=True); kit.SW, kit.SH = W + 20, H + 20
    F = [("0", "Theme gallery", kit.FONT, W, H, list(kit.scene))]; to_pptx(o / "figure.pptx", F); to_drawio(o / "figure.drawio", F)
