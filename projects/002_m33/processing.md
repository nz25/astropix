# M33: how this image was processed

Every setting below was read back from the saved files' own process history, or from the WBPP
log, after the work was done (2026-11-29). Where a step was chosen by eye, the reason is written
next to it. Numbers in counts are ADC counts (stored value / 16; a PixInsight value v is
v x 65535 / 16). Numbers on the 0-1 scale after the stretch are screen brightness, not light.

Paths here (`raw/`, `wbpp/`, `post/`) are relative to `data/m33/` on C:, where the frames and the
saved files stay. This record was `data/m33/post/PROTOCOL.md` until 2026-12-05.

## The data

| | |
|---|---|
| Target | M33 (Triangulum Galaxy) |
| Night | 2026-11-14, site latitude 49.48 N |
| Rig | SharpStar SQA55 (263 mm, f/4.8), ZWO ASI585MC Pro (OSC, RGGB), no filter, AM5N, ASIAIR |
| Camera | gain 50, offset 15, -10 C, 120 s subs |
| Lights | 180 shot; 16 removed by hand (`raw/bad`); **164 integrated = 5 h 28 min** |
| Calibration | 120 bias, 50 flats, no darks |

## 1. Pre-processing: WBPP 3.2.2 (`wbpp/`)

| stage | setting |
|---|---|
| master bias | 120 frames, Winsorized sigma clipping (auto) |
| master flat | 50 flats, bias-subtracted, ESD rejection (auto) |
| light calibration | master bias + master flat, no dark; output pedestal auto |
| debayer | VNG |
| registration reference | auto: `Light_..._20261114-224644_182deg_0094` |
| local normalisation | on; reference made by integrating the 20 best frames |
| integration | Average, weights PSF Signal Weight, normalisation Local, rejection **ESD** (outliers 0.30, alpha 0.05, low relaxation 1.0), range clip low on |
| autocrop | on: 3840x2160 -> **3787x2078** |
| plate solve | **failed** in WBPP: no local catalogue selected, and the online fallback returned 404. Solved later by hand (step 4) |

Master used: `wbpp/master/masterLight_BIN-1_3840x2160_EXPOSURE-120.00s_FILTER-NoFilter_RGB_autocrop.xisf`

## 2. Post-processing (`post/`)

### 01_crop: start

Opened the autocrop master and saved it as `01_crop`. No further crop: the edges were already
clean (edge noise / inner noise 0.88-1.04).

### 02_gradient_b: first gradient removal

**DynamicBackgroundExtraction**: correction **Subtract**, normalise off, smoothing 0.50,
tolerance 0.50, shadows relaxation 3.0, sample radius 9, **14 samples**, all kept off the
galaxy's faint disc.

- Three runs were made: `02_gradient` (a), `02_gradient_b` (b), and `02_gradient_c` (smoothing
  0.25). Green corner spread: a 0.39, b 0.37, c 0.40 counts. **b kept.** a and c are not used
  further.
- The model never picked up the galaxy.

### 03_solved: plate solve

**ImageSolver** 6.6.1 script, catalogue **Gaia DR3 (local)**, distortion correction on
(thin-plate spline, up to 4000 points), automatic limiting magnitude.
The local catalogue files are set in Process > Astrometry > Gaia (wrench icon), from
`C:\Program Files\PixInsight\db\gdr3`.

Result: **2.270"/px**, focal 263.4 mm, field 143' x 79', **rotation ~178 deg: north is down**.
Pixels unchanged.

### 04_colour: colour calibration

**SpectrophotometricColorCalibration**: catalogue **Gaia DR3/SP**, filters **Sony Color Sensor
R / G / B**, QE curve **Ideal**, white reference **Average Spiral Galaxy**, narrowband off.
Background neutralisation on, with region of interest **X 3200-3500, Y 1500-1800** (the
"neutral box", empty sky right of the galaxy; used as the sky reference in every later step).

Result: red x0.92 and blue x1.42 relative to green (session 08: 0.90 / 1.41). Graphs:
`wbpp/logs/04_colour_graphs.svg`.

### 05_gradient: second gradient removal

After colour calibration, the top-left was still brighter and slightly blue-green.
**DynamicBackgroundExtraction** again, same settings as step 02 (Subtract, smoothing 0.50,
tolerance 0.50, shadows relaxation 3.0, radius 9), **16 samples**.

Result: sky spread over the frame 0.35 -> 0.22 counts (green); colour tint gone
(R/G 0.95-1.03 everywhere). Top-left still the brightest corner, by less.

### 06_stretch: stretch

**MaskedStretch**: target background **0.10**, iterations **100**, **clipping fraction 0**,
background reference = preview over the neutral box, lower / upper limits 0 / 0.05, colour mask
**Intensity**.

- A first try (`05_stretch`, from `04_colour`) used the default clipping fraction 0.0005. It
  clipped 0.49% of blue pixels to black, because blue is the noisiest channel. **Not used.**
- Result: sky 0.099 and grey, nothing clipped, star peaks 0.79-0.87, star core share 20-23%,
  M33 core 0.54.
- MaskedStretch behaves like one curve: steep out of black, bending over early. Bright things
  (core, stars) stay well below white. A plain stretch putting the sky at the same level would
  put the core at 0.76 and every star above ~200 counts at white.

### 07_curves: contrast

**CurvesTransformation**, RGB/K curve, points **(0.10 -> 0.06)** and **(0.70 -> 0.72)**, Akima
interpolation.

- A first try with (0.10 -> 0.09), (0.25 -> 0.31), (0.70 -> 0.76) made the galaxy bright and
  smooth (a white disc). It lifted the whole middle and flattened the top, where the core is.
  **Not used.**
- Chosen for a **darker sky** at the cost of the faintest outer disc, and more structure in the
  galaxy body.
- Result: sky 0.059 (darker than the recipe's 0.08-0.12; a taste choice), galaxy body darker
  with 7% more contrast, core 0.54, star peaks 0.81-0.88, nothing clipped.

### 08_scnr: remove the green cast

**SCNR**: colour to remove **Green**, protection **Average Neutral**, amount **1.00**, preserve
lightness on.

Why: in the linear data, M33 was already green-leaning (blue 12-14% below green everywhere, red
1-6% below green in the disc). Saturation turned that into a visible green galaxy. The cause
(sensor, leftover sky glow, or SPCC fit) could not be settled from these files.

### 09_saturated: colour

**CurvesTransformation**, S (saturation) curve, one point **(0.10 -> 0.18)**.

- The point sits at 0.10 because every saturation in the image was below 0.2. The recipe's
  (0.50 -> 0.60) would have done almost nothing there.
- Result: galaxy slightly warm (R/G 1.06, B/G 0.94 in the disc), median saturation 0.09 -> 0.12
  in the disc, 0.06 -> 0.10 in the core. Nothing clipped.
- **Not corrected:** the sky leans magenta by ~9% (R/G 1.10, B/G 1.09 at brightness 0.06).
  SCNR cuts green in the noisy sky pixels where green is on top by chance, and saturation
  enlarges the lean. Fix if wanted: BackgroundNeutralization on `09` with the neutral box as
  reference, before step 10.

### 10_final: orientation

**FastRotation**, **Rotate 180**. After this, north is up and east is left.
Checked: `10_final` is `09_saturated` turned 180 deg, pixel for pixel. The turn drops the plate
solution; `09` still has it.

North was confirmed from the image: the brightest knot in the galaxy (NGC 604) sat where a
north-down frame puts it.

### Export

`m33.jpg`: 3787x2078, JPEG **quality 90**, sRGB ICC profile embedded, 1.2 MB. Made from
`10_final.xisf`. Always edit `10_final` and export again, never the JPEG.

## 3. The numbers, end to end (green channel)

One sub (the reference frame) before stacking, then the master and each step after it.
Noise is per pixel, measured on the sky box.

| step | sky | galaxy core | bright star (peak) | sky noise | outer disc / noise |
|---|---|---|---|---|---|
| raw sub | 107 counts (incl. 65 bias) | 143 | 2176 | 2.97 | ~0.7 |
| calibrated | 43.0 | 76.6 | 2138 | 3.01 | 0.5 |
| debayered | 43.1 | 76.5 | 2138 | 2.24 * | 0.5 |
| master (164 subs) | 41.4 | 75.7 | 1894 | 0.230 | 4.7 |
| 02 gradient | 0.95 | 35.5 | 1878 | 0.233 | 3.2 ** |
| 04 colour | 0.86 | 25.3 | 1333 | 0.165 | 3.2 |
| 05 gradient | 0.89 | 25.4 | 1333 | 0.165 | 2.9 |
| 06 stretch (0-1) | 0.098 | 0.544 | 0.836 | 0.0136 | 3.2 |
| 07 curves (0-1) | 0.059 | 0.538 | ~0.85 | 0.0094 | 3.0 |

\* Debayering lowers the per-pixel noise by interpolation without adding information.
\*\* The master's 4.7 included gradient between the two measuring spots; 3.2 is the honest value.

**Only stacking raised the faint disc above the noise.** Gradient removal, colour calibration,
stretch and curves scaled signal and noise together.

The faint disc reaches ~930 px from the core along the long axis (~35', about 70' end to end,
matching M33's catalogue size). Its outer tenth sits no brighter than the leftover background.

## 4. Files

| keep | why |
|---|---|
| `01_crop`, `02_gradient_b` (+ model), `03_solved`, `04_colour`, `05_gradient` (+ model) | the linear chain |
| `06_stretch`, `07_curves`, `08_scnr`, `09_saturated`, `10_final` | the non-linear chain |
| `m33.jpg` | the shareable image |

| can be deleted | why |
|---|---|
| `02_gradient`, `02_gradient_c` and their models | DBE runs not chosen |
| `05_stretch` (already gone) | stretch with blue clipping, from before the second DBE pass |
| `wbpp/calibrated`, `wbpp/debayered`, `wbpp/registered` | WBPP intermediates, tens of GB; the masters are checked |

## 5. If doing it again

- Select the local Gaia catalogue in WBPP before running it, so the plate solve works there.
- Place DBE samples further in than 10-20 px from the edge. The top-left glow survived two
  passes.
- Set MaskedStretch's clipping fraction to 0 from the start.
- Watch the green lean before saturating; SCNR on a stretched, noisy sky tints it magenta.
  Protecting the sky with a mask during SCNR and saturation would avoid that.
- For star colour, a colour-preserving stretch (e.g. ArcsinhStretch) instead of MaskedStretch.
  The stars have colour in the linear data (blue/red 1.09-1.18) that the stretch flattened to
  1.03-1.04.
