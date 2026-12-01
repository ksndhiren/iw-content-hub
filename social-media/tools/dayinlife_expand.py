"""Widen a user-generated day-in-the-life illustration (portrait, roughly 3:4 or
4:5) onto the 1200x1500 canvas lane_dayinlife.render expects.

The original is scaled to `width` px and centred on its own day/night split, the
side bands are filled from its smoothed edge colours (day sky left, night sky
right, plus a few stars), and the bottom is lifted `pad` px above the canvas
edge so the ground floor is not hidden behind the 84px footer (the cropped
fashion intern, week 26). The padding repeats the bottom row: it sits behind
the footer.

    python3 tools/dayinlife_expand.py <src image> <slug> [--width 860] [--pad 100] [--ground 110]

Prints the transform (x0, y0, scale) used to map original-image coordinates to
canvas coordinates: canvas = (x0 + x*scale, y0 + y*scale).
"""
import os, sys, json, random
import numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import median_filter, uniform_filter1d

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CW, CH = 1200, 1500


def find_split(a):
    """x where the light day sky turns into the dark night sky, from the top rows."""
    top = a[: max(8, a.shape[0] // 40)].mean(axis=0).mean(axis=1)    # brightness per column
    sm = uniform_filter1d(top, 15)
    return int(np.argmin(np.gradient(sm)))                          # steepest drop


def expand(src, dst, width=860, pad=100, ground=110, seed=1):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    split = find_split(np.asarray(im).astype(float))
    sc = width / w
    nh = round(h * sc)
    sm = im.resize((width, nh), Image.LANCZOS)
    a = np.asarray(sm).astype(float)
    x0 = round(CW / 2 - split * sc)
    x0 = max(min(x0, CW - width), 0)
    y0 = CH - nh - pad
    # Where the day/night divide actually falls on the scaled image's top rows.
    # The sky added above is split at exactly this column, so the divide runs
    # straight into the picture instead of jogging a few px (week 27 dividers).
    g = np.diff(a[:6].mean(axis=0).mean(axis=1))
    c0 = int(split * sc)
    lo, hi = max(c0 - 40, 0), min(c0 + 40, width - 1)
    bnd = x0 + lo + int(np.argmin(g[lo:hi])) + 1
    L = np.median(a[:, 0:6], axis=1)
    R = np.median(a[:, -6:], axis=1)
    L = uniform_filter1d(median_filter(L, size=(61, 1)), 41, axis=0)
    R = uniform_filter1d(median_filter(R, size=(61, 1)), 41, axis=0)
    bg = np.zeros((CH, CW, 3))
    for y in range(CH):
        iy = min(max(y - y0, 0), nh - 1)
        if y < y0:
            k = (y0 - y) / max(y0, 1)
            lc, rc = L[0] * (1 - .06 * k), R[0] * (1 - .10 * k)
        else:
            lc, rc = L[iy], R[iy]
        bg[y, :bnd] = lc
        bg[y, bnd:] = rc
    # averaged, vertically smoothed ground colours under the scene: no streaks
    GL = uniform_filter1d(np.median(a[nh - ground:, 0:40], axis=1), 25, axis=0)
    GR = uniform_filter1d(np.median(a[nh - ground:, -40:], axis=1), 25, axis=0)
    for k, yy in enumerate(range(nh - ground, nh)):
        bg[y0 + yy, :x0] = GL[k]
        bg[y0 + yy, x0 + width:] = GR[k]
    canvas = Image.fromarray(bg.clip(0, 255).astype("uint8"))
    rnd = random.Random(seed)
    px = canvas.load()
    for _ in range(26):
        x = rnd.randint(bnd + 40, CW - 20)
        y = rnd.randint(30, max(60, y0 + 200)) if rnd.random() < .7 else rnd.randint(30, CH - 300)
        if x0 <= x < x0 + width and y >= y0:
            continue
        r = rnd.choice([1, 1, 2])
        for dx in range(-r, r + 1):
            for dy in range(-r, r + 1):
                if dx * dx + dy * dy <= r * r:
                    px[x + dx, y + dy] = (235, 240, 255)
    m = np.ones((nh, width))
    f = 48
    ramp = np.linspace(0, 1, f)
    m[:, :f] *= ramp
    m[:, -f:] *= ramp[::-1]
    # The added sky matches the top row colour for colour, so the top edge only
    # needs a few px of blend; a 48px fade washed out props touching the top
    # (the charity heart balloon).
    ft = 8
    m[:ft, :] *= np.linspace(0, 1, ft)[:, None]
    m[nh - ground:, :] = 1
    mask = Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(3))
    canvas.paste(sm, (x0, y0), mask)
    out = np.asarray(canvas).copy()
    out[y0 + nh:] = out[y0 + nh - 1]          # pad behind the footer repeats the ground row
    # Crisp divide: wherever the band around it is open sky on both sides, redraw
    # it as one straight line at `bnd` (the artwork's own divide can wobble a few px).
    o = out.astype(int)
    for y in range(CH):
        L1, L2, R1, R2 = o[y, bnd - 12], o[y, bnd - 26], o[y, bnd + 12], o[y, bnd + 26]
        if not (np.abs(L1 - L2).sum() < 30 and np.abs(R1 - R2).sum() < 30
                and L1.sum() - R1.sum() > 120):       # light day sky left, dark night right
            continue
        # every pixel in the band must be a blend of the two skies, or a prop
        # (the music headband) is crossing the divide here: leave the row alone
        seg = o[y, bnd - 12:bnd + 12]
        d = R1 - L1
        t = np.clip(((seg - L1) @ d) / max(d @ d, 1), 0, 1)
        if np.abs(seg - (L1 + t[:, None] * d)).sum(axis=1).max() < 36:
            out[y, bnd - 12:bnd] = out[y, bnd - 13]
            out[y, bnd:bnd + 12] = out[y, bnd + 13]
    Image.fromarray(out).save(dst)
    return x0, y0, sc, split


if __name__ == "__main__":
    src, slug = sys.argv[1], sys.argv[2]
    width = int(sys.argv[sys.argv.index("--width") + 1]) if "--width" in sys.argv else 860
    pad = int(sys.argv[sys.argv.index("--pad") + 1]) if "--pad" in sys.argv else 100
    # --ground N: height of the edge-colour ground band; lower it when bushes at the
    # image edge smear into green streaks
    ground = int(sys.argv[sys.argv.index("--ground") + 1]) if "--ground" in sys.argv else 110
    dst = os.path.join(BASE, "assets", "dayinlife", slug + ".png")
    x0, y0, sc, split = expand(src, dst, width=width, pad=pad, ground=ground)
    print(json.dumps({"slug": slug, "x0": x0, "y0": y0, "scale": sc, "split": split}))
