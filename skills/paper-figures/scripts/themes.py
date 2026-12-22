"""Colour and style themes for paper figures. One theme serves both the diagrams (figkit) and the charts (Matplotlib).

The user's own reference figures and colours come first. The bundled themes are a fallback to show when the user has none.
Usage:
    import themes
    th = themes.get("vivid-blocks")                    # a bundled theme
    th = themes.custom("crest-print", accent="D7263D")  # a bundled theme with the user's changes
    th = themes.custom(None, ink="111111", fills=["FFB703", "219EBC", "8ECAE6"])  # built from the user's palette
    th = themes.custom_from_file("my_theme.json")       # from palette_from_image.py run on a figure the user likes
    themes.apply_to_charts(th)                          # same colours in the Matplotlib charts
Colours are hex strings without '#', as figkit expects.
"""
from types import SimpleNamespace

THEMES = {
    "crest-print": dict(
        label="Crest print",
        description="Calm teal and green on white panels with one orange accent. Thin dark frames, dashed panel borders.",
        best_for="Conference and journal papers that are read on paper; survives grayscale printing.",
        ink="000000", muted="6B6B6B", frame="1D6B89", panel_fill=None, block_fill="FFFFFF", block_line="7F7F7F",
        soft_fill="EAF3F1", accent="F08D3B", accent_fill="FCE3CC", arrow="000000",
        fills=["85BD91", "DCEBE6", "3C8D8E", "1D6B89"], categorical=["1D6B89", "F08D3B", "3C8D8E", "85BD91", "27457C", "8C8C8C"],
        lw_block=2.6, lw_frame=1.6, lw_arrow=1.8, radius=8, dash_frames=True, font="Times New Roman"),
    "vivid-blocks": dict(
        label="Vivid blocks",
        description="Saturated solid blocks, heavy dark outlines, white text on dark fills, tinted panels. Little empty space.",
        best_for="Posters, talks and papers viewed on screen.",
        ink="14213D", muted="4A5568", frame="14213D", panel_fill="F1F5FB", block_fill="FFFFFF", block_line="14213D",
        soft_fill="DCE8FA", accent="E63946", accent_fill="FFD6D9", arrow="14213D",
        fills=["2563EB", "F59E0B", "10B981", "7C3AED"], categorical=["2563EB", "E63946", "10B981", "F59E0B", "7C3AED", "0EA5E9"],
        lw_block=3.0, lw_frame=2.2, lw_arrow=2.2, radius=10, dash_frames=False, font="Arial"),
    "ink-mono": dict(
        label="Ink mono",
        description="Black, white and three greys with a single red accent. No tints; structure comes from line weight.",
        best_for="Venues that print in grayscale, theory-heavy papers, and figures with many small labels.",
        ink="000000", muted="555555", frame="000000", panel_fill=None, block_fill="FFFFFF", block_line="000000",
        soft_fill="EDEDED", accent="C1121F", accent_fill="F6D5D8", arrow="000000",
        fills=["FFFFFF", "D9D9D9", "9A9A9A", "4D4D4D"], categorical=["000000", "C1121F", "6E6E6E", "A6A6A6", "303030", "D0D0D0"],
        lw_block=2.0, lw_frame=1.2, lw_arrow=1.6, radius=0, dash_frames=True, font="Times New Roman"),
    "warm-editorial": dict(
        label="Warm editorial",
        description="Cream panels, navy ink, terracotta and ochre blocks. Rounded shapes, medium line weight.",
        best_for="Survey and review chapters, interdisciplinary or medical audiences, book figures.",
        ink="1F2A44", muted="6B5E4B", frame="1F2A44", panel_fill="FBF6EC", block_fill="FFFFFF", block_line="1F2A44",
        soft_fill="F3E7D0", accent="C8553D", accent_fill="F6D9CF", arrow="1F2A44",
        fills=["E9C46A", "F4A261", "2A9D8F", "264653"], categorical=["264653", "C8553D", "2A9D8F", "E9C46A", "8D5B4C", "6C8EAD"],
        lw_block=2.2, lw_frame=1.6, lw_arrow=1.8, radius=12, dash_frames=False, font="Times New Roman"),
    "okabe-ito": dict(
        label="Okabe-Ito",
        description="The colour-blind-safe Okabe-Ito set on white, grey frames. Same colours as the bundled chart palette.",
        best_for="Papers with many charts, accessibility requirements, and diagrams that must match plot colours.",
        ink="1A1A1A", muted="666666", frame="4D4D4D", panel_fill=None, block_fill="FFFFFF", block_line="4D4D4D",
        soft_fill="EEF3F7", accent="D55E00", accent_fill="FBE0CC", arrow="1A1A1A",
        fills=["0072B2", "E69F00", "009E73", "CC79A7"], categorical=["0072B2", "E69F00", "009E73", "D55E00", "CC79A7", "6A3D9A"],
        lw_block=2.2, lw_frame=1.4, lw_arrow=1.8, radius=6, dash_frames=True, font="Arial"),
    "pastel-soft": dict(
        label="Pastel soft",
        description="Light pastel fills, slate text, thin outlines, large rounded corners. Gentle and airy.",
        best_for="Slides, tutorials and blog posts. Weak in print: pale fills fade in grayscale.",
        ink="334155", muted="64748B", frame="94A3B8", panel_fill="F8FAFC", block_fill="FFFFFF", block_line="94A3B8",
        soft_fill="E2E8F0", accent="F472B6", accent_fill="FCE7F3", arrow="475569",
        fills=["BFDBFE", "BBF7D0", "FDE68A", "DDD6FE"], categorical=["60A5FA", "F472B6", "34D399", "FBBF24", "A78BFA", "94A3B8"],
        lw_block=1.6, lw_frame=1.2, lw_arrow=1.6, radius=14, dash_frames=False, font="Arial"),
    # --- medical and clinical journals. Colours are the journal-inspired palettes of the ggsci project
    # (github.com/nanxstats/ggsci): "inspired by plots in" each journal, not an official journal style.
    "med-nature": dict(
        label="Medical: Nature family",
        description="Vermilion, sky blue, teal and navy on white; thin frames, sans-serif. Palette inspired by Nature Reviews Cancer plots (ggsci npg).",
        best_for="Nature Medicine, npj Digital Medicine, Nature Communications style papers; biology-facing audiences.",
        ink="1A1A1A", muted="5F6B7A", frame="3C5488", panel_fill=None, block_fill="FFFFFF", block_line="3C5488",
        soft_fill="EAF4F7", accent="E64B35", accent_fill="FBE0DB", arrow="1A1A1A",
        fills=["4DBBD5", "00A087", "3C5488", "F39B7F"], categorical=["E64B35", "4DBBD5", "00A087", "3C5488", "F39B7F", "8491B4"],
        lw_block=1.8, lw_frame=1.2, lw_arrow=1.6, radius=4, dash_frames=False, font="Arial"),
    "med-nejm": dict(
        label="Medical: NEJM",
        description="Brick red, clinical blue, amber and green on white; restrained and formal. Palette inspired by NEJM plots (ggsci nejm).",
        best_for="Clinical trials and outcome studies; NEJM AI and general-medicine journals.",
        ink="1B1919", muted="5E6468", frame="0072B5", panel_fill=None, block_fill="FFFFFF", block_line="6F99AD",
        soft_fill="E8F1F6", accent="BC3C29", accent_fill="F6DDD8", arrow="1B1919",
        fills=["0072B5", "E18727", "20854E", "7876B1"], categorical=["BC3C29", "0072B5", "E18727", "20854E", "7876B1", "6F99AD"],
        lw_block=1.8, lw_frame=1.2, lw_arrow=1.6, radius=3, dash_frames=False, font="Arial"),
    "med-lancet": dict(
        label="Medical: Lancet",
        description="Deep navy with red, green and teal on white; strong contrast. Palette inspired by Lancet Oncology plots (ggsci lancet).",
        best_for="Lancet Digital Health and Lancet-family papers; cohort and diagnostic-accuracy studies.",
        ink="1B1919", muted="5C6670", frame="00468B", panel_fill=None, block_fill="FFFFFF", block_line="00468B",
        soft_fill="E6EEF6", accent="ED0000", accent_fill="FCD9D9", arrow="1B1919",
        fills=["00468B", "0099B4", "42B540", "925E9F"], categorical=["00468B", "ED0000", "42B540", "0099B4", "925E9F", "FDAF91"],
        lw_block=1.8, lw_frame=1.2, lw_arrow=1.6, radius=3, dash_frames=False, font="Arial"),
    "med-jama": dict(
        label="Medical: JAMA",
        description="Slate, ochre, cyan and muted red on white; quiet and flat. Palette inspired by JAMA plots (ggsci jama).",
        best_for="JAMA Network journals; health-services and epidemiology papers; figures with many small panels.",
        ink="1F2A30", muted="80796B", frame="374E55", panel_fill=None, block_fill="FFFFFF", block_line="374E55",
        soft_fill="ECF0F1", accent="B24745", accent_fill="F3DDDC", arrow="1F2A30",
        fills=["374E55", "00A1D5", "79AF97", "DF8F44"], categorical=["374E55", "DF8F44", "00A1D5", "B24745", "79AF97", "6A6599"],
        lw_block=1.6, lw_frame=1.2, lw_arrow=1.5, radius=2, dash_frames=False, font="Arial"),
    "clin-green-cream": dict(
        label="Clinical: green and cream",
        description="One mid-green for the model, light grey for data, cream for outputs, soft pastels for categories; black outlines, white page.",
        best_for="Surgical-video and clinical AI overviews in Nature-family journals; figures with timelines and category strips.",
        ink="111111", muted="666666", frame="111111", panel_fill=None, block_fill="F2F2F2", block_line="111111",
        soft_fill="F2F2F2", accent="E99675", accent_fill="FFF2CC", arrow="111111",
        fills=["71C59D", "DEEBF7", "FFF2CC", "DEC8EE"], categorical=["71C59D", "E99675", "95A3C3", "DB96C0", "A6D854", "E5C949"],
        lw_block=1.6, lw_frame=1.4, lw_arrow=1.6, radius=0, dash_frames=True, font="Arial"),
    "clin-teal-violet": dict(
        label="Clinical: teal and violet",
        description="Deep teal for data, violet for model outputs, warm yellow for the bridge between them, light grey cards; rounded blocks, no outlines on cards.",
        best_for="Platform and atlas style overviews, vision-language models, figures that pair a dataset side with a prediction side.",
        ink="1A1A1A", muted="6B6B6B", frame="286C5F", panel_fill=None, block_fill="F0F0F0", block_line="B3B3B3",
        soft_fill="F0F0F0", accent="513D96", accent_fill="E4DEF3", arrow="1A1A1A",
        fills=["286C5F", "513D96", "FFDB8D", "B3B3B3"], categorical=["66C2A5", "FC8D62", "8DA0CB", "E78AC3", "A6D854", "FFD92F"],
        lw_block=1.2, lw_frame=1.2, lw_arrow=1.4, radius=6, dash_frames=False, font="Arial"),
    "clin-amber-navy": dict(
        label="Clinical: amber and navy",
        description="Two-colour logic: amber for every comparator, dark navy for the proposed model; violet and blue header bands; a blue ramp for ordered settings.",
        best_for="Benchmark-heavy clinical papers with many small bar panels; foundation-model comparisons.",
        ink="1A1A1A", muted="6B6B6B", frame="8064A2", panel_fill=None, block_fill="F5F5F5", block_line="8064A2",
        soft_fill="F5F5F5", accent="D73027", accent_fill="FBE3E1", arrow="1A1A1A",
        fills=["003F5C", "8064A2", "376092", "FFA600"], categorical=["FFA600", "003F5C", "8064A2", "D73027", "3182BD", "9ECAE1"],
        lw_block=1.2, lw_frame=1.2, lw_arrow=1.4, radius=1, dash_frames=False, font="Arial"),
}
DEFAULT = "crest-print"
REQUIRED = ("ink", "muted", "frame", "panel_fill", "block_fill", "block_line", "soft_fill", "accent", "accent_fill", "arrow",
            "fills", "categorical", "lw_block", "lw_frame", "lw_arrow", "radius", "dash_frames", "font")


def names():
    return list(THEMES)


def get(name=None):
    """A bundled theme by name. Unknown names raise, so a typo never silently falls back to the default."""
    name = name or DEFAULT
    if name not in THEMES:
        raise KeyError(f"unknown theme {name!r}; bundled themes: {', '.join(THEMES)}")
    return SimpleNamespace(name=name, **THEMES[name])


def custom(base=None, **changes):
    """A theme built from the user's own colours. base is a bundled theme to start from (None = the default).
    Every key in REQUIRED may be overridden; colours are hex without '#'."""
    d = dict(THEMES[base or DEFAULT])
    unknown = set(changes) - set(REQUIRED) - {"label", "description", "best_for"}
    if unknown:
        raise KeyError(f"unknown theme keys: {sorted(unknown)}")
    for k, v in changes.items():
        d[k] = [c.lstrip("#").upper() for c in v] if k in ("fills", "categorical") else (v.lstrip("#").upper() if isinstance(v, str) and k not in ("font", "label", "description", "best_for") else v)
    for k in ("fills", "categorical"):        # a short palette is cycled so every role has a colour
        if d[k] and len(d[k]) < 4: d[k] = (list(d[k]) * 4)[:4]
    d["explicit_font"] = "font" in changes   # the user's own font beats the venue's; a theme's default font does not
    d["label"] = changes.get("label", "Custom")
    d["description"] = changes.get("description", "Built from the user's own colours or reference figure.")
    d["best_for"] = changes.get("best_for", "This user's figures.")
    return SimpleNamespace(name="custom", **d)


def custom_from_file(path, base=None):
    """A theme from a JSON file, such as the one palette_from_image.py writes or one typed from the user's colours."""
    import json
    return custom(base, **json.load(open(path)))


def text_on(fill, th):
    """Readable text colour on a fill: white on dark fills, the theme ink on light ones."""
    if not fill:
        return th.ink
    r, g, b = (int(fill[i:i + 2], 16) for i in (0, 2, 4))
    return "FFFFFF" if 0.299 * r + 0.587 * g + 0.114 * b < 140 else th.ink


def apply_to_charts(th):
    """Give the Matplotlib charts the theme's categorical colours and font family (call after apply_paper_style).
    After apply_venue() the venue's font is kept, unless the theme was built with an explicit font=... (the user's choice)."""
    import matplotlib as mpl
    import research_figures as rf
    rf.CATEGORY_COLORS = tuple("#" + c for c in th.categorical)
    mpl.rcParams["axes.edgecolor"] = "#" + th.ink
    if getattr(rf, "VENUE", None) and not getattr(th, "explicit_font", False):
        return rf.CATEGORY_COLORS   # apply_venue() already set the venue's font; a theme's default font must not undo it
    serif = th.font.lower().startswith("times")
    mpl.rcParams["font.family"] = "serif" if serif else "sans-serif"
    if not serif:
        mpl.rcParams["font.sans-serif"] = [th.font, "Arial", "Helvetica", "DejaVu Sans"]
    mpl.rcParams["axes.edgecolor"] = "#" + th.ink
    return rf.CATEGORY_COLORS


def describe():
    """Plain-text list of the bundled themes, for showing the user the choices."""
    return "\n".join(f"{n}: {t['label']}. {t['description']} Best for: {t['best_for']}" for n, t in THEMES.items())


if __name__ == "__main__":
    print(describe())
