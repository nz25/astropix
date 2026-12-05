"""Synthetic frames, and the temp directory they live in.

Each frame is built to have the *feature* its type is defined by rather than
to look pretty: a bias is short, a dark sits on the pedestal, a light sits
above it, a flat sits far above it at an exposure of seconds.  That is what
the classifier is being asked about (D50).

Stars and hot pixels are still drawn into the light and the dark even though
nothing looks at their shape any more (D50).  They cost nothing and they keep
the fixtures honest as *frames*: a light with no stars in it would be a poor
thing to test a reader against.
"""

from __future__ import annotations

import atexit
import os
import shutil
import tempfile

import numpy as np
from astropy.io import fits as _afits

from astropix import stats

RNG = np.random.default_rng(20260827)

# Synthetic frames are written in **stored** units, on purpose: a synthetic FITS
# has to look like what the camera writes, or it stops exercising the conversion
# `frame_features` performs.  Features measured from them come back in ADC
# counts, 16x smaller (CLAUDE.md, D41).
STEP = 1 << stats.ADC_SHIFT
SENSOR_CEILING = stats.ADC_FULL_SCALE * STEP     # 65520 -- what the sensor can produce

# The zero-light level the bias and the dark are both written at, in ADC counts.
# `classify` takes this as an argument, so every test that classifies passes it.
PEDESTAL = 1232 // STEP                          # 77 counts

_TMP = None
_CACHE = {}


def tmpdir():
    """One temp directory for the whole run, cleaned up at exit."""
    global _TMP
    if _TMP is None:
        _TMP = tempfile.mkdtemp(prefix="astropix-test-")
        atexit.register(shutil.rmtree, _TMP, ignore_errors=True)
    return _TMP


def tmp_frame(kind):
    """A written frame of `kind`, made once and reused."""
    if kind not in _CACHE:
        _CACHE[kind] = write_frame(os.path.join(tmpdir(), kind + ".fit"), kind)
    return _CACHE[kind]


def _quantised(base, sigma, shape):
    """Noise on the ADC grid: values are always exact multiples of 16, because
    that is the only thing this camera can produce (see rig/notebooks/01)."""
    x = RNG.normal(base, sigma, shape)
    return np.clip(np.round(x / STEP) * STEP, 0, SENSOR_CEILING).astype(np.uint16)


def make_frame(kind, shape=(128, 128)):
    """A frame of each type, built to have the *feature* each type is defined by
    rather than to look pretty."""
    ny, nx = shape
    if kind == "bias":
        # The same pedestal as the dark, because that is what the pedestal *is*:
        # what the camera reads with no light and no time.  A fixture where bias
        # and dark sat at different levels would make the dark look like a light
        # the moment the pedestal is measured off the bias (D50).
        return _quantised(1232, 24, shape), 0.001
    if kind == "flat":
        return _quantised(30000, 300, shape), 3.0
    if kind == "saturated":
        # a light that ran into dawn: long exposure, clipped everywhere
        return np.full(shape, SENSOR_CEILING, np.uint16), 15.0
    if kind == "blown_flat":
        # the same pixels, but at a flat's exposure
        return np.full(shape, SENSOR_CEILING, np.uint16), 3.0
    if kind == "dark":
        a = _quantised(1232, 100, shape)
        # hot pixels: isolated single sites, the thing a star is not
        a[7::37, 5::41] = 40000
        return a, 60.0
    if kind == "light":
        a = _quantised(2000, 100, shape)
        # stars: 4x4 in the mosaic, so 2x2 within each sub-plane -- connected
        # both horizontally and vertically, which is the discriminator
        for y in range(6, ny - 6, 24):
            for x in range(6, nx - 6, 24):
                a[y:y + 4, x:x + 4] = 20000
        return a, 60.0
    raise ValueError(kind)


def write_frame(path, kind, shape=(128, 128), gain=252, ccd_temp=-10.0):
    data, exptime = make_frame(kind, shape)
    hdu = _afits.PrimaryHDU(data)
    h = hdu.header
    h["IMAGETYP"] = kind.capitalize()
    h["EXPTIME"] = exptime
    h["EXPOSURE"] = exptime
    h["GAIN"] = gain
    h["OFFSET"] = 15
    h["SET-TEMP"] = -10
    h["CCD-TEMP"] = ccd_temp
    h["BAYERPAT"] = "RGGB"
    h["EGAIN"] = 0.516568422317505
    h["DATE-OBS"] = "2026-08-27T00:00:00"
    h["INSTRUME"] = "ZWO ASI585MC Pro"
    hdu.writeto(path, overwrite=True)
    return path


def write_xisf(path, a, reserved=bytes(4), extra_images=0, **attrs):
    """A monolithic XISF file built from the specification, not from PixInsight.

    Section 9.2's layout: signature, little-endian header length, four
    reserved bytes, the XML header from byte 16, then the pixels attached at
    the offset the header names.  `attrs` override or add `Image` attributes,
    which is how a test makes the file a reader must refuse.
    """
    a = np.ascontiguousarray(a)
    fmt = {"uint16": "UInt16", "float32": "Float32", "float64": "Float64"}[a.dtype.name]
    offset = 4096
    image = {"geometry": f"{a.shape[1]}:{a.shape[0]}:1", "sampleFormat": fmt,
             "colorSpace": "Gray", "location": f"attachment:{offset}:{a.nbytes}"}
    if fmt.startswith("Float"):
        image["bounds"] = "0:1"
    image.update(attrs)
    tag = "<Image " + " ".join(f'{k}="{v}"' for k, v in image.items()) + "/>"
    xml = ('<?xml version="1.0" encoding="UTF-8"?>'
           '<xisf version="1.0" xmlns="http://www.pixinsight.com/xisf">'
           + tag * (1 + extra_images) + "<Thumbnail/></xisf>").encode()
    head = b"XISF0100" + len(xml).to_bytes(4, "little") + reserved
    with open(path, "wb") as f:
        f.write(head + xml)
        f.write(bytes(offset - len(head) - len(xml)))
        f.write(a.astype(a.dtype.newbyteorder("<")).tobytes())
    return path



def seeing_pair(seed=7, shape=(512, 512)):
    """Two images of one star field on a nebula, the seeing changed between
    them, plus a deep image of the same field to find the stars on.

    What `diff_sigma`'s mask is for: in `a - b` every star leaves a residue,
    a sharp centre the clip removes and wings it does not.  Noise is 5.0 in
    `a` and `b`, 1.0 in `deep`.  Returns `(a, b, deep, (rows, cols))`.
    """
    rng = np.random.default_rng(seed)
    yy, xx = np.indices(shape)
    cy = rng.uniform(10, shape[0] - 10, 150)
    cx = rng.uniform(10, shape[1] - 10, 150)
    flux = rng.uniform(50, 3000, 150)

    def stars(width):                   # each drawn in a box of +-10 px around it
        out = np.zeros(shape)
        for y, x, f in zip(cy, cx, flux):
            box = np.s_[int(y) - 10:int(y) + 11, int(x) - 10:int(x) + 11]
            out[box] += f * np.exp(-((xx[box] - x) ** 2 + (yy[box] - y) ** 2) / (2 * width ** 2))
        return out

    nebula = 200 + 0.2 * xx + 80 * np.exp(-((xx - 300) ** 2 + (yy - 200) ** 2) / (2 * 90 ** 2))
    a = nebula + stars(1.5) + rng.normal(0, 5.0, shape)
    b = nebula + stars(1.9) + rng.normal(0, 5.0, shape)
    deep = nebula + stars(1.7) + rng.normal(0, 1.0, shape)
    return a, b, deep, (cy, cx)
