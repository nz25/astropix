"""Pixels to numbers, and the frame verdict those numbers support.

Nothing here opens a file.  Everything takes arrays and returns numbers, which
is why almost all of it is testable without a FITS file, a Z: mount, or a sky.

Three layers:

1.  `frame_features` reduces sampled blocks to numbers describing one frame,
    every statistic per CFA sub-plane (D4).
2.  `classify` turns one of those numbers plus two trusted inputs -- the
    exposure time, and the pedestal for the frame's gain -- into a frame type
    (D18, D50).
3.  `offset_state` turns a peer group's levels into which discrete black-level
    state each frame sits in (D60).  It is a *rejection* rule rather than a
    description: a frame in a far state has a level that is about the camera
    and not about the light, and any measurement that differences two levels
    must know which of them to trust.

**Units are ADC counts** -- see the units rule in `CLAUDE.md` (D41).  `to_adc`
is the only conversion in the project, and `frame_features` applies it once,
after checking the container is the one we think it is.  Everything downstream
of that line is in counts; nothing below needs to remember a factor of 16.

**Only `level` is read by the classifier.**  Everything else `frame_features`
returns is description: it exists to make the corpus queryable and to be
explained in notebook `02`, and no branch below consults it.  That is a
deliberate narrowing (D50) -- the classifier used to argue from bright-pixel
shape, and that argument failed exactly where it mattered most.

`frame_features` also returns a whole-frame summary -- `mean`, `median`, `min`,
`max`, `std` over the pooled sample.  **`std` there is across the CFA planes and
is therefore dominated by channel balance**, not by noise: across the archive it
runs a median 14.5x `sigma` on flats and 10.3x on lights, while on bias and dark
-- which have no colour -- the two agree at 0.6-1.2x.  `sigma` is the
uncontaminated per-plane counterpart, and the two sit side by side so that gap
can be seen rather than asserted.  It is the whole reason D4 exists.

**The `sigma` here is MAD, and MAD is the wrong estimator for noise.** MAD is an
order statistic of quantised deviations, so it can only return multiples of
1.4826 counts -- one quantiser step -- and read noise on this rig lives below
that (D24, whose arithmetic is in the older stored units).  It is kept as a
*description* of a frame's per-plane scale, and because a calibration frame
whose MAD has left the floor has something wrong with it: across 2,497
zero-light frames in the archive exactly one does, and it is also the one with
structure and colour it should not have.  It is not a noise measurement and
nothing may feed it to a fit.  The real estimator is build step 2 and will land
beside it.
"""

from __future__ import annotations

import numpy as np

from . import spatial

MAD_TO_SIGMA = 1.4826

# --- units (CLAUDE.md, D41) --------------------------------------------------
ADC_SHIFT = 4                    # stored = ADC count << 4
ADC_FULL_SCALE = 4095            # 12 bits; the project's unit of pixel value
STORED_FULL_SCALE = 65535        # the container only -- see the four exceptions

# --- classifier thresholds (calibrated in rig/notebooks/01) ------------------
BIAS_MAX_EXPTIME = 0.01     # s; a bias is the shortest exposure the camera takes
FLAT_MIN_LEVEL = 0.15       # fraction of full scale above pedestal, so unit-free
FLAT_MAX_EXPTIME = 5.0      # s; measured -- every flat in the archive is 1-3 s
DARK_MAX_ABOVE_PEDESTAL = 1.5    # counts; the archive gap runs 1.00 -> 1.75 (D50)

# --- quality, not type (D25, D27) --------------------------------------------
SATURATED_FRAC = 0.5        # clipped everywhere; recorded, never classified on


def to_adc(a):
    """Stored file values -> native ADC counts.  Exact, or it raises.

    The only unit conversion in the project (D41).  It refuses rather than
    truncates, because a frame whose low bits are set did not come from this
    camera's raw path, and silently shifting it away would turn "a file we do
    not understand" into a plausible number -- the exact failure mode this
    project keeps legislating against.
    """
    a = np.asarray(a)
    if np.any(a & ((1 << ADC_SHIFT) - 1)):
        raise ValueError("values are not all multiples of 16; "
                         "not this rig's raw output")
    return a >> ADC_SHIFT


def value_step(a):
    """The modal spacing between adjacent distinct values in one CFA plane.

    On this rig it must be 16: the ADC produces 12 bits and the container
    stores them shifted, so nothing between two stored codes exists.  The
    number is a *fingerprint*, and the thing it fingerprints is white balance
    (L01).  The camera ships `WB_R=55`, `WB_B=75` and applies them to RAW16
    before the data reaches us, which multiplies each plane by a different
    factor and smears the step: greens stay at 16 while red reads 17 or 18 and
    blue reads 24.  That inflated read noise by ~17% at every gain, and it is
    invisible in every other statistic.

    Per plane, never on the mosaic -- pooling four differently-scaled planes
    gives a step of 1 and tells you nothing.  Take it on a zero-light frame,
    where the distribution is narrow enough that adjacent codes are all
    populated.
    """
    u = np.unique(np.asarray(a))
    if u.size < 2:
        raise ValueError("need at least two distinct values to measure a step")
    gaps, counts = np.unique(np.diff(u.astype(np.int64)), return_counts=True)
    return int(gaps[np.argmax(counts)])


def sky_level(a, window_sigmas=6.0, min_px=1000):
    """The modal level of one CFA plane of sky background, in ADC counts.

    `F_sky` is defined on the mode and not on the mean or the median
    (`rig/protocols/06-sky-pair.md`, rule 3), and the reason is the shape of the
    tail rather than a preference between averages.  A sky box on a real field
    is a symmetric noise core with light added to one side of it: stars drag
    the mean, unresolved nebulosity drags the median, and neither drags the
    peak.  The mode is where the background actually sits.

    Measured on a histogram at the ADC's own spacing -- one bin per count,
    because there is nothing between two codes -- with the peak refined by a
    parabola through it and its two neighbours.  That refinement is not
    decoration: at gain 50 in a 30 s sub the whole core spans about five
    codes, so the bare peak bin quantises `F_sky` at roughly 0.8 sigma, and a
    3% error in the sky rate is inside what L32 varies by across one night.
    The parabola is exact for a Gaussian core sampled on a regular grid, which
    is what a star-free box is once the pedestal is off it.

    The window is `window_sigmas` either side of the median, from a MAD
    bootstrap, with a floor of four counts.  It is there so the histogram spans
    the core rather than the star field: the peak bin is unaffected by what is
    outside it, but a range that reaches 4095 makes the bin search wasteful and
    an empty-neighbour parabola ill-conditioned.

    Raises on fewer than `min_px` pixels.  A mode estimated from a handful of
    samples is an order statistic of noise, and returning one silently is how a
    sky rate ends up being about the box size.
    """
    x = np.asarray(a, dtype=np.float64).ravel()
    if x.size < min_px:
        raise ValueError(f"{x.size} pixels is too few for a mode; need {min_px}")
    med = float(np.median(x))
    half = max(window_sigmas * MAD_TO_SIGMA * float(np.median(np.abs(x - med))), 4.0)
    edges = np.arange(np.floor(med - half) - 0.5, np.ceil(med + half) + 1.5, 1.0)
    counts = np.histogram(x, bins=edges)[0]
    if not counts.any():
        raise ValueError("no pixels inside the window; the plane is not sky-like")

    k = int(np.argmax(counts))
    peak = float(edges[k]) + 0.5
    if 0 < k < counts.size - 1:
        lo, mid, hi = (float(counts[k - 1]), float(counts[k]), float(counts[k + 1]))
        curvature = lo - 2.0 * mid + hi
        if curvature < 0:            # a real peak, not a plateau or a cliff edge
            peak += 0.5 * (lo - hi) / curvature
    return peak


def frame_features(blocks):
    """Reduce sampled blocks to the numbers the index stores about one frame.

    Every statistic is per CFA sub-plane (D4), and in ADC counts.  Level and
    spread are medians *across* blocks rather than pooled over them, so that a
    sky gradient or vignetting inflates `block_spread` -- where it is
    informative -- instead of contaminating `sigma`, where it would be a lie.

    `mult16_frac` is measured on the *stored* values and measured first,
    because it is the evidence that licenses the conversion applied right
    after it.  Reading it off converted data would be circular.
    """
    stored = np.concatenate([b.ravel() for b in blocks])
    # 12-bit ADC in a 16-bit container: the check, then the conversion it allows
    mult16_frac = float(np.mean(stored % (1 << ADC_SHIFT) == 0))
    if mult16_frac != 1.0:
        raise ValueError(f"only {mult16_frac:.6f} of values are multiples of 16; "
                         "not this rig's raw output")
    blocks = [to_adc(b) for b in blocks]

    per_plane = {p: {"med": [], "sig": []} for p in spatial.PLANES}
    block_meds = []

    for blk in blocks:
        planes = spatial.split(blk)
        meds = []
        for name, pl in planes.items():
            pl = pl.astype(np.float32)
            med = float(np.median(pl))
            sig = float(MAD_TO_SIGMA * np.median(np.abs(pl - med)))
            per_plane[name]["med"].append(med)
            per_plane[name]["sig"].append(sig)
            meds.append(med)
        block_meds.append(float(np.mean(meds)))

    med = {p: float(np.median(per_plane[p]["med"])) for p in spatial.PLANES}
    sig = {p: float(np.median(per_plane[p]["sig"])) for p in spatial.PLANES}
    level = float(np.mean(list(med.values())))
    sample = np.concatenate([b.ravel() for b in blocks]).astype(np.float32)

    feats = {
        # the only number `classify` reads
        "level": level,
        # Whole-frame summary, pooled across planes and blocks.  Context, not
        # evidence.  `std` in particular is a mixture of four colour
        # populations -- see the module docstring.
        "mean": float(sample.mean()),
        "median": float(np.median(sample)),
        "min": float(sample.min()),
        "max": float(sample.max()),
        "std": float(sample.std()),
        # the denominator behind every number in this row: the frame is
        # sampled, not read whole, so it will not match a full-frame tool
        "sampled_px": int(sample.size),
        "sigma": float(np.mean(list(sig.values()))),
        # large-scale structure: vignetting, amp glow, sky gradient
        "block_spread": float((max(block_meds) - min(block_meds)) / max(level, 1.0)),
        # measured above, on the stored values, before the conversion
        "mult16_frac": mult16_frac,
        "sat_frac": float(np.mean(sample >= ADC_FULL_SCALE)),
    }
    # Per-plane *medians* are stored; per-plane *spreads* are not.  Both are
    # computed per plane, because D4 is about how a statistic is computed and
    # not about how many columns it becomes.  The medians earn a column each:
    # they are the index's only colour, `level` is exactly their mean, and a
    # calibration frame whose planes disagree has a light leak.  The spreads
    # do not: across 2,497 zero-light frames the four are identical to the
    # digit in every single one, so `sigma` -- their mean -- loses nothing.
    for p in spatial.PLANES:
        feats["med_" + p.lower()] = med[p]
    return feats


def _known(x):
    """A header value, or None if there isn't one.  None and NaN mean the same
    thing here and must not be told apart by the caller."""
    if x is None:
        return None
    x = float(x)
    return None if np.isnan(x) else x


def classify(features, exptime, pedestal):
    """Decide the frame type from one measured number and two trusted inputs (D50).

    The whole argument is **how far the frame sits above its pedestal**, which
    is what "how much light reached the sensor" means once the offset the
    camera adds has been taken off.  Working from a difference rather than a
    level is what lets the same three thresholds hold at every gain.

    Order matters.  Exposure is a trusted capture setting, so the bias case is
    settled before any pixel argument is made.  A flat sits three orders of
    magnitude above the pedestal at an exposure of seconds; a frame that bright
    at minutes is sky, not a panel.  What remains is dark or light, and the
    archive separates them cleanly: 2,177 darks reach at most pedestal + 1.00
    counts, and 10,465 lights start at pedestal + 1.75.

    **`light` is the fallback, deliberately.**  Every frame the earlier
    branches do not claim lands there, because that is the harmless direction:
    a light wrongly called dark enters a calibration master and is subtracted
    from every science frame, while a dark wrongly called light is thrown out
    by registration.

    **Domain of validity.**  The dark branch holds only while dark current
    stays below the quantiser floor, which on this rig it does -- 480 s darks
    sit on the pedestal to the digit, identical to 3 s darks, at -20 and -10 C
    (L14).  Warm the sensor far enough and darks will climb into the gap; this
    function would then need a per-exposure allowance and is wrong without one.

    `pedestal` is the zero-light level for *this frame's gain*, in ADC counts,
    measured from bias frames -- which are settled by exposure alone, so there
    is no circularity.  It is a parameter rather than a constant because it is
    not a number this project has measured to publication standard yet, and
    because baking in the two gains the archive happens to use would break on
    the third.  Passing `None` returns "unknown" rather than guessing.
    """
    # A missing header value arrives as None from a header and as NaN from a
    # CSV round-trip.  Both mean "not known", and neither may reach a
    # comparison, because every comparison against NaN is False and the frame
    # would slide down to the terminal `light` on no evidence at all.
    exptime = _known(exptime)
    pedestal = _known(pedestal)
    if exptime is not None and exptime <= BIAS_MAX_EXPTIME:
        return "bias"
    if exptime is None or pedestal is None:
        return "unknown"

    above = features["level"] - pedestal
    if above >= FLAT_MIN_LEVEL * ADC_FULL_SCALE and exptime <= FLAT_MAX_EXPTIME:
        return "flat"
    if above <= DARK_MAX_ABOVE_PEDESTAL:
        return "dark"
    return "light"


# --- the offset state (rig/protocols/04-offset-state.md, rule 1) -------------
# Session 03 found the camera's black level occupying discrete states about one
# ADC count apart, and detected them against a fixed 0.5-count threshold.  That
# threshold is only correct if the step is 0.993, which is the thing session 04
# is testing, so the rule here derives its threshold from the data instead.
STATE_FLOOR_SIGMAS = 5.0     # threshold floor, in units of within-state scatter
STATE_SPLIT_SIGMAS = 3.0     # gap that separates two states while clustering
# 3 rather than 5 because the criterion is a gap between order statistics, not
# between centres: a hundred-frame group spreads ~2.5 sigma either side of its
# own centre, so a 5-sigma gap rule would need 10 sigma of separation to fire.
# H2 predicts 0.154 counts at gain 0 against a within-state scatter of ~0.014
# (session 03), which is 11 sigma -- resolvable at 3, marginal at 5.  Below
# that the group comes back with no separation, which is the honest answer and
# not a zero: see `offset_state`.


def offset_state(levels):
    """Which discrete black-level state each frame of one peer group sits in.

    `levels` is one level per frame in ADC counts -- a plane mean, or the mean
    over planes -- for frames sharing gain, offset, exposure and ROI.  A peer
    group is exactly that: the only frames whose level a frame has any right
    to equal.  Mixing settings here would call a pedestal difference a state.

    The rule (protocol 04, rule 1): a frame is in a far state when its
    departure from the group median exceeds **half the modal separation**,
    subject to a floor of **five times the within-state scatter**.  Neither
    number is assumed -- both are measured from the group -- because the size
    of the step against gain is the session's headline and a threshold that
    assumed it would be assuming the answer.

    The separation is estimated as the *smallest* spacing between adjacent
    state centres, not the mean or the median of them: states are a quantiser,
    so a skipped state gives a multiple of the unit and never a fraction of it.

    **There is a resolution limit and it is reported rather than hidden.**
    States closer together than `STATE_SPLIT_SIGMAS` times the scatter -- plus
    the spread of the group's own tails -- do not separate, and the group comes
    back with `separation` None.  That is "no state I can see", not "no state",
    and the two must not be published as the same thing: a null at low gain
    bounds the step at the resolution limit, which is the number to quote.

    MAD is used once, to bootstrap the scatter, and the module docstring's
    warning about it does not apply: these are plane *means* over ~260,000
    pixels, which are continuous, not the quantised per-pixel deviations that
    pin MAD to multiples of a code.

    Returns `departure`, the state `centres` found, their `separation` (None
    when the group occupies one state), the within-state `scatter`, the
    `threshold` those two imply, a boolean `far`, an integer `state` per frame
    (0 is the populated one), and `worst_steps` -- the largest departure in
    units of the separation, which is how a *third* state announces itself.
    """
    x = np.asarray(levels, dtype=np.float64)
    if x.size < 3:
        raise ValueError("a peer group needs at least three frames to have a "
                         "median, a scatter and something to compare with them")
    departure = x - np.median(x)
    scatter = float(MAD_TO_SIGMA * np.median(np.abs(departure)))
    if scatter <= 0:                      # over half the group identical to the digit
        scatter = float(np.std(departure, ddof=1))

    ordered = np.sort(departure)
    cuts = np.diff(ordered) > STATE_SPLIT_SIGMAS * scatter
    groups = np.split(ordered, np.flatnonzero(cuts) + 1)
    centres = [float(g.mean()) for g in groups]
    within = [g for g in groups if g.size > 1]
    if within:
        pooled = sum(float(np.var(g, ddof=1)) * (g.size - 1) for g in within)
        scatter = float(np.sqrt(pooled / sum(g.size - 1 for g in within)))

    separation = float(np.min(np.diff(centres))) if len(centres) > 1 else None
    threshold = (max(separation / 2, STATE_FLOOR_SIGMAS * scatter) if separation
                 else STATE_FLOOR_SIGMAS * scatter)
    state = (np.rint(departure / separation).astype(int) if separation
             else np.zeros(x.size, int))
    return {"departure": departure, "centres": centres, "separation": separation,
            "scatter": scatter, "threshold": float(threshold),
            "far": np.abs(departure) > threshold, "state": state,
            "worst_steps": (float(np.max(np.abs(departure)) / separation)
                            if separation else None)}


# --- noise and signal on registered stacks (contract 3) -----------------------
# The scale at which contract 3 measures noise, in plane pixels.  Resampling
# a dithered frame onto a common grid mixes each output pixel from several
# input pixels, so neighbouring pixels share noise and the per-pixel spread
# reads *low* -- a stack can then appear to beat sqrt(N), which no stack can.
# Averaged over 4x4 blocks most of that comes back, because a kernel that sums
# to one moves noise between neighbours rather than removing it: only what
# leaks across a block edge is lost.  Most, not all -- linear interpolation at
# a half-pixel shift still reads 0.81 of the truth at 4x4, against 0.375 per
# pixel (tests/test_stats.py) -- so a binned spread on registered frames is
# still compared against raw frames measured the same way, never trusted
# alone.  4x4 is also the right scale for the thing MISSION optimises: faint
# *extended* signal, not single pixels.
NOISE_BIN = 4
DIFF_CLIP_SIGMAS = 5.0


def bin_mean(a, k):
    """Average `a` over non-overlapping k x k blocks.

    Trailing rows and columns that do not fill a block are dropped, so the
    result is (h//k, w//k).  k=1 returns a float copy, so a caller can pass
    either scale through the same code.
    """
    a = np.asarray(a, dtype=np.float64)
    if k < 1:
        raise ValueError(f"a bin of {k} pixels is not a bin")
    h, w = a.shape[0] // k * k, a.shape[1] // k * k
    return a[:h, :w].reshape(h // k, k, w // k, k).mean(axis=(1, 3))


def diff_sigma(a, b, k=1, mask=None):
    """The noise of one of two equivalent images, from their difference.

    `a` and `b` are the same patch of sky on the same grid: two registered
    frames, or two stacks of the same size drawn from disjoint frames.
    Everything they share -- stars, nebula, the fixed pattern -- cancels in
    `a - b`, and what is left is their two noises added in quadrature, so one
    image's noise is the spread of the difference over sqrt(2).  It is the
    same estimator every bias pair in this project uses (`pixinsight.
    sigma_from_pair`), moved onto light frames, where it is the only way to
    separate noise from a signal that is everywhere.

    Measured at `k` x k binning (see `NOISE_BIN`).  A least-squares plane is
    taken off the binned difference first, because two stacks built at
    different hours of the night see a sky that moved: a gradient in the
    difference is sky, not noise, and binning makes it relatively larger.

    The spread is a standard deviation after a 5-sigma clip, and MAD only
    sets the clip.  Not MAD itself: the module docstring's warning applies,
    because a difference of two *raw* frames is whole counts and its MAD can
    only land on multiples of 1.4826.  The clip is there for the star cores
    that seeing changes, or an unregistered dither, leave in the difference;
    at 5 sigma it removes 6e-7 of a Gaussian, so it costs nothing where there
    are none.  The caller passes a region that lies inside every frame's
    footprint; a dither border of zeros inside it would be read as signal.

    **`mask` is for what the clip cannot reach.**  A star whose profile
    differs between the two images -- seeing, a clipped core, a registration
    misfit -- leaves a residue with a bright centre and faint wings.  The
    centre lands past 5 sigma and is clipped; the wings do not, and they widen
    the spread.  Pass a boolean array the shape of `a`, True where a star is
    (`spatial.star_mask`), and every block that touches a True pixel is left
    out *before* anything is fitted.  A whole block, not the masked pixels
    within it, because a part-masked block averages fewer pixels and its
    noise would not be the block noise being measured.
    """
    d = bin_mean(np.asarray(a, np.float64) - np.asarray(b, np.float64), k)
    if not np.all(np.isfinite(d)):
        raise ValueError("the difference has non-finite values")
    free = np.ones(d.shape, bool)
    if mask is not None:
        if np.shape(mask) != np.shape(a):
            raise ValueError(f"mask {np.shape(mask)} is not the shape of the image {np.shape(a)}")
        free = bin_mean(mask, k) == 0
    if free.sum() < 1000:
        raise ValueError(f"{free.sum()} binned pixels is too few for a spread")
    yy, xx = np.indices(d.shape)
    design = np.column_stack([np.ones(free.sum()), xx[free], yy[free]])
    y = d[free]
    keep = np.ones(y.size, bool)
    # Twice: the first plane is fitted through the stars as well, and a few
    # hundred bright residuals scattered at random tilt it by enough to show.
    for _ in range(2):
        resid = y - design @ np.linalg.lstsq(design[keep], y[keep], rcond=None)[0]
        dev = np.abs(resid - np.median(resid[keep]))
        scale = MAD_TO_SIGMA * float(np.median(dev[keep])) or float(resid[keep].std())
        keep = dev < DIFF_CLIP_SIGMAS * scale
    return float(resid[keep].std(ddof=1) / np.sqrt(2.0))


def extended_signal(signal, sky):
    """The faint extended signal in a box: its level above the sky's.

    Both are medians, and the reason is consistency rather than the case rule 3
    makes for a mode.  `sky_level` bins at one ADC count, which suits a raw
    sub; a stack's noise is a fraction of a count and that histogram would
    quantise it.  What a ranking needs is the *same* estimator in every cell,
    and the median is robust to the stars in both boxes.  The pedestal cancels
    in the difference, which is what lets two gains be compared at all.
    """
    return float(np.median(signal) - np.median(sky))


def peaks(image, positions, radius=1):
    """The brightest pixel within `radius` of each `(row, col)`: a star's peak.

    A box rather than the one pixel at the listed position, because a star
    followed from sub to sub by whole-pixel shifts lands up to a pixel off its
    listed core (`spatial.tile_offsets`), and because which pixel holds the
    peak moves with where the star falls inside it.  On a sub-plane a star is
    only a few pixels across, so that phase is most of why one star's peak
    scatters from sub to sub -- a caller wanting the star's typical peak takes
    a median over subs, not one sub.  The max is the right statistic for the
    star-colour constraint, which is about the one pixel that clips first.

    Raises if any box runs off the image, rather than reading a smaller box.
    """
    a = np.asarray(image)
    pos = np.asarray(positions, int).reshape(-1, 2)
    if len(pos) and ((pos < radius).any() or (pos[:, 0] >= a.shape[0] - radius).any()
                     or (pos[:, 1] >= a.shape[1] - radius).any()):
        raise ValueError(f"a box of radius {radius} runs off an image of shape {a.shape}")
    off = np.arange(-radius, radius + 1)
    rows = pos[:, :1, None] + off[None, :, None]
    cols = pos[:, 1:, None] + off[None, None, :]
    return a[rows, cols].reshape(len(pos), -1).max(axis=1)
