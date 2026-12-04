# Session 09 — the Double Cluster through the L-1: star size, colour and clipping

**Status: draft, 2026-12-04. Not agreed, not run.**
On sky, guided, through the ASIAIR. One moonless night with the L-1 on: an hour on M33 to set
beside the unfiltered night of 2026-11-14, then the Double Cluster for the rest of the night.

**The first night of the stars initiative** (`MISSION.md`, *Initiatives*; its two questions are
in `docs/curriculum-tree.md`). The table under *What this night is for* names the question each
block serves, as `CLAUDE.md` requires of a measurement. The frozen measuring rules in `CLAUDE.md`
apply in full.

**Decided 2026-12-04, Denis:** the L-1 is screwed to the scope, so it cannot come off during a
night, and there is no unfiltered block. The unfiltered comparison is **M33**: the 164 subs of
2026-11-14 against a filtered repeat at the same setting, on the same stars. **Still open:** which
night (see *Nights*; 4–11 December are best).

**Decided 2026-12-04, Denis:** block L also feeds the picture. Its 2 s and 15 s rungs replace P's
clipped star cores (*Why block L also feeds the picture*), so L is dithered and gets more frames,
so that it does not become the picture's weak point. That costs about 25 minutes, taken from P.

## Checklist — at the mount

**Before the night**

- [ ] Write your guesses into *Denis's guesses*, below. Do it before the first frame is taken, not
      afterwards.

**Before dark** (from about 17:15 CET), pointed at M33

- [ ] **Cooler set to −10 °C.** Wait until the sensor *reads* −10 °C and has held it for 10 minutes.
- [ ] Gain **50**, offset **15**.
- [ ] **20 bias frames**, shortest exposure.
- [ ] **Gate 1**: pull one bias frame to the laptop and run, from the repo root:
      `python -c "from astropix import fits, spatial, stats; m, _ = fits.read(r'PATH'); print({k: stats.value_step(v) for k, v in spatial.split(m).items()})"`
      It must print **16 for R, G1, G2 and B**. If anything else prints, stop: the night is not
      usable.
- [ ] Plate-solve M33 to the framing of 2026-11-14: centre **RA 01h 33m 54s, Dec +30° 39′**,
      rotation about 180° (north down), within a few arcminutes. Write the solution down.
- [ ] Autofocus. Note `FOCUSPOS` (it was 6470 on 2026-11-14; the header records it as well).

**Block C — M33 through the L-1**, from astronomical dark at about 18:15

- [ ] **120 s × 24, dither every frame.** That is about an hour, and the same setting as
      2026-11-14.
- [ ] **Gate 5** on the first frames: every gap should be about 155 s.
- [ ] Finish before M33 transits (about 20:50 CET on 5 December, 20:30 by 10 December), so the
      block never crosses the meridian.

**Then the Double Cluster**

- [ ] Slew, and plate-solve to **RA 02h 20m 40s, Dec +57° 08′**, halfway between the two clusters,
      with the long side running east–west. Both clusters should then sit well inside. Write the
      solution down.

**Block L — the ladder**

- [ ] **2 s × 40, 5 s × 20, 15 s × 40, 30 s × 10, 60 s × 10, dither every 4 frames.** About
      47 minutes. The 2 s and 15 s rungs also go into P's picture, so they get ten dither
      positions each.
- [ ] **Gate 4** on the first 2 s frame.
- [ ] **Gate 5** on the first 2 s frames: every fourth gap should be about 35 s.
- [ ] Finish the ladder before the meridian flip. The cluster transits at about 21:40 CET on
      5 December and about 21:20 by 10 December.

**Block P — the picture**

- [ ] **120 s, dither every frame**, until the cluster drops below 45° (about 02:30 CET), or until
      moonrise, cloud or dawn, whichever comes first.
- [ ] Let the ASIAIR flip at transit, and note the clock time.
- [ ] Note the clock time of any refocus, cloud, pause or restart.

**After**

- [ ] **50 flats**, before the camera is touched. One set covers all three blocks, because the
      optical train stays the same all night.
- [ ] **20 bias frames**, same settings as before.
- [ ] Copy the night to `data\session09` on C:, with the ASIAIR autorun log and the guide log
      beside the frames. Keep the M33 lights in a folder of their own.

---

## What this night is for

| question | blocks | read from |
|---|---|---|
| **How close can this rig get to the sample's stars?** | P | star by star against the sample, on the same stars: size and colour |
| **What does the L-1 do to star size and colour, by star colour?** | C against 2026-11-14 | red-star FWHM / blue-star FWHM inside each night; per-star colour, filtered against unfiltered, set against Gaia BP−RP |
| **Which sub length suits which star?** — the first question asked | L and P | for each star and plane, the longest rung whose peak stays below 4095 |
| **How much of the colour gap is clipping?** | L into P | colour strength of matched stars, P alone against P with L's cores (analysis rule 7) |
| How far the L-1 moves focus | C | `FOCUSPOS` against 6470 on 2026-11-14 |

**The sample** is `data/download.png`, shot on another rig (80 mm, ASI2600MM Pro, LRGB 120 s plus
Hα 300 s). It is a copy shrunk for the web to about 6.2″/px (±6%), worked out from the gap
between the two clusters. Measured on 2026-12-02 against M33 at the same scale, it showed much
stronger star colour (0.19 against 0.12 on the 100 brightest stars) and stars of about the same
size by rank. Only a comparison on the same stars can settle the size question, and this night
provides one.

**Why the Double Cluster.** The sample shows this field, and our 2.42° × 1.36° frame fits
entirely inside its 3.3° × 2.2°. So every star we shoot is also in the sample. Blue and red
supergiants sit at the same brightness, around mag 6.5–8, so brightness and colour do not change
together. The field reaches 82° at transit and is circumpolar here, and there is little nebula near
the centre.

**Why M33, and why 120 s.** M33 is the only field already shot unfiltered on this rig with the
current settings, so the same stars can be measured with and without the filter. Shooting it at
gain 50 and 120 s, as on 2026-11-14, leaves the filter as the only setting that differs. Shorter
subs would add a second difference, and they would have no unfiltered partner to compare with.
The brightest stars, which 120 s clips on both nights, are the ladder's job on the Double Cluster.

**Why block L also feeds the picture.** A 120 s sub clips the brightest stars. A clipped core sits
at the ceiling in every plane, so it comes out white: its colour is lost in the sub, before any
processing. In this field those are the supergiants that make it. So the 2 s and 15 s rungs are
stacked into masters of their own, and PixInsight's HDRComposition replaces P's clipped cores from
the 15 s master, and the 15 s master's clipped cores from the 2 s one. 15 s sits in the middle on
purpose: 120/15 and 15/2 are both about 8, so each swap happens where the shorter master still
holds about 400 counts per frame.

- **Noise is not the weak point.** At 400 counts and 5.39 e⁻ per count at gain 50
  (`results/ptc_constants.json`), 40 frames leave about 0.3% noise in the swapped core, against
  0.06% in P. Inside a star core, after the stretch, neither shows.
- **Hot pixels and fixed pattern would be.** Without a dither they sit on the same sky in every
  frame, and a stack cannot reject what never moves. With ten positions, a hot pixel lands on any
  one patch of sky in a tenth of the frames, and rejection removes it.
- **A different star shape could be too.** Short subs freeze part of the seeing and the guiding
  wobble, so L's cores may come out a little tighter than P's and leave a ring at the seam. More
  frames do not fix that; it is checked by eye on the composite.

**Why the red/blue ratio and not the FWHM itself.** Seeing differs from night to night, and it
blurs every star by about the same amount, whatever its colour. The L-1 removes infrared light,
which only red stars have much of. So the size of red stars relative to blue stars *in the same
frames* moves with the filter and hardly at all with the seeing. The FWHM on its own moves with
both, and 2026-11-14 and this night will not have the same seeing. The same reasoning covers
colour: a thinner or thicker sky dims every colour alike, so it cancels when a red star's colour
change is compared with a blue star's.

**What it is not for.** Not a gain or offset choice: gain 50 stays. Not the dither cadence. Not
focus or guiding, beyond writing them down. Not Hα: the sample's red nebula is not the target.

## Denis's guesses — written before the night

| | guess |
|---|---|
| 1. Median FWHM of a 120 s sub with the L-1, in ″ (M33, unfiltered: 4.7″) | |
| 2. M33, red-star FWHM / blue-star FWHM: on 2026-11-14 unfiltered, then with the L-1 | |
| 3. M33: how much a red star's peak drops with the L-1, and how much a blue star's | |
| 4. With the L-1 at gain 50, the longest sub that keeps the brightest Double Cluster members (mag ~6.5) unclipped | |
| 5a. Colour strength of the 100 brightest stars in the finished picture, P alone (sample 0.19, M33 0.12) | |
| 5b. The same, with L's cores in place of P's clipped ones | |
| 6. Which way focus moves from 6470 when the L-1 is on, and roughly how far | |

<details>
<summary>Claude's predictions — open only after the guesses are written</summary>

All six are hypotheses taken from the M33 data in conversation on 2026-11-29. None is published.

1. **4.2–4.5″.** The M33 halo test found the light past 675 nm about 15–20% softer, which means
   any UV/IR cut should shrink star cores by 5–10%, not remove a big glow. This is the weakest of
   the six, because seeing on the night can swamp it.
2. **About 1.06 unfiltered, about 1.00–1.02 with the L-1.** Unfiltered, red cores were about 6%
   wider than blue ones at matched brightness.
3. **A K star like HD 9687 keeps about 35–45% of its peak; a blue star keeps much more.** No number
   was worked out for blue stars. The red figure comes from the clipping times: HD 9687 clips past
   about 6 s unfiltered and 13–17 s with the L-1.
4. **About 5–7 s.** From the M33 zero point, G + 2.5 log₁₀(peak) = 19.6 at gain 50 and 120 s
   (unfiltered): a G 7.5 star clips beyond 13–17 s with the L-1, and a star one magnitude brighter
   clips 2.5 times sooner. The 2 s rung was chosen to sit well short of that.
5. **5a depends on the stretch more than on the filter.** Before the stretch, the L-1 should
   roughly double the blue/red contrast between an A star and a K star (1.7–2.0× unfiltered,
   3.6–3.8× with the filter, from model spectra). M33's MaskedStretch flattened its star colour
   from 1.09–1.18 to 1.03–1.04. **5b: higher than 5a, by an amount not worked out.** A clipped core
   carries no colour, so the gain grows with how many of the 100 brightest clip in 120 s, which
   the ladder measures. The stretch can still flatten what the merge gives back.
6. **Outward, by about a third of the filter's glass thickness**, with a little more because the
   infrared is no longer pulling the best focus. The night's temperature moves focus as well, so
   this one is loose.

</details>

## Settings

- **−10 °C**, held for 10 minutes before the first frame and logged in every frame. A frame
  outside ±0.5 °C is flagged, not silently kept.
- **Gain 50, offset 15.**
- **Blocks C and P: 120 s, dither every frame.** That is the answer, session 08 kept it, and it
  is how 2026-11-14 was shot.
- **Block L: dither every 4 frames.** Its 2 s and 15 s rungs go into the picture, and a stack
  rejects hot pixels and fixed pattern only when they fall on different sky in different frames.
  Every frame would add 34.9 s to each one (`results/cadence_constants.json`), 17 times a 2 s
  exposure. Every 4 frames is the cadence session 07 ran, so the ASIAIR setting is known.
- **Guided.**
- **Autofocus at the start.** A refocus is allowed if the stars visibly soften; note its time.
- **No darks.** At −10 °C dark current is three orders of magnitude below the sky (session 03), as
  for M33.

## The clock, on 5 December

Later nights run about 4 minutes earlier per day.

| | frames | CET |
|---|---|---|
| set-up, bias, gate 1, framing, focus | 20 bias | 17:15–18:15 |
| C, M33 | 24 × 120 s | 18:15–19:17 |
| slew to the Double Cluster, solve | | 19:17–19:25 |
| L | 40 + 20 + 40 + 10 + 10 | 19:25–20:12 |
| P | 120 s each, about 23 an hour | 20:15–02:30 |
| flats, bias | 50 + 20 | after |

That gives about **145 frames in P**. Gaps come from `results/cadence_constants.json`: 0.69 s to
download and 34.2 s to settle after a dither, so one 120 s frame takes 154.9 s. L is 1,680 s of
exposure, 120 downloads and about 30 dithers: 47 minutes.

**At least 60 usable frames in P and 16 in C**, so each block splits into two separate halves and
every star measurement can be checked against itself, the same repeatability check session 06
used. If either block falls short, it did not run: reshoot on the next clear evening. **L's 2 s
and 15 s rungs need at least 8 dither positions each** for the merge; short of that, P is
processed alone and the merge waits for a reshoot.

M33 stands at 55–64° during block C, an airmass of 1.11–1.22. On 2026-11-14 the same airmass came
at about 19:35–20:35, so there are partner frames to compare against.

## Nights

Dark sky, moon down, and the cluster above 45°, in CET. Computed with a low-precision moon, so
times are good to about ±10 minutes. M33 is well up early in every one of these windows.

| night of | window | ends at |
|---|---|---|
| **4–11 Dec** | **18:14 to about 02:30, 8.2–8.7 h** | cluster below 45° |
| 12 Dec | 19:10–02:22, 7.2 h | starts at moonset |
| 13 Dec | 20:20–02:18, 6.0 h | starts at moonset |
| 14–17 Dec | 4.8 h, shrinking to 1 h | moon |
| 18–25 Dec | none | full moon on 23 Dec |
| 28–31 Dec | from dusk to moonrise, 4.0–6.8 h | moonrise |

On 12 and 13 December the moon is still up at dusk, so block C starts at moonset and everything
after it moves later.

## Calibration

- **Bias: 20 at the start and 20 at the end.** Star peaks sit on the pedestal and the offset
  state hops between values. The first set also feeds gate 1. WBPP's master bias may use the
  120-frame library, as M33's did.
- **Flats: one set of 50, shot before the train is touched.** The filter stays on all night, so
  one set covers C, L and P. It does not cover 2026-11-14, which keeps its own unfiltered flats.
- **No darks.**

## Gates

**Gates 1 and 2 are blocking**: if either fails, the night ends there.

| gate | settles |
|---|---|
| 1 | white balance, from the pixels: `stats.value_step` is 16 on all four planes of a bias frame |
| 2 | the cooler reads −10 °C and has held it for 10 minutes |
| 3 | framing: M33 within a few arcminutes of 2026-11-14's solution; the Double Cluster with both clusters inside; both solutions written down |
| 4 | the first 2 s frame of L has **no pixel at 4095** in any plane. If it has one, put 1 s × 40 in front of the ladder, dithered the same, and say so; it joins the merge below 2 s. Run: `python -c "from astropix import fits, spatial, stats; m, _ = fits.read(r'PATH'); print({k: (int(stats.to_adc(v).max()), int((stats.to_adc(v) == 4095).sum())) for k, v in spatial.split(m).items()})"` — it prints (highest value, pixels at 4095) per plane. A 120 s M33 sub prints 34–86 clipped pixels per plane |
| 5 | the first frames of C arrive about 155 s apart. Gaps of about 121 s mean dithering is off. In L, every fourth gap is about 35 s and the others under 1 s |
| 6 | the rejection rule, fixed now: a frame is rejected if its sky level differs from the night's median by more than 4.0 MADs, session 06's cloud test |

## Analysis rules — a first pass; the notebook is agreed before it is written

1. **Clipping and star peaks are measured on the CFA planes, never debayered**, as `29` did.
2. **Star size comes from PSF fits per plane**, on calibrated and registered frames, as the median
   over each block's frames.
3. **Stars are identified against Gaia DR3** through the plate solution, using the local
   catalogue as M33's step 4 did. Gaia G gives brightness and BP−RP gives colour. **Gaia is the
   answer key for colour, not the sample.**
4. **The L-1's effect comes from M33 only, on matched stars.** Block C is compared with the
   frames of 2026-11-14 shot at the same airmass, and the same number of them, each night
   calibrated with its own flats. The measures are the red/blue FWHM ratio inside each night, and
   each star's filtered-to-unfiltered change in colour and peak, set against its BP−RP. Stars
   clipped on either night are left out. Absolute FWHM across the two nights is reported with
   the seeing caveat beside it, and never as the L-1's effect.
5. **Against the sample: matched stars only, both at 6.2″/px, on the stretched images.** That
   comparison measures how the stars look, not how much light arrived, and it says so.
6. **SPCC uses `Sony IMX 462-662-585-UVIRCut R/G/B` for every frame of this night.** 2026-11-14
   keeps `Sony Color Sensor R/G/B`.
7. **L enters the picture through HDRComposition only, on linear data, before SPCC.** The 2 s and
   15 s rungs are calibrated with the night's bias and flats, registered to P's reference frame,
   and stacked per rung with rejection. Guesses 5a and 5b are measured on P alone and on P with L's
   cores, both through the same stretch. The difference is the part of the colour gap that clipping
   causes. Ring artefacts at the seam are looked for and reported, not retouched.

## What lands where

| what | where |
|---|---|
| frames and logs | `data\session09` on C:, archived to `Z:` when finished |
| how the picture was processed | `data\session09\post\PROTOCOL.md`, like M33's |
| anything in `results/` | nothing until a notebook is agreed: every file there is written by one |
