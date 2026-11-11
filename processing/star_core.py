"""Star shape after a stretch: how much of each star is a bright core.

    venv/Scripts/python.exe processing/star_core.py LINEAR.xisf STRETCHED.xisf [STRETCHED.xisf ...]

The 300 brightest stars are picked once, from the green of the linear file, so every stretched
file is measured on the same stars. For each star, the green brightness is traced outwards in
0.5 px rings and compared with the sky right around the star (the mean of rings 30-35 px out),
not with one sky level for the whole image. A star sitting on nebula never fades to the dark-sky
level, and measuring against it inflates every star in the bright parts of the frame.

Three numbers, medians per brightness group:
  peak   the brightest pixel. ~1.0 means the core is clipped to a flat white disc.
  r85    core radius: where the star falls to 85% of its height above the local sky.
  fade   where the star melts into the sky: local sky + 0.1.
  core   r85 / fade, the core's share of the star. The number the eye reads as "big star".
Session 08: plain HistogramTransformation stretch peak 0.999, core 31-37%; MaskedStretch peak
0.85-0.86, core 19-20%, with fade within 1-2 px of each other.

Reads uncompressed XISF only (PixInsight's default save).
"""
import re
import struct
import sys

import numpy as np
from scipy import ndimage as ndi

BOX, STEP = 35, 0.5
GROUPS = ((0, 30), (30, 100), (100, 300))


def read_xisf(path):
    with open(path, 'rb') as f:
        assert f.read(8) == b'XISF0100', path
        n = struct.unpack('<I', f.read(4))[0]; f.read(4); xml = f.read(n).decode()
        a = dict(re.findall(r'(\w+)="([^"]*)"', re.search(r'<Image\b[^>]*>', xml).group(0)))
        assert 'compression' not in a, f'{path}: compressed XISF is not supported'
        w, h, c = map(int, a['geometry'].split(':')); _, pos, size = a['location'].split(':')
        f.seek(int(pos)); return np.frombuffer(f.read(int(size)), '<f4').reshape(c, h, w)


def pick_stars(green, n=300):
    peaks = (green == ndi.maximum_filter(green, 15)) & (green > np.percentile(green, 99.9))
    ys, xs = np.nonzero(peaks)
    inside = (ys > BOX) & (ys < green.shape[0] - BOX - 1) & (xs > BOX) & (xs < green.shape[1] - BOX - 1)
    ys, xs = ys[inside], xs[inside]
    order = np.argsort(green[ys, xs])[::-1][:n]
    return ys[order], xs[order]


yy, xx = np.mgrid[-BOX:BOX + 1, -BOX:BOX + 1]
RR = np.hypot(yy, xx)
RINGS = [(r, m) for r in np.arange(0, BOX, STEP) if (m := (RR >= r) & (RR < r + STEP)).any()]  # some are empty near 0
RADII = np.array([r for r, _ in RINGS])


def crossing(p, level):
    """First radius where the profile drops below level, interpolated between rings."""
    for i in range(1, len(p)):
        if p[i] < level:
            return RADII[i - 1] + (RADII[i] - RADII[i - 1]) * (p[i - 1] - level) / (p[i - 1] - p[i])
    return np.nan


def star_shape(green, y, x):
    cut = green[y - BOX:y + BOX + 1, x - BOX:x + BOX + 1]
    p = np.array([cut[m].mean() for _, m in RINGS])
    sky = p[RADII >= 30].mean()
    peak = green[y - 1:y + 2, x - 1:x + 2].max()
    r85, fade = crossing(p, sky + 0.85 * (peak - sky)), crossing(p, sky + 0.1)
    return peak, r85, fade, r85 / fade


if __name__ == '__main__':
    ys, xs = pick_stars(read_xisf(sys.argv[1])[1])
    for path in sys.argv[2:]:
        g = read_xisf(path)[1]
        s = np.array([star_shape(g, y, x) for y, x in zip(ys, xs)])
        print(path)
        for a, b in GROUPS:
            peak, r85, fade, core = np.nanmedian(s[a:b], axis=0)
            print(f'  stars {a:3d}-{b:3d}: peak {peak:.3f} | r85 {r85:4.1f} px | fade {fade:4.1f} px | core {core * 100:3.0f}%')
