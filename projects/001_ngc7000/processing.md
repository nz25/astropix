# Processing template

From calibrated frames to a finished image, in PixInsight. Written while processing session 08
(NGC 7000, 150 x 120 s, gain 50, offset 15, -10 C, 2026-10-05), so every step carries what
actually happened there as a worked example.

Each step has four parts:

- **Do** -- what to click and which settings.
- **Why** -- one sentence, tied to something this project measured.
- **Check** -- what to look at to know it worked.
- **Session 08** -- what happened.

Saved process icons (`.xpsm`) sit next to this file. Load them instead of retyping settings.

## Frames for session 08

| type | count | settings | notes |
|---|---|---|---|
| Bias | 120 | gain 50, offset 15, -20 C set, ~-11.5 C achieved | archive set, 2026-08-16 (`Z:\pix\_astro\raw\_by_type\bias`) |
| Flat | 50 | gain 50, offset 15, 3 s, cooler off (+2 to +3.5 C) | shot 2026-10-06 08:25 |
| Light | 150 | gain 50, offset 15, 120 s, -10 C | meridian flip after frame 28 |
| Dark | none | | not needed, see step 1 |

Flats checked before stacking: step 16 on all four planes in all 50 frames (white balance off),
plane medians R 1845 / G 1972 / B 1167 counts, nothing clipped, level stable to 0.4%.

## 1. Load frames and build the master bias (WBPP)

**Do.** WBPP (Script > Batch Processing > WeightedBatchPreprocessing). Add Bias, Flats, Lights.
Bias integration: defaults -- average, auto rejection, no weighting, no normalisation.

**Why.**
- **No darks.** Dark current at -10 C is at most 0.0005 e/px/s, about 0.06 e in a 120 s sub,
  against 130-230 e of sky. Bias alone sets the zero.
- **Flats warm is fine.** The bias level moves about 0.16 counts per 10 C; 12 C of difference
  is ~0.2 counts against a flat of 1100+ counts. Dark current over 3 s is nothing even warm.
- **A bias library works.** The bias does not need to be from the same night, as long as gain
  and offset match and the zero level checks out. Session 08 used 120 archive bias frames from
  2026-08-16: plane means 64.74-64.76 counts, against session 08's own 40 bias at 64.73-64.75.
  The gap, 0.012 counts, is a tenth of the frame-to-frame wobble (0.13). Seven weeks, no drift.
- **Master bias noise needs dithering.** One bias has 0.92 counts of read noise; 120 averaged
  give ~0.08 counts (40 would give ~0.15). That is in every light, so stacking alone cannot remove it, and the
  stack's own noise is ~0.17 counts. Dithering moves it to a different sky patch at every dither
  position after alignment, so it averages away -- over the number of positions, not frames.

**Check.** Before using library bias: same gain and offset, value step 16 on all four planes,
plane means within ~0.1 count of a bias from the same night. In WBPP, all bias frames show up in
one group, and flats and lights match its gain.

**Session 08.** 120 archive bias, defaults kept.

## 2. Master flat

**Do.** WBPP flat integration: defaults -- average, multiplicative normalisation, auto
rejection. No flat darks.

**Why.**
- **Bias is enough for flats.** WBPP subtracts the master bias first. 3 s of dark current is
  nothing, even warm, so flat darks add nothing.
- **Normalisation absorbs a drifting panel.** Every flat is scaled to the same level before
  averaging.
- **50 flats are plenty.** One green flat holds ~10,600 e- (1972 counts x 5.39 e-/count), so
  ~1.0% shot noise per pixel; 50 averaged give ~0.14% (blue ~0.18%). On the sky background
  that is ~0.05 counts against the stack's ~0.17, and dithering spreads it too.
- **The panel's colour is harmless.** The panel is not white: B 1167, G 1972 counts. If the
  flat is scaled by one shared factor instead of one per CFA channel, blue is boosted ~1.69x
  against green. That is one constant per channel -- a colour cast, and colour calibration
  after stacking removes exactly that. Vignetting and dust are fixed either way. ImageCalibration
  calls the option *Separate CFA flat scaling factors*; WBPP does not show it.

**Check.** The master flat shows a smooth falloff to the corners and dust donuts, with no stars,
no gradient from the panel, and nothing clipped.

**Session 08.** 50 flats, defaults kept.

## 3. Calibrate lights

**Do.** WBPP calibration tab, lights: output pedestal **automatic**, limit **0.0001**.

**Why.** Subtracting bias can push pixels below zero, and PixInsight clips them, which lifts the
dark end of the noise and skews the background. Automatic adds a pedestal only if more than
0.01% of pixels would clip. At 120 s the dimmest plane, blue, sits ~28 counts above zero (1.24
e-/px/s x 120 s / 5.39 e-/count) against ~2.5 counts of noise -- ~11 sigma of headroom -- so
only dead pixels go negative and none is usually added. Shorter subs or a darker sky shrink that
headroom.

**Check.** The log says whether a pedestal was added, and how big. Blue/green sky ratio on one
calibrated light: the raw ratio (~0.58 for session 08) means per-channel flat scaling; ~0.98
means one shared factor (step 2) -- harmless, colour calibration removes it.

**Session 08.** Defaults kept. No pedestal was added to any frame. The stack's background is
R 43.9 / G 46.2 / B 27.1 counts, so B/G is 0.588 against 0.58 raw: per-channel flat scaling.

## 4. Cosmetic correction

**Do.** Nothing in WBPP. Its automatic cosmetic correction finds hot pixels from the **master
dark** -- with no darks it warns *"Cosmetic Correction requires a master dark"* and does not run.

**Why that is fine.**
- **Few hot pixels at -10 C.** Dark current is ~0.0005 e-/px/s.
- **Rejection removes them.** A hot pixel lands on a different sky patch at every dither
  position, so across the stack it is the odd one out. Session 08 dithered every 4th frame: ~4
  of 150 values high at each spot, still rejectable, with less margin than every frame.
- **Fallback.** The standalone CosmeticCorrection process can auto-detect hot pixels from the
  lights alone, run before WBPP. Keep its sigma high (~10): the rig samples at 2.27"/px (2.9 um
  at 263 mm), a star is ~1.5 px FWHM in good seeing, and same-colour CFA neighbours are 2 px
  apart, so a star core can look like a hot pixel.

**Check.** Master at 1:1 on dark background: no single coloured dots, and no short parallel
streaks all one way ("walking noise", hot pixels dragged by guiding drift).

**Session 08.** Skipped -- no darks.

## 5. Debayer

**Do.** CFA pattern **auto**, method **VNG**.

**Why.** Auto reads `BAYERPAT` from the header (RGGB, checked). VNG (variable number of
gradients) interpolates the missing colours, and keeps edges better than bilinear.
**Later: Bayer drizzle** skips the interpolation and builds colour from many dithered frames.
It needs many dither positions -- session 08 has ~38 (150 frames, every 4th dithered) -- and
the small stars would gain from it. A second run, once the basic stack works.

**Session 08.** Defaults kept.

## 6. Register

**Do.** WBPP: subframe weighting on, **PSF Signal Weight**. Image registration on, **reuse
reference frames off** on a first run.

**Why.**
- **PSF Signal Weight** scores each frame by its stars' signal against the noise, so haze,
  poor seeing or a brighter sky earn less say. It judges stars, not the faint nebula, but the
  things that hurt one hurt the other.
- **Reference off on a first run.** WBPP then picks the best-weighted frame as the reference.
  Turn it **on** when re-stacking with frames added later (a second night), so the new stack
  lands on the same pixel grid and old crops or masks still fit.
- **The meridian flip needs nothing.** Registration handles the 180 degree turn.

**Check.** In the WBPP log, the spread of weights: one clear night should give weights within
about 2x of each other. A wider spread means the night changed.

**Session 08.** All 150 registered, flip included. Weights 0.197-0.410, median 0.337: a 2.1x
spread, at the edge of one steady night. Reference picked: frame 0062.

## 7. Integrate

**Do.** WBPP image integration: **autocrop on**, **automatic integration mode on**. **Local
normalisation on.** Post-calibration tab: channels **combined RGB**, drizzle **disabled**, fast
integration **off**.

**Why.**
- **Fast integration off.** It is a shortcut for hundreds or thousands of very short subs, and
  it gives up what the steps above chose: its weighting is none, and its lighter alignment and
  rejection do not match the full path. 150 frames on the full path take minutes.
- **Combined RGB** stacks the debayered colour frames; separate channels is for unusual
  processing. **Drizzle** waits for the Bayer-drizzle second run (step 5).
- **Local normalisation** matches each frame's background to the reference, region by region,
  before stacking. Plain normalisation fixes one level per frame; LN also fixes a gradient that
  changes across the night, because the field turns against the horizon and light pollution
  arrives from a different side. Frames that agree except for noise let rejection do its job.
  It does not remove the reference's own gradient -- that is still a post-stack step. Watch
  for blotches around large bright structures.
- **LN interactive mode off, reuse reference off.** The LN reference matters more than the
  registration one: every frame is matched to its background, so its gradient is the one left in
  the master. Automatic picks from the best-weighted frames, which favour low sky anyway. Use
  interactive mode on a night with a clearly better stretch (moon setting, haze clearing) and
  pick a frame from it by hand.
- **Autocrop.** Dithering and the meridian flip mean the frames do not overlap perfectly. The
  edges hold fewer frames, so they are noisier and ragged; autocrop cuts to the area every frame
  covers.
- **Automatic mode** picks the rejection method from the frame count. Rejection throws out values
  that disagree with the stack: satellites, planes, cosmic rays and -- with no darks -- hot
  pixels. Dithering is what makes hot pixels rejectable: after registration they land on a
  different sky patch at every dither position.
- **Stacking is close to ideal.** Dithered every frame (session 06), the measured stacking
  efficiency was 0.96-1.02 of ideal up to 18 frames (`rig/results/stack_constants.json`). Every 4th
  frame (session 08) it reads ~0.90 at 32 and 56 frames (`rig/results/cadence_constants.json`):
  ~40% of a single frame's green noise is fixed to the sensor, and frames sharing a position
  carry it together.
- **Debayering before registration is fine here.** WBPP debayers, then registers. The
  never-debayer-first rule is for measuring noise, not for making a picture.

**Check.** The log names the rejection method and the rejected fraction per channel: a few
tenths of a percent is normal. A satellite trail should be gone from the master. The background
is smooth, with no blotches.

**If WBPP dies at the stack.** Everything before it is on disk. Run ImageIntegration by hand:
- add the 150 `_c_d_r.xisf` files from `registered\...`, and their `.xnml` files with
  *Add L.Norm. Files*;
- combination Average, normalisation Local normalization, weights PSF Signal Weight;
- rejection ESD (WBPP's automatic choice from 25 frames up), rejection normalisation Local
  normalization, ESD defaults;
- keep rejection maps on.

There is no autocrop on this route, so crop by hand afterwards (step 8).

**What the `.xnml` files hold.** One per frame: the reference path, plus two 60 x 34 grids per
channel (one cell per 64 x 64 px).
- **Scale:** one number per channel here, because local scale corrections are off.
- **ZeroOffset:** a smooth background map.

Integration uses pixel x scale + offset. The LN reference is not one frame: WBPP stacks the 20
best-weighted frames into `master\LN_Reference_...xisf`.

**Session 08.** LN on: the sky moved ~15% through the night (green 2.26 -> 2.08 -> 2.33
e-/px/s at 19:19 / 21:32 / 23:45 UTC, blue 1.37 -> 1.21 -> 1.30; `rig/results/cadence_frames.csv`).
- **The LN files show it.** Green offset -5.9 counts at frame 1, +0.1 at frame 62 and -10.3 at
  frame 150, against a reference sky of ~44 counts. Star scale went from 0.965 to 1.052 in green
  and 1.073 in blue: the target set, and air takes out more blue. The local part, the gradient
  difference across the frame, was at most ~1.4 counts, ~3% of the sky.
- **The first run crashed the PC.** It was an 8 GB laptop: Intel graphics driver timeout, 0x116,
  24 minutes into the stack. Stacked by hand instead (above) on the new PC, in 18 min.
- **Rejection**, ESD, per channel R / G / B:
  - low 0.028 / 0.035 / 0.029%;
  - high 0.066 / 0.076 / 0.059%.

  Frames 87 and 108 had ~0.8% (trails). The low map is ~0.04% in the centre and 13-44% along the
  edges, where frames don't overlap.

## 8. Post-processing

Save after every step that changes the data, as a new numbered file: `01_crop`, `02_gradient`,
`03_colour`, and so on. 32-bit float. Never overwrite `integration.xisf`: it is the product of
the whole run above, and every later step can be redone from it, but not the other way round.
Stretching the *view* (the screen transfer function, STF) changes nothing and needs no save.

### 8a. Crop

**Do.** Find the margins from the low rejection map. Crop with Process > Geometry > Crop:
pixel units, negative margins. Or use DynamicCrop: width, height and centre, angle 0, then the
green tick.

**Why.** The edges hold fewer frames, because dithering and the flip shift each frame a little.
Fewer frames means more noise there, and a step in the background where the count changes.
Gradient removal and colour calibration would both fit that step as if it were sky. The low
rejection map shows it plainly: the edge strips reject far more than the centre.

**Check.**
- The cut edges are clean: at 1:1 there is no ragged or noisier band left along any side.
- **Unlink the STF** (chain icon off in ScreenTransferFunction, then auto-stretch) before judging
  dark sky. Linked, an uncorrected colour stack looks green, because green is the brightest
  channel. That cast is normal before colour calibration and is not a fault.
- At 1:1 on dark sky: an even, fine grain is good. Many single coloured dots mean hot pixels got
  through. Diagonal colour streaks mean walking noise.

**Session 08.** Margins top 111, bottom 96, left 68, right 92, giving 3680 x 1953 (the box where
the green low rejection map falls under 1%). `post\01_crop.xisf` is a plain cut of the stack,
pixel for pixel. The low rejection inside its outer 20 px is 0.03% on all four sides, the same as
the centre. Background R / G / B 44.1 / 46.3 / 27.2 counts. Dark sky at 1:1: even grain, no dots,
no streaks.

### 8b. Gradient removal (DBE)

**Do.** Open the crop, never the full stack. Process > BackgroundModelization >
DynamicBackgroundExtraction. Click the image to attach it. Place 12-16 samples by hand on the
darkest sky: corners, edges, dust lanes, off stars. Do not use automatic sample generation.
- **Correction: Subtraction.** The default is None, which only builds a model and changes nothing.
- **Smoothing 0.5** (default 0.25).
- Tolerance 0.5 and shadow relaxation 3 (defaults).

Save the corrected image and the background model, both.

**Why.**
- **Sky glow adds**, so it is subtracted. Division is for flat-like faults, such as vignetting the
  flats missed.
- **Every sample is taken as empty sky.** One on faint nebula, and the nebula is subtracted.
  So place samples by hand, where you are sure.
- **Smoothing** is how stiff the model is. A real gradient is a gentle tilt, so a stiff model
  can follow it and cannot bend round a bad sample.
- **Tolerance** is how far above a sample's background a pixel may sit before it is thrown out.
  Raise it a little (0.75, 1.0) only if samples turn red, meaning rejected. **Shadow relaxation**
  is the same for dark pixels, which are only noise, so it lets them through more easily.
- **Sample radius** is how big each sample is. A bigger one averages more sky; keep stars out of it.

**Check.**
- The **model** is a smooth tilt, with no nebula shapes in it. Stretch it to see.
- The corrected image's corners agree better than before.
- The DBE settings are stored in the model file's processing history. That is enough to see what
  ran.

**Session 08.**
- **The first run did nothing.** It ran on the uncropped stack with correction left at None, and
  its "result" was the stack itself, pixel for pixel. Caught by checking the file. Deleted.
- **Second run, on `01_crop`:** subtraction, 17 samples, radius 5, smoothing 0.5.
- **The model is a gentle tilt.** Spans 1.8 / 1.3 / 0.8 counts R / G / B. A plane fits the green
  model to 0.18 counts rms.
- **Corner spread** (the most minus the least of the four corners) went 1.15 -> 0.98 R,
  0.96 -> 0.51 G, 0.59 -> 0.23 B counts. Red improved least: the top-left corner sits ~1 count
  above the others.
- **The sky moved down to ~4-6 counts** (from 44 / 46 / 27). With normalisation off, subtraction
  takes away the sky level too, not just the tilt. Nothing clipped at zero. The result was
  rescaled to [0, 1], since one star reaches 1.0.
- **What's left is nebula.** Green tiles span 2.7-7.5 counts, and the bright part matches the
  nebula, not a corner.
- Files: `post\02_gradient.xisf` and `post\02_gradient_model.xisf`.

### 8c. Plate-solve

**Do.** Script > ImageAnalysis > ImageSolver on the gradient-corrected image. Most fields
fill from the file: centre RA / Dec, focal length, pixel size. Catalogue Gaia DR3, local if
installed. **Distortion correction on.**

**Why.** Colour calibration measures stars it knows from a catalogue, so it has to know exactly
which star is which. Distortion correction maps how a wide field bends towards the edges, so the
match holds in the corners too.

**Check.** The console says solved, with a resolution near **2.27"/px** (the rig's design value),
a focal length near 264 mm and thousands of matched stars at well under 1 px RMS.

**Session 08.** Solved on the laptop, PixInsight 1.9.2, local Gaia DR3. 6838 stars, RMS
0.42 px, 2.266"/px, focal 263.92 mm. Field 2 deg 19' x 1 deg 14'. Rotation 178 deg, so north is
down: turn it 180 deg at the very end, for looks only. The solution lives in the open image's
keywords and properties, so save the file after solving, or it is lost.

### 8d. Colour calibration (SPCC)

**Do.** Process > ColorCalibration > SpectrophotometricColorCalibration, on the solved image.
- Catalogue **Gaia DR3/SP** (local, separate from the DR3 the solver uses).
- Filters **Sony Color Sensor R / G / B**, QE curve **Ideal QE curve**: the Sony curves already
  hold the sensor's response.
- White reference **Average Spiral Galaxy**. Narrowband mode off. Generate graphs on.
- **Background neutralisation on, with a region of interest** on the darkest sky: tick *Region
  of Interest* and give a box, or pick it with *From Preview*. Never leave it on the whole image
  when nebula fills the frame.

Save the graphs (as PDF) next to the image.

**Why.**
- **SPCC fixes the star colours.** It measures thousands of stars, compares their red/green and
  blue/green with what their Gaia spectra say they should be through these filters, and sets one
  factor per channel so that a reference "white" comes out white.
- **Background neutralisation fixes the sky colour.** It shifts each channel so the reference
  sky comes out grey. Factors scale, the shift adds. Use the whole image and it neutralises
  whatever the image is mostly made of; here that is red nebula, so true sky turns cyan.

**Check.**
- The graphs: stars along a tight line in both plots, with a few strays.
- The white balance factors in the console or PDF.
- On dark sky, R, G and B come out within a few per cent of each other.

**Session 08.** 2730 stars. Factors R / G / B 0.6376 / 0.7094 / 1.0000: against green, red x0.90
and blue x1.41. Blue was weak all along: the raw sky had B/G 0.58, and blue is where the sensor
and the air both lose most. Both fits are tight; the B/G sigma of 0.36 is a handful of strays.
- **The first run neutralised on the whole image** (region of interest off). The whole image came
  out exactly grey (3.59 / 3.56 / 3.56 counts), and dark sky came out cyan: R/G 0.85-0.95 in
  the corners.
- **Redone from `02_gradient`**, region of interest on the darkest 300 x 300 box: left 1250, top
  50, so X0 1250, Y0 50, X1 1550, Y1 350 (sky there 2.31 / 2.70 / 2.81 counts before
  calibration). Same factors. That box now reads 1.47 / 1.46 / 1.46 counts, and the next three
  darkest boxes are within 7% of grey.
- **The corners lean red**: R/G 1.13-1.21, blue within 6% of green. That is mostly the faint
  hydrogen-alpha glow round the nebula, so only the darkest patch is empty sky. The top-left
  is the reddest (1.21), and it is also the corner gradient removal left ~1 count red. Judge it
  after the stretch: if top-left looks pinker than the other three, that part is gradient.
- **Save As, every time.** The redo was run but not on disk until it was saved with Save As, by
  name, into `post\`. Check the file's time before moving on.

### 8e. Stretch

**Do.** Process > IntensityTransformations > MaskedStretch, on the colour-calibrated file:
- Target background **0.10**, iterations **100**, colour mask type **Intensity**, the rest
  default.
- Apply, **reset the STF**, Save As `04b_stretch_masked`.
- Then measure the stars:
  `.venv/Scripts/python.exe lib/tools/star_core.py 03_colour.xisf 04b_stretch_masked.xisf`

The plain stretch was the first way this was done. It is kept below because noise and sky
numbers were judged on it.
- ScreenTransferFunction with the channels **linked** (chain icon on), auto-stretch.
- Drag its triangle onto the bottom bar of HistogramTransformation.
- **Reset the STF**, then apply HistogramTransformation. Save As `04_stretch`.

**Why MaskedStretch.**
- **A plain stretch clips star cores.** It lifts everything by the same curve, so a bright
  star's centre lands at 1.0, a flat white disc. A flat-topped star reads as a big solid ball.
- **MaskedStretch stretches in many small steps.** Each step is held back where the image is
  already bright, so star centres stay below white and taper smoothly. They read as a point
  with a glow.
- **The edge of a star barely moves.** Where a star melts into the sky is set by the faint
  wings, and every stretch strong enough to show this nebula lifts those. What the eye calls
  "big" is the **core**, so the core is what to measure.
- **The cost is nebula.** It comes out ~15% weaker against the noise. Curves win most of it back.
- **Colour mask type Intensity** judges brightness as the mean of R, G, B. Switch to Value (the
  largest of the three) only if stars come out with a clipped colour core.

**Why, for any stretch.**
- **Linked, now.** The colours are calibrated, so one stretch for all three keeps them.
  Unlinked stretches each channel on its own and undoes the calibration; it is only for peeking
  at an uncalibrated stack.
- **Reset the STF** after applying, or the screen stretches an already stretched image and
  everything looks blown out.
- **From here the image is no longer linear.** The pixel values stop being proportional to light,
  so anything that needs that comes before this step.
- **The auto stretch often goes too hard.** If the sky is grainy or bright, undo and raise the
  midtones value a little (e.g. 0.002 -> 0.003). Darker is the safe side: later steps can lift
  the sky, but not take noise back out.

**Check.**
- The sky is dark grey, not black.
- Shadow clipping is ~0.01% or less: HistogramTransformation shows the count under the shadows
  box.
- The four corners match in colour.
- **Stars, from `star_core.py`.** These are taste numbers, set by eye on session 08:
  - **peak below ~0.9** means the core is not clipped. This one is a hard line.
  - **core share ~20% or less** is the main one. Core share is where the star falls to 85% of
    its height, divided by where it melts into the sky.
  - **fade radius**, how far the glow reaches, matters least.

**Session 08, MaskedStretch** (`04b_stretch_masked`), by eye "so much better":

| Stars | Stretch | Peak | Core r85 | Fade | Core share |
|---|---|---|---|---|---|
| brightest 30 | plain | 0.999 | 4.9 px | 13.9 px | 37% |
| | masked | 0.863 | 2.4 px | 13.2 px | 20% |
| next 70 | plain | 0.999 | 3.7 px | 11.6 px | 35% |
| | masked | 0.864 | 1.9 px | 10.3 px | 20% |
| next 200 | plain | 0.998 | 2.4 px | 8.3 px | 31% |
| | masked | 0.850 | 1.4 px | 7.5 px | 19% |

- **Sky** 0.12 in green, not the 0.10 asked for. The background reference was not recorded in
  the file, so it likely measured the whole image, nebula included. Harmless.
- **Nebula above sky / sky noise** 4.29 in green, against 5.09 for the plain stretch.
- **Clipped blue pixels** 0.0017%, against 0.0195%.
- **A first, wrong measure** ran each star out to one sky level for the whole frame. Stars on
  nebula never reached it, so 135 of 300 hit the 35 px limit and the faint stars came out bigger
  than the bright ones. Measure against the sky right around each star.

**Session 08, plain stretch** (`04_stretch`): auto stretch, midtones 0.00227, shadows 0: nothing
clipped at either end.
- **Sky.** The neutral box reads 0.136 in all three channels. The nebula takes the image median
  to 0.24-0.28.
- **Grain.** Robust sigma on that sky is 0.035 G / B and 0.046 R: red has half as many pixels
  on the sensor as green, so it is noisier.
- **Corners lean red** (R/G 1.11-1.16). By eye they match, so it is the hydrogen-alpha glow and
  not leftover gradient.
- **Noise reduction was skipped.** It is best done on linear data, before this step.
  MultiscaleLinearTransform was tried and dropped: too many settings to judge on a first image.
  - The one number worth keeping: its linear mask needs **amplification ~400** on this data, not
    the default 100. The faint nebula is only 3-4.5 counts linear, so at 100 the mask is white
    nearly everywhere.
  - **Judge a mask with the screen stretch reset.** Under an auto-stretch every grey looks white.
  - **Never apply with "Preview mask" ticked** to the main image: it replaces the picture with
    the mask.

  Learn noise reduction on its own, on a later target.

### 8f. Curves and saturation

**Do.** Reset the STF: the image is stretched now, so see it as it is. CurvesTransformation with
real-time preview on.
- **RGB/K curve:** a gentle S. Pull a point at 0.20 down a little, push a point at 0.60 up a
  little.
- **S (saturation) curve:** lift the middle, 0.50 -> ~0.60.

Apply, Save As `05_curves`.

**Why.**
- **The S curve** darkens the sky and lifts the nebula, so the two separate.
- **Saturation** brings out colour that the stretch left muted. It lifts the colour of the noise
  too, so it is the step that shows whether noise reduction was needed.
- **The data sets the ceiling.** With no filter, faint nebula sits on top of every star and all
  the sky glow, and comes out brown, not red. Pushing harder only buys grain. A dual-band filter or
  many more hours raise the ceiling; processing does not.

**Check.**
- The sky is dark grey, not black: about 0.08-0.12 is the range. Lower starts to clip faint
  nebula.
- No new coloured blotches in the dark sky at 1:1.
- **Star peaks still below ~0.9.** The RGB/K curve lifts the top end and can push star cores
  back to clipped white, undoing the masked stretch. Run `star_core.py` again on the curves file.
- The nebula is red-brown, not neon. Stars are near white with a hint of colour.

**Session 08.**
- **Curves applied.** RGB/K points (0.204 -> 0.140) and (0.602 -> 0.693); S point
  (0.488 -> 0.597).
- **The sky moved 0.136 -> 0.081.** That is the dark end of the range; don't go lower. Nothing is
  clipped to black.
- **Saturation.** The median rose 0.15 -> 0.27 over the image, and 0.12 -> 0.19 on dark sky.
- **The look.** Stars dominate the frame. Dust lanes are clear at the top-left. The nebula is a
  faint red-brown wash.
- **A second saturation pass** was added and re-saved into `05_curves`: S point
  (0.499 -> 0.610). The median saturation went 0.27 -> 0.34 over the image, and 0.19 -> 0.24 on
  dark sky.
  - That is past the 0.65 ceiling set for a single pass. It is a taste call, not an error.
  - **The sky colour noise is blotchy.** Averaging 4 x 4 px blocks only cuts it from 0.021 to
    0.016, where pure pixel noise would drop 4x. So it comes in clumps a few pixels wide: the
    mottle saturation brings out. This is what noise reduction would have fixed.

### 8g. Finish

**Do.** Process > Geometry > FastRotation > 180 deg if the solve said north is down. Save As
`06_final.xisf`. Export with Save As: JPEG at quality 90 for sharing, 16-bit TIFF for printing.

**Why.**
- **FastRotation** turns by exact multiples of 90 deg: it moves pixels, never resamples them.
- **Export is the last thing.** JPEG is 8-bit and lossy, so nothing is processed after it.

**Check.** `06_final` is `05_curves` turned, pixel for pixel. The JPEG and TIFF exist where you
think they are.

**Session 08.** `06_final.xisf` is exactly `05_curves` turned 180 deg. The rotation dropped the
plate solution from the file; solve again if the image needs annotating.
- Files: `post\03_colour.xisf`, `post\03_white_balance.pdf`.
