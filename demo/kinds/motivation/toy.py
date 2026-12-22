"""Toy instances for the SDT motivation figure (arXiv:2310.05262), computed with the paper's own definitions.

Two touching instances: A has two wide parts joined by a thin neck (the non-convex case of Sec. 1), B is round.
  DT   E(x) = d(x, Γb), normalised per instance to [0, 1] for display and thresholding.
  SDT  E(x) = (d(x, Γb) / (d(x, Γs) + d(x, Γb)))^α, α = 0.8 (Eq. 2 and Sec. 3.1), ε = 1e-6 in the denominator.
  Seeds: E > θ = 0.7, connected components (Sec. 2.2); instances: watershed on the reversed energy from the seeds.
  Boundary map: 1 inside, 0 on Γb; one short gap in the contact boundary stands for a small prediction error (schematic).
The skeleton Γs is computed by Zhang-Suen thinning after Gaussian smoothing of the mask (the paper uses Lee et al. [8]).
Everything here is our illustration on a synthetic shape, not data from the paper.
"""
import numpy as np, cv2
from pathlib import Path

H, W = 260, 620
ALPHA, THETA = 0.8, 0.7

def masks():
    yy, xx = np.mgrid[0:H, 0:W]
    disc = lambda cx, cy, r: (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r
    neck_y = 130 + 10 * np.sin((xx - 140) / 190 * np.pi)          # a gently bent neck, like a gland
    neck = (xx >= 140) & (xx <= 330) & (np.abs(yy - neck_y) <= 15)
    A = disc(140, 132, 78) | disc(334, 128, 70) | neck
    A = cv2.GaussianBlur(A.astype(np.float32), (0, 0), 6) > 0.5        # smooth the junctions (Sec. 2.1 smooths before skeletonising)
    B = disc(474, 134, 74) & ~A
    B = cv2.GaussianBlur(B.astype(np.float32), (0, 0), 3) > 0.5
    B &= ~A
    return A, B

def thin(m):
    """Zhang-Suen thinning (1984)."""
    img = m.astype(np.uint8).copy()
    while True:
        changed = False
        for step in (0, 1):
            p = np.pad(img, 1)
            P2, P3, P4, P5 = p[:-2, 1:-1], p[:-2, 2:], p[1:-1, 2:], p[2:, 2:]
            P6, P7, P8, P9 = p[2:, 1:-1], p[2:, :-2], p[1:-1, :-2], p[:-2, :-2]
            nb = [P2, P3, P4, P5, P6, P7, P8, P9]
            Bn = sum(n.astype(int) for n in nb)
            An = sum(((nb[i] == 0) & (nb[(i + 1) % 8] == 1)).astype(int) for i in range(8))
            c = (P2 * P4 * P6 == 0) & (P4 * P6 * P8 == 0) if step == 0 else (P2 * P4 * P8 == 0) & (P2 * P6 * P8 == 0)
            rm = (img == 1) & (Bn >= 2) & (Bn <= 6) & (An == 1) & c
            if rm.any(): img[rm] = 0; changed = True
        if not changed: return img.astype(bool)

def dist_to(zero_mask):
    """Euclidean distance of every pixel to the nearest pixel of zero_mask."""
    return cv2.distanceTransform((~zero_mask).astype(np.uint8), cv2.DIST_L2, 5)

def compute():
    A, B = masks()
    lab = np.zeros((H, W), np.int32); lab[A] = 1; lab[B] = 2
    dt = np.zeros((H, W), np.float32); sdt = np.zeros((H, W), np.float32); skel = np.zeros((H, W), bool)
    for k in (1, 2):
        m = lab == k
        db = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5)       # d(x, Γb): to the nearest pixel outside the instance
        sm = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 4) > 0.5
        s = thin(sm) & m
        ds = dist_to(s)                                                        # d(x, Γs)
        dt[m] = db[m] / db[m].max()
        e = (db / (ds + db + 1e-6)) ** ALPHA
        e[s] = 1.0
        sdt[m] = e[m]; skel |= s
    bnd = np.zeros((H, W), np.float32)
    inner = np.zeros((H, W), bool)
    for k in (1, 2):
        m = (lab == k).astype(np.uint8)
        inner |= cv2.erode(m, np.ones((9, 9), np.uint8)).astype(bool)
    bnd[inner] = 1.0
    # one short gap in the predicted contact boundary between A and B (the small error of Fig. 1b, schematic)
    contact = (lab > 0) & ~inner
    cols = np.where(((lab == 1) & (np.roll(lab, -3, 1) == 2)).any(0))[0]
    cx = int(cols.mean()) if len(cols) else 404
    rows = np.where((lab[:, cx - 6:cx + 6] > 0).all(1))[0]
    cy = int(rows.mean())
    gap = np.zeros_like(contact); gap[cy - 12:cy + 12, cx - 10:cx + 10] = True
    bnd[gap & (lab > 0)] = 1.0
    return dict(A=A, B=B, lab=lab, dt=dt, sdt=sdt, skel=skel, bnd=bnd, contact=(cx, cy))

def segment(energy, lab, thr):
    """Seeds = connected components of energy > thr; instances = watershed (priority flood) on the reversed energy
    from the seeds, inside the foreground."""
    import heapq
    fg = lab > 0
    n, seeds = cv2.connectedComponents(((energy > thr) & fg).astype(np.uint8), connectivity=8)
    L = seeds.astype(np.int32).copy(); hq = []
    ys, xs = np.where(L > 0)
    for y, x in zip(ys, xs): heapq.heappush(hq, (-float(energy[y, x]), int(y), int(x)))
    while hq:
        _, y, x = heapq.heappop(hq)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            v, u = y + dy, x + dx
            if 0 <= v < H and 0 <= u < W and fg[v, u] and L[v, u] == 0:
                L[v, u] = L[y, x]; heapq.heappush(hq, (-float(energy[v, u]), v, u))
    return n - 1, seeds, L

def components(binary):
    n, c = cv2.connectedComponents(binary.astype(np.uint8), connectivity=4); return n - 1, c

def profile(d, n=160):
    """Energy along A's skeleton from its left end to its right end (ordered by x)."""
    ys, xs = np.where(d["skel"] & (d["lab"] == 1))
    order = np.argsort(xs); xs, ys = xs[order], ys[order]
    idx = np.linspace(0, len(xs) - 1, n).astype(int)
    return xs[idx], ys[idx], d["dt"][ys[idx], xs[idx]], d["sdt"][ys[idx], xs[idx]]

def hex2rgb(h): return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32)

def ramp(e, lo, hi, fg, bg="FFFFFF"):
    """Energy in [0, 1] as a two-colour ramp inside the instances; white outside."""
    a, b = hex2rgb(lo), hex2rgb(hi)
    out = np.tile(hex2rgb(bg), (H, W, 1))
    out[fg] = a + (b - a) * e[fg][:, None]
    return out

def outline(img, lab, color="FFFFFF", t=2):
    for k in np.unique(lab):
        if k == 0: continue
        m = (lab == k).astype(np.uint8)
        edge = m - cv2.erode(m, np.ones((t * 2 + 1,) * 2, np.uint8))
        img[edge.astype(bool)] = hex2rgb(color)
    return img

CROP = (40, 222, 50, 560)          # y0, y1, x0, x1 of the saved maps

def save(img, path, crop=True):
    """Save as RGBA; pure white (the background) becomes transparent so the map sits on any panel colour."""
    img = np.clip(img, 0, 255).astype(np.uint8)
    if crop:
        y0, y1, x0, x1 = CROP; img = img[y0:y1, x0:x1]
    a = np.where((img == 255).all(-1), 0, 255).astype(np.uint8)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(path), cv2.cvtColor(np.dstack([img, a]), cv2.COLOR_RGBA2BGRA))
    return path

def render(out, pal):
    """pal: dict lo, hi (energy ramp), inst (list of instance colours), cut (accent), skel (skeleton colour)."""
    d = compute(); out = Path(out); fg = d["lab"] > 0; r = {}
    r["dt_map"] = save(outline(ramp(d["dt"], pal["lo"], pal["hi"], fg), d["lab"], pal.get("edge", "FFFFFF")), out / "dt_map.png")
    sd = ramp(d["sdt"], pal["lo"], pal["hi"], fg)
    r["sdt_map"] = save(outline(sd, d["lab"], pal.get("edge", "FFFFFF")), out / "sdt_map.png")
    sk = sd.copy(); k = cv2.dilate(d["skel"].astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool); sk[k] = hex2rgb(pal["skel"])
    r["sdt_skel"] = save(outline(sk, d["lab"], pal.get("edge", "FFFFFF")), out / "sdt_skel.png")
    bm = np.tile(hex2rgb("FFFFFF"), (H, W, 1)); bm[fg] = hex2rgb(pal["hi"]); bm[d["bnd"] > 0.5] = hex2rgb(pal["shadow"])
    r["bnd_map"] = save(bm, out / "bnd_map.png")
    inst = [hex2rgb(c) for c in pal["inst"]]
    gt = d["lab"]
    def colour_labels(L, order=None):
        """Colour each segment by the true instance it mostly covers; a second piece of the same instance gets the
        split colour (pal['cut']). A segment covering two instances keeps the colour of the larger one (a merge)."""
        img = np.tile(hex2rgb("FFFFFF"), (H, W, 1)); used = set()
        ks = sorted([k for k in np.unique(L) if k > 0], key=lambda k: np.where(L == k)[1].mean())
        for k in ks:
            seg = L == k; g = np.bincount(gt[seg], minlength=3)[1:]; owner = int(g.argmax())
            col = inst[owner] if owner not in used else hex2rgb(pal["cut"]); used.add(owner)
            img[seg] = col
        return outline(img, L, "FFFFFF", 1)
    r["gt"] = save(colour_labels(gt), out / "gt.png")
    res = {}
    for key, e in (("dt", d["dt"]), ("sdt", d["sdt"])):
        n, seeds, L = segment(e, d["lab"], THETA)
        r[key + "_seg"] = save(colour_labels(L), out / f"{key}_seg.png")
        sm = np.tile(hex2rgb("FFFFFF"), (H, W, 1)); sm[fg] = hex2rgb(pal["shadow"])
        sm = outline(sm, gt, pal.get("seed_edge", "D0D0D0"), 1)
        s_lab = np.where(seeds > 0, seeds, 0)
        cs = colour_labels(s_lab); sm[s_lab > 0] = cs[s_lab > 0]
        r[key + "_seeds"] = save(sm, out / f"{key}_seeds.png")
        res[key] = dict(seeds=n, instances=len([k for k in np.unique(L) if k > 0]))
    nb, cb = components(d["bnd"] > 0.5)
    r["bnd_seg"] = save(colour_labels(cb), out / "bnd_seg.png")
    res["bnd"] = dict(instances=nb)
    xs, ys, pdt, psdt = profile(d)
    return r, res, dict(xs=xs, pdt=pdt, psdt=psdt), d

if __name__ == "__main__":
    pal = dict(lo="E8EEF4", hi="1B3A5C", inst=["7FC4E8", "F6B26B"], cut="E06666", skel="F2C14E", shadow="EDEDED")
    r, res, prof, d = render("/private/tmp/claude-501/s/264769437415/scratchpad/mot/toy", pal)
    print(res); print("contact", d["contact"]); print("profile DT min/max", prof["pdt"].min().round(2), prof["pdt"].max().round(2), "SDT", prof["psdt"].min().round(2), prof["psdt"].max().round(2))
    print("skeleton px", d["skel"].sum())
