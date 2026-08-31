import os, sys, json
from PIL import Image, ImageChops, ImageStat
import numpy as np

SRC = os.path.join(os.path.dirname(__file__), 'wiki-shots')
OUT = os.path.join(os.path.dirname(__file__), 'out')
W, H = 1080, 2316
CONTENT_TOP = 356        # below status bar + app bar
NAV = 116                # translucent nav bar height
STRIP = 220              # matching strip height

# columns excluded from diff: android nav icons + FAB column
COLMASK = np.ones(W, dtype=bool)
for a, b in [(150, 280), (380, 700), (680, 800)]:
    COLMASK[a:b] = False

def gray(p):
    return np.asarray(Image.open(os.path.join(SRC, p)).convert('L'), dtype=np.int16)

SKIP_STICKY = 170   # sticky sub-header band below the app bar

def first_strip(b):
    """first text-bearing strip in continuation page b, below any sticky band"""
    lo = CONTENT_TOP + SKIP_STICKY
    for y in range(lo, H - NAV - STRIP, 10):
        if b[y:y+STRIP, COLMASK].std() > 18:
            return y
    return lo


def best_join(a, b, lo_min):
    """Where page b's first text-bearing strip appears inside page a.

    One strip is enough on text-dense screens. It is NOT enough where the page
    is mostly chart background: there the match is ambiguous and the pair needs
    an explicit override in the manifest (see `joins`)."""
    y0 = first_strip(b)
    lo = max(lo_min, CONTENT_TOP + SKIP_STICKY + 60)
    hi = H - STRIP
    if lo >= hi:
        lo = CONTENT_TOP
    strip = b[y0:y0+STRIP, COLMASK].astype(np.float32)
    best, bestv = None, 1e18
    for m in range(lo, hi):
        v = float(np.abs(a[m:m+STRIP, COLMASK].astype(np.float32) - strip).mean())
        if v < bestv:
            bestv, best = v, m
    return best, bestv, y0


def stitch(name, pages, manual=None, joins=None):
    manual = manual or {}
    joins = joins or {}
    imgs = [Image.open(os.path.join(SRC, p)) for p in pages]
    grays = [gray(p) for p in pages]
    parts = []
    lo_min = CONTENT_TOP
    report = []
    for i in range(len(pages) - 1):
        a, b = grays[i], grays[i+1]
        if i in joins:
            y0 = first_strip(b)
            m, v = joins[i] + y0, -2.0
        elif i in manual:
            m, v, y0 = H - NAV, -1.0, CONTENT_TOP
        else:
            m, v, y0 = best_join(a, b, lo_min)
            m = min(m, H - NAV)
        top = 0 if i == 0 else prev_y0
        if m is None or m <= top + 60:
            m = H - NAV
            v = -1.0
        parts.append((imgs[i], top, m))
        report.append(f'  {pages[i]} -> {pages[i+1]}: top@{top} join@{m} strip@{y0} diff={v:.2f}')
        prev_y0 = y0
        lo_min = y0 + 60
    if len(pages) == 1:
        parts = [(imgs[0], 0, H - NAV)]
    else:
        parts.append((imgs[-1], prev_y0, H - NAV))
    # first page keeps its header
    total = sum(bot - top for _, top, bot in parts)
    canvas = Image.new('RGB', (W, total), 'white')
    y = 0
    for im, top, bot in parts:
        canvas.paste(im.crop((0, top, W, bot)), (0, y))
        y += bot - top
    canvas.save(os.path.join(OUT, name + '.png'))
    print(f'{name}: {len(pages)} pages -> {canvas.size}')
    for r in report: print(r)
    return canvas

if __name__ == '__main__':
    manifest = json.load(open(os.path.join(os.path.dirname(__file__), 'manifest.json')))
    for name, spec in manifest.items():
        stitch(
            name,
            spec['pages'],
            {int(k): v for k, v in spec.get('manual', {}).items()},
            {int(k): int(v) for k, v in spec.get('joins', {}).items()},
        )
