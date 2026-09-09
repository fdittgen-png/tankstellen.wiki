"""Phone captures → the guide's topic crops and whole-screen stitches.

Same shape as guide/_tooling/stitch.py, with one difference: this capture
set mixes two status-bar geometries (a black 162 px bar, and a green bar
merged into the app bar), so every band is measured per image instead of
being a constant.
"""
import json, os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'wiki-shots')
OUT = os.path.join(HERE, '..')
CROP = OUT
FULL = os.path.join(OUT, 'full')
W, H = 1080, 2316
NAV = 116                # translucent android nav bar
STRIP = 220              # matching strip height
WIKI_W = 720
Q = 84

# columns excluded from the diff: android nav icons + the raised FAB
COLMASK = np.ones(W, dtype=bool)
for a, b in [(150, 280), (380, 700), (680, 800)]:
    COLMASK[a:b] = False

SHOTS = sorted(f for f in os.listdir(SRC) if f.endswith('.jpg'))
BY_IDX = {f: f for f in SHOTS}


def rgb(idx):
    return np.asarray(Image.open(os.path.join(SRC, BY_IDX[idx])).convert('RGB'), dtype=np.int16)


def bands(im):
    """(app-bar top, content top) for one portrait capture."""
    med = np.median(im[:, 100:980], axis=1)
    green = (med[:, 1] - med[:, 0] > 12) & (med[:, 0] > 100)
    top = next((y for y in range(0, 420) if green[y]), 0)
    # content begins at the first row after the app bar that is not app-bar green
    y = top
    while y < 900 and green[y]:
        y += 1
    return top, y


def crop_landscape(idx):
    """A landscape capture is one frame: rail, app bar and both panes.

    The band measurement above reads a portrait status bar, and there is
    nothing here to stitch — the whole frame IS the illustration.
    """
    return Image.open(os.path.join(SRC, BY_IDX[idx])).convert('RGB')


def crop_of(idx, rect=None):
    """Content crop: a sliver of status bar, the app bar, everything below.

    With `rect` it is an Ausschnitt instead — the rows of one card, for a
    paragraph that explains that card and nothing else.
    """
    im = Image.open(os.path.join(SRC, BY_IDX[idx])).convert('RGB')
    if rect:
        return im.crop((0, rect[0], W, rect[1]))
    a = np.asarray(im, dtype=np.int16)
    top, _ = bands(a)
    return im.crop((0, max(0, bands(a)[0] - 15), W, H))


def gray(idx):
    return np.asarray(Image.open(os.path.join(SRC, BY_IDX[idx])).convert('L'), dtype=np.int16)


def first_strip(b, content_top):
    for y in range(content_top, H - NAV - STRIP, 10):
        if b[y:y + STRIP, COLMASK].std() > 18:
            return y
    return content_top


MIN_OVERLAP = 90         # rows; a true overlap can be thin when a page is scrolled almost fully
NO_OVERLAP = 4.0         # diff above which the pages simply do not overlap (README rule 7)
TRIM = 0.75              # share of rows scored: a floating FAB must not outvote the text


def trimmed(x, y):
    """Mean row difference over the best TRIM of the rows.

    The overlays that move between two captures — the raised FAB, the
    'Add fill-up' pill, a tooltip — corrupt a minority of rows completely.
    A plain mean lets them outweigh hundreds of rows of matching text and
    flattens the true minimum away; trimming the worst quarter does not.
    """
    rows = np.abs(x - y).mean(axis=1)
    k = max(1, int(len(rows) * TRIM))
    return float(np.sort(rows)[:k].mean())


def best_join(a, b, lo_min, ct_a, ct_b):
    """Find the scroll delta between two pages, then join at it.

    Matching ONE strip of b inside a is what swallowed a page in three of
    these screens: a card edge or a run of identical list rows gives the
    strip a better score high up the page than at the true offset. Scoring
    the WHOLE overlap for each candidate delta has no such minimum — a
    wrong delta misaligns every row, not just one strip.
    """
    y0 = first_strip(b, ct_b)
    fa = a[:, COLMASK].astype(np.float32)
    fb = b[:, COLMASK].astype(np.float32)
    bot = H - NAV
    lo_d = max(150, lo_min - ct_b)
    tex_b = fb.std(axis=1)
    cands = []
    # the a-side runs to the full height, not to the nav bar: the overlap of a
    # nearly-full-screen scroll often lives UNDER the translucent bar, and the
    # column mask already drops the nav icons that would ghost the match.
    for d in range(lo_d, H - ct_b):
        ys, ye = ct_b, min(bot, H - d)
        if ye - ys < MIN_OVERLAP:
            continue
        if (tex_b[ys:ye] > 12).sum() < 60:      # a blank overlap matches everywhere
            continue
        cands.append((trimmed(fa[ys + d:ye + d:8, ::4], fb[ys:ye:8, ::4]), d))
    if not cands:
        return None, 1e18, y0
    cands.sort()
    best, bestv = None, 1e18
    for _, d in cands[:8]:                      # refine the shortlist at full row rate
        ys, ye = ct_b, min(bot, H - d)
        v = trimmed(fa[ys + d:ye + d], fb[ys:ye])
        if v < bestv:
            bestv, best = v, d
    if bestv > NO_OVERLAP:                      # no overlap: butt-join at the nav bar
        return None, bestv, y0
    return y0 + best, bestv, y0


def stitch(name, idxs, manual=(), joins=None, cuts=None):
    joins = joins or {}
    cuts = cuts or {}
    imgs = [Image.open(os.path.join(SRC, BY_IDX[i])).convert('RGB') for i in idxs]
    grays = [gray(i) for i in idxs]
    tops = [bands(rgb(i)) for i in idxs]
    parts, report = [], []
    lo_min = tops[0][1]
    prev_y0 = tops[0][1]
    for i in range(len(idxs) - 1):
        a, b = grays[i], grays[i + 1]
        ct_a, ct_b = tops[i][1], tops[i + 1][1]
        if i in cuts:                           # butt-join above a sticky footer
            m, v, y0 = cuts[i], -3.0, first_strip(b, ct_b)
        elif i in joins:
            y0 = first_strip(b, ct_b)
            m, v = joins[i] + y0, -2.0
        elif i in manual:
            m, v, y0 = H - NAV, -1.0, ct_b
        else:
            m, v, y0 = best_join(a, b, lo_min, ct_a, ct_b)
            m = H - NAV if m is None else min(m, H - NAV)
        top = 0 if i == 0 else prev_y0
        if m is None or m <= top + 60:
            m, v = H - NAV, -1.0
        parts.append((imgs[i], top, m))
        report.append(f'    {idxs[i]}->{idxs[i+1]}: top@{top} join@{m} strip@{y0} diff={v:.2f}')
        prev_y0, lo_min = y0, y0 + 60
    if len(idxs) == 1:
        parts = [(imgs[0], 0, H)]
    else:
        parts.append((imgs[-1], prev_y0, H))
    total = sum(b - t for _, t, b in parts)
    canvas = Image.new('RGB', (W, total), 'white')
    y = 0
    for im, t, b in parts:
        canvas.paste(im.crop((0, t, W, b)), (0, y))
        y += b - t
    # the stitch keeps the first page's app bar, drops its status bar
    y0 = max(0, tops[0][0] - 15)
    canvas = canvas.crop((0, y0, W, total))
    print(f'  full/{name}: {len(idxs)} pages -> {canvas.size}')
    for r in report:
        print(r)
    return canvas


def save(img, path, width=WIKI_W):
    w, h = img.size
    img = img.resize((width, round(h * width / w)), Image.LANCZOS)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path, quality=Q, subsampling=0, optimize=True)
    return img.size


if __name__ == '__main__':
    spec = json.load(open(os.path.join(HERE, sys.argv[1] if len(sys.argv) > 1
                                           else 'manifest-2026-09-09.json')))
    for name, s in spec.items():
        pages = s['pages']
        width = s.get('width', WIKI_W)
        for out_name, c in s['crops'].items():
            idx, rect = (c['page'], c['rect']) if isinstance(c, dict) else (c, None)
            img = crop_landscape(idx) if s.get('landscape') else crop_of(idx, rect)
            sz = save(img, os.path.join(CROP, out_name + '.jpg'), width)
            print(f"  {out_name}.jpg  <- shot {idx}{' rect ' + str(rect) if rect else ''}  {sz}")
        if s.get('full'):
            img = stitch(name, pages,
                         manual=set(s.get('manual', [])),
                         joins={int(k): int(v) for k, v in s.get('joins', {}).items()},
                         cuts={int(k): int(v) for k, v in s.get('cuts', {}).items()})
            save(img, os.path.join(FULL, name + '.jpg'))
