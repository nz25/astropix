# Session 09, block C — M33 through the L-1

**Status: draft, 2026-12-04. Not agreed, not run.**
The M33 project's half of session 09: what block C is for, the guesses and predictions about the
L-1, and the rule its analysis follows. The night itself (checklist, settings, clock, calibration,
gates and the other analysis rules) is `../003_double_cluster/09-double-cluster.md`, the file
taken to the mount. The frozen measuring rules in `rig/CLAUDE.md` apply in full.

## What block C is for

| question | blocks | read from |
|---|---|---|
| **What does the L-1 do to star size and colour, by star colour?** | C against 2026-11-14 | red-star FWHM / blue-star FWHM inside each night; per-star colour, filtered against unfiltered, set against Gaia BP−RP |
| How far the L-1 moves focus | C | `FOCUSPOS` against 6470 on 2026-11-14 |

**Why M33, and why 120 s.** M33 is the only field already shot unfiltered on this rig with the
current settings, so the same stars can be measured with and without the filter. Shooting it at
gain 50 and 120 s, as on 2026-11-14, leaves the filter as the only setting that differs. Shorter
subs would add a second difference, and they would have no unfiltered partner to compare with.
The brightest stars, which 120 s clips on both nights, are the ladder's job on the Double Cluster.

**Why the red/blue ratio and not the FWHM itself.** Seeing differs from night to night, and it
blurs every star by about the same amount, whatever its colour. The L-1 removes infrared light,
which only red stars have much of. So the size of red stars relative to blue stars *in the same
frames* moves with the filter and hardly at all with the seeing. The FWHM on its own moves with
both, and 2026-11-14 and this night will not have the same seeing. The same reasoning covers
colour: a thinner or thicker sky dims every colour alike, so it cancels when a red star's colour
change is compared with a blue star's.

## Denis's guesses — written before the night

| | guess |
|---|---|
| 1. Median FWHM of a 120 s sub with the L-1, in ″ (M33, unfiltered: 4.7″) | |
| 2. M33, red-star FWHM / blue-star FWHM: on 2026-11-14 unfiltered, then with the L-1 | |
| 3. M33: how much a red star's peak drops with the L-1, and how much a blue star's | |
| 6. Which way focus moves from 6470 when the L-1 is on, and roughly how far | |

Guesses 4, 5a and 5b, about the Double Cluster, are in `../003_double_cluster/09-double-cluster.md`.

<details>
<summary>Claude's predictions — open only after the guesses are written</summary>

All four are hypotheses taken from the M33 data in conversation on 2026-11-29. None is published.
Predictions 4 and 5 are in `../003_double_cluster/09-double-cluster.md`.

1. **4.2–4.5″.** The M33 halo test found the light past 675 nm about 15–20% softer, which means
   any UV/IR cut should shrink star cores by 5–10%, not remove a big glow. This is the weakest of
   the six, because seeing on the night can swamp it.
2. **About 1.06 unfiltered, about 1.00–1.02 with the L-1.** Unfiltered, red cores were about 6%
   wider than blue ones at matched brightness.
3. **A K star like HD 9687 keeps about 35–45% of its peak; a blue star keeps much more.** No number
   was worked out for blue stars. The red figure comes from the clipping times: HD 9687 clips past
   about 6 s unfiltered and 13–17 s with the L-1.

<!-- predictions 4 and 5 are the Double Cluster's -->

6. **Outward, by about a third of the filter's glass thickness**, with a little more because the
   infrared is no longer pulling the best focus. The night's temperature moves focus as well, so
   this one is loose.

</details>

## Analysis rules — a first pass; the notebook is agreed before it is written

4. **The L-1's effect comes from M33 only, on matched stars.** Block C is compared with the
   frames of 2026-11-14 shot at the same airmass, and the same number of them, each night
   calibrated with its own flats. The measures are the red/blue FWHM ratio inside each night, and
   each star's filtered-to-unfiltered change in colour and peak, set against its BP−RP. Stars
   clipped on either night are left out. Absolute FWHM across the two nights is reported with
   the seeing caveat beside it, and never as the L-1's effect.

Rules 1–3 and 5–7, which this one leans on (CFA planes, PSF fits per plane, Gaia as the answer key
for colour, the SPCC curve for each night), are in `../003_double_cluster/09-double-cluster.md`.

## What lands where

As for the whole night: `../003_double_cluster/09-double-cluster.md`, *What lands where*.
