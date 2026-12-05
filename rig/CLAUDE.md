# rig/ — the rig, the sky and the software

The rig track: what the gear, the sky and the software do, measured rather than believed. The
camera was measured first, and all of that is here: the capture protocols that were run
(`protocols/`), the notebooks that ran them (`notebooks/`), the constants they published
(`results/`), ZWO's own curves (`vendor/asi585specs/`), and the archive of the decision engine that
measured it, which the root's *Document status* names. `README.md` is the rig as it stands, with
the questions open about it.

## The frozen measuring rules

**New measurements come only from the nights of a project or a rig test** — the *Build* rule
and *Three tracks* in the root `CLAUDE.md`; cite them, do not restate them. The rules below were
written for measuring. They are **frozen, not repealed**: they say how every number in
`rig/results/` was made, so a lesson that reads those numbers leans on them. They apply in full
to every night of a project or a rig test, and to a lesson the day it cannot work without a new
measurement. Outside those, nothing here is a to-do. Each rule is revisited — kept, reworded
or dropped, by Denis — when the lesson that covers it is done.

The rules that hold on every track (CFA statistics, the ADC count, no silent substitution) are in
the root `CLAUDE.md`.

- **"RAW" is not raw until the white balance is neutralised, and the proof is in the pixels.**
  The camera ships `WB_R = 55`, `WB_B = 75` — ratios against 50, applied to RAW16 *before the data
  reaches us*, multiplying red by 1.10 and blue by 1.50 in integer arithmetic. One sensor then
  looks like it has three gains, and the rounding perturbs the very noise being measured: read
  noise came out ~17% high at every gain in a retired attempt until this was found.
  `asi.neutralise_white_balance` runs unconditionally on open, and reading the control back only
  proves the *control* took. The evidence is `stats.value_step`: the modal step between adjacent
  distinct values must be **16 on all four planes**. Greens 16 with red at 17/18 and blue at 24 is
  the fingerprint of white balance still being applied — greens are untouched because WB is
  defined relative to green, which is what makes the pattern readable at all. **Nothing captured
  before that check passes is usable**, so it is gate 1 of every bench protocol (L01).
- **Every measured constant carries provenance** — `value, unit, uncertainty, source_frames,
  measured_on, notebook`. The model refuses to run on constants that lack it.
- **Spec sheets are hypotheses, not facts.** A vendor number is something to reproduce, never
  something to import. Where one is used as a prediction it is named as such.
  **ZWO's published curves for this camera are in `rig/vendor/asi585specs/`** — three charts, the
  tables read off them by eye, and a README saying what each one does and does not let us check.
  That folder is the only place a vendor number may be quoted from, and quoting one means
  carrying its uncertainty: read off a plot, ±5% at best. **Read it before designing a sweep.**
  Its charts are not independent of each other — full well and dynamic range are *derived* from
  the gain and read-noise curves, so reproducing them tests nothing new — and its gain axis stops
  at 450, which is where this project's gain domain stops too.
- **The gain domain is 0–450. Nothing above it is characterised, modelled or recommended.**
  The camera's control runs to 600 and `asi.py` will still set it — that is a hardware fact
  and the library does not lie about it — but no sweep places a point there and no published
  constant is a function of it. The reason is the pedestal: at gain 600 it is **1025 of 4095
  counts**, so a quarter of the scale is gone before a photon arrives, leaving ~29 e⁻ of well
  and L25's **4.92 stops** of dynamic range against 12.5 at gain 0. A setting whose well
  cannot hold the sky background is not a setting anyone chooses. The other half of the
  reason is that it does not behave: session 01 needed an exception for the top of the
  range in every analysis it appeared in, and one of them — telegraph pixels reading zero
  where clipping is arithmetically impossible — would have dragged `offset_min_safe` from
  10 to 45 had it been left in. 450 is kept because it is
  the vendor chart's last point and therefore the last gain where a row-for-row comparison is
  possible — a **comparison point, not a usable one**: its own well is only ~200 e⁻.
  **Measurements already taken above 450 stay where they are.** Session 01's rows above the
  ceiling remain in `rig/results/bias_sweep.csv`, because descoping decides what we characterise
  and is never a licence to delete a measurement. Cite this rule; do not restate it.
- **Two data sources, and only one of them owes us anything.**
  1. **`data/` — frames captured for this project.** Bench runs and deliberate on-sky tests, shot
     to a protocol in `rig/protocols/` or in a project's folder at -10 C. Gitignored. **Headers
     are trusted in full, type label included**, because the protocol is what set them. Every
     published constant comes from here. A session lives in `data/` on C: while it is being
     worked on, and is archived to `Z:\pix\_astro\astropix\data\` once it is finished. The
     working-drive rule under *Environment* in the root `CLAUDE.md` gives the paths and the
     reason.
  2. **`Z:\pix\_astro\raw\_by_type\{light,dark,flat,bias}` — the historic archive.** Frames
     from a year of ordinary imaging, shot before this project or any of its conventions existed.
     It is a **test corpus** — real pixels to exercise code against, and the route into the
     NGC 7000 exposure ladder — and **no published constant comes from it**. Mixed gains,
     exposures and setpoints (it holds -20 C material; the -10 C convention came later). Indexed
     in `rig/results/frame_index.csv`.
     - **Trust neither folder nor `IMAGETYP` for frame type — determine it from the pixels.** Dark
       folders mix gain and temperature inside one exposure folder, *and* some flats and darks
       were captured under a Light subframe type. Capture settings (gain, offset, exposure,
       set-temp, achieved temp) are trusted; the type label is not. **How a type is decided is
       physics, so it lives with the code**: `stats.classify`'s docstring states the rule, why
       `light` is the deliberate fallback, and why the pedestal is passed in rather than
       hard-coded. Change it there, not here.
     - **`measured_type` is trustworthy on this corpus and is still not a warrant.** It agrees
       with every readable frame in the index whose type has been established by hand or by
       label. But it is a statement about *how much light arrived*, not about whether a frame
       is usable: a good number of its lights were shot through trees and cloud, and it is
       right about them and useless as a quality filter. Check `sat_frac`, `block_spread` and
       the plane medians before a selection becomes a dataset.
     - **Frozen while an analysis is producing numbers for `rig/results/`** — refresh the index
       between runs, never during. New frames land in `raw\_inbox\`, not in the archive.
     - **If a frame or a verdict looks unreliable, reshoot.** Reasoning around suspect frames
       costs more than re-taking them and leaves a number nobody can defend.
- **A measurement must name what it pins down:** a term in the SNR equation, or a question of a
  project or a rig test that its protocol states. If it names neither, we do not run it.

## Protocols and notebooks

- **`protocols/` are *run*, not just read.**
- **A measuring notebook is followed by an explaining one.** The pair is the unit of work: the
  numbered notebook that talks to the camera and writes `rig/results/` is written for someone
  *checking* it, and a second numbered notebook reads those published files back and explains
  what was done, why, and what it changed, for someone *deciding what to do next*. The explainer
  measures nothing and writes nothing; if it ever disagrees with `rig/results/`, `rig/results/` is
  right and the explainer is the bug. Splitting them is what lets the first stay dense and the
  second stay slow, instead of one notebook doing both badly. The statistics they lean on are
  explained once, in `00`, and cited from there rather than re-derived per session.
- **The finished notebooks still say `data/sessionNN`**, relative to the folder above them, which
  is now `rig/`. To re-run one, copy its session into `rig/data/` for the run, and the notebook
  works unchanged; delete the copy afterwards, since `Z:` holds the original. Editing finished
  notebooks to chase a path was rejected because it writes a drive letter into the record of how
  a constant was measured. The affected notebooks are `00`, `03`-`07`, `09`-`11`, `13`,
  `15`-`17`, `19`, `25`, `27`, `29` and `35`, all of them done. `lib/tests/test_record.py` never
  read the frames and is unaffected. Their other paths are as they were too: `protocols/` is now
  `rig/protocols/`, and `protocols/patch-server.py` is in `lib/tools/`. ZWO's curves moved with
  the notebooks, to `rig/vendor/asi585specs/`, so the `../vendor/asi585specs/` they read still
  resolves.
