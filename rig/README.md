# The rig, the sky and the software

**Status, 2026-12-05.** The camera is characterised at −10 °C over gain 0–450, and its constants
are in `results/`. The L-1 has been on the scope since 2026-12-04; its first test is block C of
session 09 (`projects/002_m33/09-m33-filtered.md`).

The gear list and the cooling rule are in the root `CLAUDE.md`, *The rig*. This file holds what
was chosen and why, what the sky and the software are like, and what is still open.

## Changes

| date | change | makes obsolete |
|---|---|---|
| 2026-12-04 | 2" Astronomik L-1 UV/IR-cut screwed to the SQA55 (ordered 2026-11-29) | for every later frame: the earlier flats, and the `Sony Color Sensor R/G/B` SPCC curves |
| 2026-11-28 | new laptop: about 700 GB free on C:, so sessions are worked on locally | working on frames over the network from `Z:` |

## Gear

- **Scope.** SharpStar SQA55. Plate-solved on M33: 2.270″/px, focal length 263.4 mm, a field of
  143′ × 79′.
- **Filter: the L-1, chosen over the L-2 on 2026-11-29**, for more star colour and smaller stars,
  after M33's processing traced the colour loss. The colour gain comes from cutting light past
  about 700 nm, which the blue and green pixels see at about half strength; every L-filter does
  that. Real spectra (Pickles, from PixInsight's `white-references.xspd`) put the blue/red gap
  between an A3 and a K5 star at 1.7–2.0× unfiltered and 3.6–3.8× through either filter, the L-1
  and the L-2 within 1–3% of each other; the L-1's extra bands carry 12–26% of the red channel's
  light. The L-1's wider
  red edge passes about 10% more galaxy light (6% for A stars, up to 23% for M giants), and [SII]
  at 672 nm sits on the L-2's red edge (54–100% passed). M33's halo test found no violet or deep-red excess,
  so the extra band is not expected to bloat stars. A later ASI2600MC Pro would not change the
  choice; a 2" filter covers APS-C on the SQA55, where a 1.25" one would vignette.
- **Mount and guiding.** ZWO AM5N, guided through a 32 mm f/4 guide scope by the ASIAIR Plus,
  which also runs capture: dithering, the meridian flip, and the autorun log.
- **Focus.** ZWO EAF, autofocus at the start of a night. `FOCUSPOS` was 6470 on 2026-11-14,
  unfiltered; every frame's header records it.

## The sky

- **Site latitude 49.48 N.**
- **Sky rate: 1.93 e⁻/px/s in green** (red 1.82, blue 1.11, ±0.07 per plane), unfiltered, on
  NGC 7000 in session 06 (`results/sky_constants.json`). It rose 21% over 4.8 hours as the target
  crossed the sky. One night, one field: sky brightness is weather, moon and town light.
- **Star size: a median FWHM of 4.7″** in M33's 120 s subs of 2026-11-14, unfiltered. That is
  seeing, guiding and optics together.

## The software

- **PixInsight**, core 1.9.2 (build 1632); WBPP 3.2.2; the ImageSolver script 6.6.1. Driven
  headless through PJSR from `lib/astropix/pixinsight.py`; how it behaves headless is in
  `lib/pjsr/NOTES.md`.
- **Gaia DR3, local**, in `C:\Program Files\PixInsight\db\gdr3`, set in Process > Astrometry >
  Gaia (the wrench icon). WBPP needs it selected before it runs, or its plate solve fails.
- **SPCC's curve database** is `C:\Program Files\PixInsight\library\filters.xspd`. It holds
  `Sony Color Sensor R/G/B`, for frames before the L-1, and `Sony IMX 462-662-585-UVIRCut R/G/B`,
  for frames through it. Its Astronomik L-1, L-2 and L-3 curves are crude 7-point trapezoids.

## Open questions

- **How far the L-1 moves focus**, and which way: session 09, block C.
- **Whether short subs give tighter stars.** They freeze part of the seeing and the guiding wobble,
  so the 2 s and 15 s cores merged into session 09's picture may leave a ring at the seam.
- **Blue-rimmed bright stars through the L-1**, if any show, would make the L-2 the fallback.
