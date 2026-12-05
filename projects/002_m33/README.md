# 002 — M33, the Triangulum Galaxy

**Status: the unfiltered picture is done** (shot 2026-11-14, processed 2026-11-29: `m33.jpg`).
**The filtered repeat is drafted**: block C of session 09, not yet agreed or run.

A galaxy, taken end to end, and since the L-1 went on the scope, the unfiltered half of the
filter's test: the same stars, shot at the same setting with and without it.

## Questions

- **What does the L-1 do to star size and colour, by star colour?**
- **How far does the L-1 move focus?**

Both are answered from block C, set against 2026-11-14. Why M33 and why 120 s, the guesses, the
predictions and the analysis rule are in `09-m33-filtered.md`.

## Nights

| night | what | record |
|---|---|---|
| 2026-11-14 | unfiltered: 180 × 120 s, gain 50, offset 15, −10 °C; 164 integrated, 5 h 28 min. Frames in `data/m33/` on C: | `processing.md` |
| session 09, block C | through the L-1: 24 × 120 s at the same setting, the same night as the Double Cluster | `09-m33-filtered.md`, and the night's checklist in `../003_double_cluster/09-double-cluster.md` |

## What it taught

From the processing (`processing.md`, *If doing it again*):

- **Select the local Gaia catalogue in WBPP before running it**, so the plate solve works there.
- **Place DBE samples further in than 10–20 px from the edge.** The top-left glow survived two
  passes.
- **Set MaskedStretch's clipping fraction to 0 from the start**: the default clipped 0.49% of blue
  pixels to black.
- **Watch the green lean before saturating.** SCNR on a stretched, noisy sky tints it magenta; a
  mask over the sky during SCNR and saturation would avoid that.
- **For star colour, a colour-preserving stretch** (e.g. ArcsinhStretch) instead of MaskedStretch.
  The stars have colour in the linear data (blue/red 1.09–1.18) that the stretch flattened to
  1.03–1.04.

From the star measurements on the unfiltered data, made in conversation on 2026-11-29. No notebook
wrote them, so none is published; they are where session 09's predictions come from:

- **No infrared glow around stars, but red cores are wider.** Measured on `02_gradient_b`. By Gaia
  star type there is no
  red-end or infrared halo in any type (hot, mid and cool R/G 0.96–1.03 out to 31 px; a wide red
  halo would give 1.3–2.7). Red stars' cores are about 6% wider in every channel at matched
  brightness: light past 675 nm, mostly infrared, looks 15–20% softer. So a UV/IR cut should
  shrink cores by 5–10%, not remove a big glow.
- **A zero point for clipping times.** The master's peaks against Gaia G give
  G + 2.5 log₁₀(peak) = 19.6 at gain 50 and 120 s, on the master's stars of about 3.4 px. Fed to
  `model.t_max_colour`, HD 9687 (G 7.5) clips past about 6 s unfiltered and 13–17 s with the L-1
  at gain 50, 22–31 s at gain 0. The L-1 against the L-2 changes this by 15% at most.
- **A filter does not fix blown stars.** HD 9687's core was about 20 times over the ceiling in
  each 120 s sub (about 80,000 counts by the zero point), and the L-1 removes only 55–65% of a K5
  star's light. Short star subs and a gentle star stretch do.
