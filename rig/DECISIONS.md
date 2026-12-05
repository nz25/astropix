# Decisions

Append-only. Each entry: what we decided, why, and what we rejected. Never rewritten — a
decision that changes gets a new entry that supersedes the old one by date.

---

## 2026-08-27 — Founding session (grilling)

### D1. New repo, reduced scope
`astro/` and `learn_astro/` are retired. Both were structured as **courses** (Bracken chapter
order, lessons, web pages); this is a **decision engine**. The prior failure mode was stated
plainly: the code grew past what could be held in one head.
**Rejected:** continuing in `learn_astro`. Its data is harvested; its structure is not.

### D2. Success is a ranking test, not absolute SNR
The model must predict SNR *ratios* between settings within 10%, on three pairs, one straddling
the HCG threshold.
**Why:** absolute prediction needs an unmeasurable throughput budget (extinction, transmission,
QE over the sky spectrum); ranking survives calibration errors that break absolute accuracy.
**Rejected:** absolute SNR prediction (ambition, not gate); PixInsight-agreement-only.

### D3. Dual objective: faint-signal SNR, star colour as a Pareto trade
**Rejected:** a hard saturation veto (hides the cost); two-exposure HDR (phase 2 — the Pareto
curve will say whether it is needed); sharpness as an objective (dominated by focus, seeing and
guiding, none of which are the free knobs).

### D4. All noise statistics on the CFA mosaic, never debayered
Split RGGB into four sub-planes. Debayering interpolates, and interpolated pixels carry
correlated noise that invalidates every variance estimate downstream. **This is a rule.**

### D5. Stacking efficiency is measured, not assumed
Measure the real SNR-vs-N curve rather than assuming sqrt(N). The gap between ideal and measured
is itself a finding.
**Rejected:** analytic sqrt(N); full end-to-end drizzle/interpolation modelling (scope death).

### D6. PixInsight is integration engine and referee, on exactly three contracts
1. our sigma estimator vs. PI noise evaluation, same frame
2. our gain / read noise vs. PI's estimate, same bias+flat pairs
3. our predicted stacking noise reduction vs. `ImageIntegration`'s reported figure

Driven by **explicit PJSR chains run headless**, every parameter written by us and logged.
Measurement runs use **no output normalization or weighting**, plus a rejection-off baseline so
rejection's cost is measured rather than assumed.
**Rejected:** WBPP — it makes dozens of noise-relevant decisions invisibly.

### D7. NGC7000_tests is the primary validation dataset
`Z:\pix\_astro\raw\_by_type\light\NGC7000_tests` — 1701 frames, 2025-08-17 to 20, gain 252,
offset 15, −10 °C. Six exposure rungs (15/30/60/120/240/480 s) at **exactly 9600 s each**,
**fully interleaved across all four nights**. Equal-integration design: whichever rung stacks
best *is* the empirical optimum, and the model must predict that ranking.
Sky variation between nights is corrected using per-frame sky level — which forces the sky term
to be modelled properly rather than fitted away.
**Rejected:** equal-*count* subsetting to save disk; it would trivially favour long subs and
destroy the experiment.

### D8. Bulk data stays on Z:; C: is cleared first
C: has ~12 GB free; the ladder alone is 27 GB and its calibrated intermediates ~110 GB. Repo and
`results/` on C:, all frames and PixInsight intermediates on Z:. `astro/` and `learn_astro/`
(~11 GB) archive to Z: **after** harvesting their sweep data.
**Open:** an external SSD would materially speed up the PixInsight runs if one exists.

### D9. Calibration: darks and flats matched by header, no silent substitutes
Darks are foldered by exposure but **mixed by gain and temperature inside those folders** — the
`060` folder holds both gain 252 @ −10.0 °C and gain 50 @ −10.5 °C. Selection is by header
(gain 252, offset 15, −10 °C, matching exposure), never by folder. Flats for the ladder nights
exist: `flat/20250818|19|20`, gain 252, −10.5 °C.
**Known gaps:** the 15 s darks sampled are gain 50 only; the 240 s darks are gain 50 @ −20 °C.
Both re-shot if the header index confirms the gap. Fallback for a rung that cannot be matched:
pedestal subtraction only, **stated explicitly in the results, never substituted silently.**

### D10. Cooling fixed at −10 °C
The 2026 bias frames requested −20 °C and sat at −10.5 °C — a library calibrated to a label it
never met. −10 °C is measured as reachable and holdable year-round, which maximises calibration
library reuse.
**Rejected:** seasonal setpoints (library fragmentation); analytic dark scaling (fragile on CMOS,
since amp glow and hot pixels do not scale linearly).
**Expectation to test:** the thermal term is negligible against sky glow at f/4.8. If so, cooling
leaves the optimisation entirely and becomes a calibration-stability decision only. A negative
result here is a real result.

### D11. Gain axis: full on-sky grid, driven by an ASIAIR plan
4 gains (50, 100, 200, 252) × 4 exposures (30, 60, 120, 240 s), 1200 s per cell
(40/20/10/5 frames) ≈ 5.3 h of integration, 2–3 nights. **Interleaved across nights**, one
target held in a high-altitude window so altitude does not confound.
Gain and exposure are *separable* for background SNR — gain enters only through read noise and
full well — and *coupled* only through the star-saturation constraint, which is analytic. So the
grid is a falsification check, not a discovery instrument. A minimal 3-gain check was proposed on
cost grounds and withdrawn once ASIAIR planning made the full grid nearly free in human effort.

### D12. Camera control: sweep automation only
A thin driver over `zwoasi` pointed at `~/Documents/ASI SDK/lib/x64/ASICamera2.dll`. One entry
point: a list of `(gain, exposure_s, temperature_C, n_frames)` plans producing labelled FITS plus
a `manifest.json` recording **requested vs. achieved** for every value.
**Non-negotiable:** wait for the sensor to reach *and stabilise at* setpoint, with a timeout, and
record the achieved temperature — that is the documented failure in the existing data.
**Rejected:** ROI (changes noise statistics), binning (a different regime needing its own
characterisation), EAF control (sharpness is out of scope), live view, any general capture app.

### D13. Repo, documents and formats
Layout: `astropix/` (library) · `notebooks/` · `data/` · `protocols/` · `pjsr/` · `results/`.
Library budget: **~1000 lines until the model is validated**, six modules — `fits.py`, `cfa.py`,
`stats.py`, `model.py`, `sweep.py`, `pixinsight.py`. A seventh requires a conversation.
Git yes; remote `github.com/nz25/astropix` as offsite backup, added when convenient.
Tracked: code, notebooks with **outputs stripped**, `protocols/`, `pjsr/`, `results/`, the four
Markdown files. Ignored: `data/`, `venv/`, all FITS.

**Formats:** CSV for sweep results — many rows, one per condition, diffs readably in git, opens in
pandas or Excel. JSON for derived constants — a handful of scalars, each needing nested provenance,
which is exactly what CSV is bad at.

**Exactly four Markdown files, and no fifth without deleting one.** `learn_astro` carried eight
overlapping documents and the knowledge thinned until restarting beat reading:
- `MISSION.md` — scope and success criteria; rarely changes
- `DECISIONS.md` — this file; append-only
- `FINDINGS.md` — what we learned about *this* rig, in prose, each entry citing its `results/` file
- `CLAUDE.md` — how a new session boots

### D14. Every constant carries provenance, enforced in code
`{value, unit, uncertainty, source_frames, measured_on, notebook}`. The model refuses to run on a
constant that lacks provenance. Confidence, in practice, *is* traceability: in three months
neither of us should have to remember whether a number was measured or assumed.

### D15. Header index, folded into `fits.py`
One pass over ~15,000 frames on Z: writing a local CSV into `results/`. Header scanning over SMB
is slow enough to have timed out a 5-minute census during this session. Three consumers already
exist: dark/flat matching (D9), per-frame sky extraction (the model's sky term), and phase-2
scheduling. Folded into `fits.py` rather than becoming a seventh module, preserving D13's budget.

### D16. Build order — steps 1 to 4 need no hardware and no clear sky
1. `fits.py` (read, header ground truth) + `cfa.py` (RGGB plane split)
   - 1.5 header index over Z:
2. `stats.py` — robust sigma, validated against PixInsight (contract 1)
3. Re-analyse the harvested PTC / offset / linearity sweeps; **settle the e-/ADU unit question first**
4. `model.py`, built from measured constants
5. `pixinsight.py` plus the PJSR harness
6. `sweep.py` plus camera automation, for the gaps the old sweeps leave

### D17. Phase 2, explicitly deferred
Scheduling (altitude and moon), optics and vignetting characterisation, the two-exposure HDR
strategy, filter evaluation. Sky brightness is a **model input from day one**, so scheduling later
plugs into a slot rather than forcing a rewrite.

### D18. Frame type is determined from pixel statistics, not from `IMAGETYP`
Supersedes the "match by header" rule of D9 in its strong form. Some flats and darks in the
archive were captured under a Light subframe type, so **neither folder nor header is
authoritative**. The index classifies each frame from its own data — bias sits at the pedestal
with small spread; dark sits near the pedestal with a hot-pixel tail and scales with exposure;
flat has a high, smooth, structureless median; light has a low median plus point sources — then
records the measured type, the declared `IMAGETYP`, and a `type_agrees` flag.
Disagreements are a **finding and a cleanup work-list**, not a hazard. Header fields that describe
*capture settings* (gain, offset, exposure, set-temp, achieved temp) remain trusted; only the
frame-type label does not.

### D19. The index is incremental, and the archive freezes during a measurement run
Keyed by `(path, size, mtime)`. A refresh walks the tree — cheap — and reads headers only for new
or changed paths, since header reads over SMB are the expensive part. **Rows are never deleted:** a
vanished path is marked `missing`, so a result citing a file that later moved stays traceable.
Each snapshot records `indexed_at`; each file in `results/` records the snapshot it used.
**The archive is frozen while an analysis is producing numbers for `results/`** — refresh between
runs, never during — because an archive that moves mid-analysis produces irreproducible results.
Content hashing is **not** done wholesale (a 16 MB read per file over SMB), but **is** done for the
specific frames underpinning a published constant, with the hash stored in that constant's
provenance record.

### D20. Archive reorganisation is deferred and index-driven; ingest gets an inbox
The cleanup is an **output** of the index, not a prerequisite for it — re-sorting by the same
metadata that proved unreliable would only re-encode the error. It becomes a standing side project
runnable any time after build step 1.5, verifiable by re-indexing and confirming nothing changed
but paths. The index yields three cleanup products nearly free: frames whose measured type
disagrees with their label, calibration sets orphaned from any usable session, and near-duplicates.
**Do not delete calibration frames on "not useful" grounds until the model is validated.** A dark
set that looks pointless today may be the only evidence for a dark-current point at a temperature
that is hard to reproduce. Lights from a poor night are far safer to cull than any calibration frame.
Phase 1 is unaffected either way: it needs the six NGC7000 rungs, their matching darks and the
ladder-night flats, which the index locates regardless of where they sit.

**Ingest is manual, so new sessions land in a staging folder** (`raw\_inbox\`), indexed separately
and promoted into the archive only after classification and verification. This makes ingest the
single point where mislabeling is caught, and it makes the freeze rule trivial to honour — the
archive proper never changes mid-run; only the inbox grows.

### D21. Hardware: RAM before SSD; integrate rung by rung
The workstation is a Lenovo 20NU — **i3-8145U (2C/4T), 7.7 GB RAM, one 8 GB SO-DIMM in a
two-slot board (32 GB max), USB 3.1 xHCI (~450 MB/s practical port ceiling)**. A calibrated
32-bit float frame is 33.2 MB, so the ladder's peak working set is ~170–200 GB.

- **A 1 TB external SSD at ~1 GB/s is correctly sized** (5x headroom) and more than fast enough;
  the port caps below the drive anyway. Prioritise **sustained write and a DRAM cache (TLC, not
  QLC)** over headline speed — writing 56 GB exhausts any SLC cache, and a QLC drive then drops
  to ~100–150 MB/s, *slower than the network drive*, precisely when it matters.
- **RAM is the tighter constraint and the cheaper fix.** With 8 GB, PixInsight cannot hold a stack
  in memory and falls back to buffered row-chunk processing, multiplying I/O. A second 8 GB SO-DIMM
  costs a fraction of the SSD, relieves that pressure and enables dual-channel. Buy RAM first.
- **Integrate rung by rung, never the full 1701-frame ladder at once.** Each rung is a separate
  stack by design — comparing them *is* the experiment — so nothing is gained by a combined
  integration, and the memory pressure is avoidable. This rule holds regardless of hardware.
- The 2 TB "General UDisk" USB stick is **unproven and not to be used**: it failed to mount
  (partition present, volume reports size 0), and the generic controller string at that capacity
  matches the counterfeit-capacity pattern. Not to be trusted with frames until verified end to end
  with `h2testw` or `f3`.

Until the SSD arrives, bulk data and PixInsight intermediates stay on Z: as per D8. Phase 1
steps 1–4 are not I/O-bound — indexing reads headers, not pixels — so nothing is blocked.

---

## 2026-08-27 — Build session 1 (steps 1 and 1.5)

### D22. `sep` is dropped; `photutils` does source detection
`sep` ships no wheel for Python 3.14 and its C extension will not build here — the Visual
Studio toolchain is present but the Windows SDK headers are not (`io.h` missing), and the
maintained `sep-pjw` fork fails identically. `photutils` 3.0.0 is already a dependency, is pure
Python over numpy, and covers what the star-colour constraint needs: detection, centroids and
aperture photometry on a CFA sub-plane.
**Rejected:** installing the Windows SDK to build one package; pinning Python back to 3.11 —
the environment was verified against 3.14 and nothing else needs downgrading.
**Revisit if:** star photometry turns out to be throughput-bound, which on 1701 frames it may.

### D23. `astropix/test.py` sits outside the library budget
D13's ~1000-line, six-module budget governs *modelling* code — the part that has to be held in
one head. Tests are the opposite: they exist so that nothing has to be remembered. `test.py`
carries no physics, nothing imports it, and it runs entirely on synthetic frames written to a
temp directory, so it needs neither Z: nor clear sky and is safe to run while the archive is
frozen (D19). It runs as `python -m astropix.test` with no test framework, or under `pytest`.
**Rejected:** a `tests/` directory outside the package (a seventh top-level thing in the layout,
for no gain); depending on `pytest` (an install for a suite that is 18 asserts).

### D24. The robust sigma estimator is sigma-clipped std, not MAD
Superseding nothing — this is new evidence, and it changes the design of `stats.py` (step 2).

Measured: every stored value on this rig is an exact multiple of 16 (the 12-bit ADC bit-shifted
into a 16-bit file), so the quantiser step is 16 file-ADU. **MAD is itself an order statistic of
those quantised deviations, so it can only return multiples of 1.4826 x 16 = 23.72.** On
simulated Gaussian noise quantised to that grid, MAD errs by -100% at sigma = 0.25 steps
(it returns exactly zero), +48% at 1 step, -26% at 2 steps, and only settles inside 5% above
~8 steps. It never raises; it returns a plausible number.

Standard deviation is nearly immune (+4.0% at 1 step, +1.0% at 2, 0.0% above 4) because rounding
error averages over millions of pixels instead of being read off a single order statistic — but
std is not robust to stars and hot pixels, which is why MAD was reached for first.

So: **reject outliers with a percentile/MAD cut (robust, and only needs to be roughly right),
then take the standard deviation of the survivors.** Neither half suffices alone.

Consequence for existing numbers: the `sigma` column in `results/frame_index.csv` is MAD-based.
It is a valid *classification feature* and it is **not** a noise measurement. Every gain-50 frame
in the archive reports sigma = 23.72 exactly — one ADC step — which is the failure, not the
sensor. Nothing may feed that column to the PTC.
**Open, for step 3:** at gain 50 the read noise is around 0.5-1 quantiser step, where even
sigma-clipped std carries a 4-15% bias. The low-gain end of R(gain) needs the PTC variance fit,
not a single-frame sigma, and the residual bias must be quantified before that point is published.

### D25. Saturation is a quality flag, not a frame type — supersedes the `saturated` class of D24's session
Build session 1 introduced a fifth measured type, `saturated`, for frames clipped across the
sensor. Denis's read: those are almost certainly lights at the end of a planned session, taken
into morning twilight. Folding them into `light` is right, and for a better reason than
convenience — **saturation is orthogonal to what a frame is.** A blown flat and a dawn light are
both saturated and are not the same kind of frame; mixing a quality attribute into the type
taxonomy is a category error, and it would have made `measured_type` unable to answer the only
question it exists to answer.

Supporting evidence from the partial index (4,489 calibration frames):
- **Not one bias, dark or flat clips anywhere** — the largest `sat_frac` among them is 4e-6. In
  this archive, saturation occurs only in the lights.
- **Every flat is 1, 2 or 3 s** (1,792 frames, max 3.0 s), against 15-480 s for the ladder lights.

So exposure separates a blown flat from a dawn light, and `FLAT_MAX_EXPTIME = 5.0 s` is a
*measured* threshold with 5x margin, not a guess.

**Stated honestly, because it is the one branch that is not a measurement.** A fully clipped
frame has no pixel evidence left: level pins to full scale, sigma and clump go to zero. The
classifier therefore falls back on a capture setting, which D18 leaves trusted, and the code says
so at the branch. Saturation stays recoverable from the stored `sat_frac` column, which is what
downstream excludes on — nothing is lost by folding the type.

**Still to verify, once the lights are indexed:** that the clipped frames really do sit at the
*end* of their sessions in time order. The index carries `DATE-OBS`, so this is a check, not a
belief. If clipped frames turn up mid-session, the cause is a light leak or a passing car and the
attribution needs revisiting.

**Note on revising classifier thresholds at all:** every input `classify` takes is a stored column
in the index, so a threshold change can be replayed over the whole archive without re-reading a
frame (`reclassify()` in notebooks/01). Classification is cheap to revisit; the sampled read is not.

### D26. One rig, enforced in code — `_canon` is out of scope
`Z:\pix\_astro\raw\_by_type\_canon` holds frames from a retired camera. They are outside the
project by definition: every constant here is a property of *this* sensor, and a mixed archive
would let a foreign frame contribute to a PTC fit or a dark library without announcing itself.

Nothing has been contaminated — the index was pointed at the four type folders, which are
`_canon`'s siblings, and all 7,239 frames indexed so far report `INSTRUME = ZWO ASI585MC Pro`.
The risk is future, not past, and it is a sharp one: **`_canon` has its own
`bias/dark/flat/light` beneath it**, so pointing the walk one level higher at `_by_type` pulls
those frames into exactly the buckets where they would look plausible.

Two guards, deliberately redundant:
- `walk()` prunes `EXCLUDE_DIRS = ("_canon",)` from the traversal, so nothing under it is ever
  stat'd, let alone read. Cheap, and it is the one that saves the time.
- `refresh_index()` marks any frame whose `INSTRUME` is not `ZWO ASI585MC Pro` with
  `status = "other rig: <name>"`. This one survives a folder rename, and it is the backstop.

**Marked, not dropped.** A foreign frame that reaches the archive is a cleanup item (D20) and
silence would hide it; the row is still written, with its measured type intact, and simply
fenced off from `status == "ok"` — the same treatment a `missing` path gets under D19.
**Rejected:** deleting or moving `_canon` (not ours to reorganise, and D20 defers archive
reshuffling); trusting the folder layout alone, which is precisely the assumption D18 broke.

### D27. A bright frame is separated from a flat by exposure, not by level alone
The first classifier called any frame above `0.15 x full scale` a flat. The index found 1,052
frames that break it: lights at gain 252 and 120-480 s whose *sky* sits at 8,000-28,000 ADU
without clipping. Twilight and a flat panel look identical to a level cut.

`classify` now folds the bright and clipped cases into one branch — above the level cut **or**
clipped, the answer is `flat` if the exposure is <= `FLAT_MAX_EXPTIME` (5 s) and `light`
otherwise. This is the same reasoning as D25 and it is the one branch in the classifier that is
an *inference* rather than a measurement, which the code says at the branch.

**The lesson is bigger than the fix.** Those 1,052 frames were first reported as label
disagreements — as the archive being wrong. The archive was right; the measurement was wrong.
The tell was in the shape of the error: a genuine capture-time labelling fault is
*one-directional* (light-declared-as-dark, never the reverse), and 1,052 flats appearing only
inside light folders on long exposures at high gain is not that pattern. Before a disagreement
between our number and the world is written down as a finding about the world, the number gets
checked.

Replayed over the full index without re-reading a frame; 1,052 rows moved `flat` -> `light`, and
the label disagreement count fell from 1,736 to 684.

### D28. NGC7000_tests is a 2 x 6 grid, not a 6-rung ladder — supersedes D7's description
Measured from the index (`results/ladder_census.csv`), D7 is wrong on four counts. The dataset is
1,701 frames, all lights, but:

| | D7 says | measured |
|---|---|---|
| gain | 252 | **both 50 and 252** |
| integration per rung | 9600 s | **6720 s (gain 50), 6240 s (gain 252)** |
| nights | 2025-08-17 to 20 | 2025-08-17, 18, 19 and **2025-09-18** |
| interleaving | all four nights | **each gain spans only its own two nights** |

**What survives, and is better than promised.** Equal-integration holds *exactly* within each
gain (448x15 = 224x30 = 112x60 = 56x120 = 28x240 = 14x480 = 6720 s), and the six rungs are
interleaved across that gain's two nights. So the sub-exposure experiment is sound and there are
**two independent instances of it**, at opposite ends of the gain axis. The equal-integration
logic of D7 — whichever rung stacks best *is* the empirical optimum — holds within each gain.

**What is lost.** Gain is perfectly confounded with night: the two halves share no observing
night and are a month apart. Any cross-gain SNR comparison from this dataset measures the
weather. **The HCG-straddling pair required by the D2 validation gate cannot come from here** —
it must come from the fresh interleaved grid of D11, which this confirms as necessary rather
than merely prudent.

56 ladder frames (3.3%) are clipped, concentrated in the 15 s rung which runs latest into dawn;
they are excluded by `sat_frac`, not by re-typing.

### D29. Zero-byte frames are a delete list, not a mystery
All 12 unreadable files in the archive are exactly 0 bytes, and each is the last or near-last
frame of its run by sequence number (`dark/002` 0098-0100, `flat/20260320` 0059-0060,
`flat/20260813` 0055-0060, `light/M 106` 0096). Interrupted writes at session end.
Listed in `results/unreadable_frames.csv`. Safe to delete — no calibration set loses coverage —
but under D20 nothing is deleted from the archive until the model is validated, so they stay,
marked `unreadable: OSError` and fenced out of `status == "ok"`.

---

## 2026-08-27 — Build session 4 (reset)

### D30. The record is reset to the index, and three policies move to `CLAUDE.md`
Sessions 2 and 3 built `stats.py`, notebook 02 and a set of conventions on top of an index whose
own notebook could not rebuild it. Rather than patch that, the state is reset to the point the
archive index was the only artifact, and rebuilt from there. **Removed:** `astropix/stats.py`,
`notebooks/02`, every file in `results/`, the `FINDINGS` entries derived from them, and the
former D30–D36. All of it remains in git history at `9019bfe`; nothing is lost, it is
de-published.

**Kept deliberately:** D1–D29, because D24–D29 are the recorded reasons for thresholds still live
in `fits.py` — `FLAT_MAX_EXPTIME`, `EXCLUDE_DIRS`, saturation as a quality flag. Deleting the
reasoning while keeping the code is the failure this project exists to avoid. `vendor/` is kept
too; the DLL is real and its licence is beside it.

**Two kept entries now cite files that are gone.** D28 cites `results/ladder_census.csv` and
D29 cites `results/unreadable_frames.csv`. History is not edited, so the citations stand as
written; both files are at `9019bfe`, and both conclusions are re-derivable from a rebuilt index.
Treat them as claims awaiting a citation until a notebook regenerates the evidence.

**Three policies move out of here and into `CLAUDE.md`** ("How work is recorded"): reusable code
lives in the package, notebooks stay minimal and import the library, and nothing reaches
`results/` except through a notebook. They belong in the boot document because they govern every
session, not one. `DECISIONS` records *what was chosen and rejected*; `CLAUDE.md` records *how we
work*. The third is asserted by `tests/test_record.py`.

**Rejected:** rolling the git history back to `f09bdcc` and force-pushing. `CLAUDE.md` says never
edit history, the two commits are already on the remote, and the notebook 01 committed there had
no cell that writes the index at all — the rollback would have restored exactly the orphaned
state that prompted it.

### D31. `sweep.py` becomes `asi.py` — supersedes D13 and D16's module list
The sixth module is `asi.py`: the `zwoasi`/`ASICamera2.dll` wrapper and everything camera-facing.
D13 and D16 called it `sweep.py`, naming it after one use rather than after what it owns. Sweep
orchestration is a caller, and callers of a camera live in notebooks until they earn a module.

### D32. Tests live in `tests/`, outside the budget — supersedes D23
D23 kept the suite in `astropix/test.py` and exempted it from the line budget. It is now a
package, `tests/`, with one `test_<module>.py` per library module plus `test_record.py` for the
repo rule. `tests` rather than `test` because Python's standard library already owns `test`, and
shadowing it is the kind of failure that shows up somewhere unrelated. Run with `python -m tests`
or `pytest tests`; still no dependency beyond the library, so it runs on the capture machine
mid-session.

### D33. Build step 3 is not settled — the reordering is open
D16 step 3 is "re-analyse the harvested sweeps"; the alternative is bench capture first, with
`asi.py` and a setup notebook ahead of the PTC. Left open deliberately rather than decided in
passing. **What is known:** a re-analysis of the harvested 61-step sweep does settle the
`EGAIN` unit question — measured gain agreed with header `EGAIN` to 2% once the factor of 16 was
accounted for. That result is not carried forward here; it is in this session's transcript only,
and would have to be re-derived by whichever path is chosen.

### D34. `cfa.py` becomes `spatial.py`, and `fits.py` gives up pixel interpretation — supersedes D31's list
`fits.py` was two modules wearing one name: FITS reading and index maintenance on one side,
`frame_features`, `classify` and seven classification thresholds on the other. They shared a file
and nothing else. Split along one invariant, stated in `CLAUDE.md`:

> **Only `spatial.py` and `stats.py` touch pixel arrays.**

- **`spatial.py`** (was `cfa.py`) — *where* things are. `split`, `PLANES`, `bright_pixels`
  (public, was `fits._bright_pixel_stats`), `TAIL_K`. Later: vignetting, amp glow, source
  detection (D22). All of those are "where in the frame", and none of them belonged in a module
  named after a Bayer pattern.
- **`stats.py`** — *how much* things vary, plus the verdict those numbers support.
  `frame_features`, `classify`, the thresholds, `FULL_SCALE`.
- **`fits.py`** — files in, index rows out. 325 → 216 lines.

Dependency chain is one-way, `fits.py` → `stats.py` → `spatial.py`, which is what makes almost
every test runnable on a bare numpy array.

**`classify` sits in `stats.py` and returns a verdict, not a statistic.** Acknowledged wart; the
alternative was leaving it beside `scan_frame`. It reads a features *dict*, never pixels, so the
invariant holds either way — but it and `frame_features` are read together and change together
(D25 and D27 each moved both), and seven classification thresholds in a module called `fits` was
the smell that started this.

**`label_planes_by_flux` is deleted.** It guessed which sub-plane held red, from the data, as a
check on `BAYERPAT`. Nothing ever called it but its own two tests. **RGGB is a project constant**
— one rig, one sensor, one orientation — and `split` already raises on any other pattern, so the
guesser was a check on a guard that already existed. `bayerpat` remains a column in the index, so
if a frame from elsewhere ever appears the check is a groupby, not a module.

**Pure code motion: the index CSV is byte-identical either way.** Done before the scan only
because `results/` is empty and there is nothing to invalidate. Library: 417 lines of ~1000.

### D35. The library takes one frame; the notebook takes the loop — supersedes D15
`fits.py` owned `walk`, `load_index`, `_write_index` and a 70-line `refresh_index` that
walked the archive, decided what to re-read, checkpointed, marked vanished frames and printed
progress. None of that is about a FITS file. Orchestration moves to `notebooks/01`, and the
package keeps only what is true of a single frame:

| stays in `astropix` | moved to the notebook |
|---|---|
| `read`, `sample_blocks`, `capture_settings` | walking the four archive roots |
| `scan_frame` — every column the index records about one frame, `status` included | the loop, progress, checkpointing |
| `needs_rescan`, `stat_row` — the per-frame incremental decision | reading and writing the CSV |
| `sha256` | marking vanished frames `missing` |

`fits.py`: 216 → 138 lines. Library total 339 of ~1000. D15 folded the index into `fits.py` to
avoid a seventh module; the module was never the problem, the loop was.

**`needs_rescan` deliberately did not move.** Deciding whether *one* frame changed is per-frame
work, it is the single most consequential line in the scan — wrong one way and every refresh
re-reads 15,000 frames, wrong the other and a changed frame is never re-read — and it carries a
real trap: `mtime` round-trips through CSV, so the comparison is on `repr` strings rather than
floats. That belongs in tested code. Five tests cover it, including the CSV round-trip.

**Accepted cost.** The D19 guarantees that used to be asserted by
`test_index_round_trip_is_incremental_and_never_forgets` — rows never deleted, atomic write,
vanished frames marked — are now notebook code and untested. Mitigated, not solved, by a dry run
of the notebook against a synthetic archive covering a first pass, an unchanged re-run, a touched
frame and a deleted frame. If that loop grows a third behaviour, it has earned a test and should
come back into the package.

**`scan_frame` gained `status`.** The rig check (D26) was in `refresh_index`; it is per-frame, so
it belongs with the frame description. A foreign frame is still described and fenced, never
dropped.

### D36. The `Z:` archive is a test corpus; project data is shot for the purpose
The index made it tempting to read the archive as a rig that had failed a temperature policy —
14% of frames off setpoint, two setpoints, 684 labels disagreeing with their pixels. That
reading is wrong, and correcting it is the decision.

**Those frames predate this project and every convention in it.** They are ~15,000 frames from a
year of ordinary imaging: material of varied reliability, valuable as **test data** for
exercising code against real pixels, and as the route into the NGC 7000 exposure ladder. They
are not expected to comply with anything here, and non-compliance is not a finding about the
sensor.

**`CLAUDE.md`'s −10 °C is a bench convention and a modelling simplification**, adopted after most
of the archive was shot. The model's first pass treats temperature as fixed rather than as an
axis; that is a scope boundary to revisit when the thermal term is explored, not a claim about
historic data. The line said "fixed at −10 C" and now says which of those two things it means.

**Two sources, different expectations.** `Z:` is the corpus. `data/` holds frames captured *for*
this project — bench runs and deliberate on-sky tests, shot to a protocol. The layout entry for
`data/` said "bulk frames live on Z:", which had it backwards.

**And a preference, stated so it is not re-argued each time: reshoot rather than reason around
suspect data.** Where an archive subset or a classifier verdict looks unreliable, re-taking the
frames costs less than the argument and leaves a number that can be defended. This is why the
684 disagreements are recorded in `FINDINGS` as an open observation rather than resolved by
inference.

### D37. Every notebook has an agreed purpose before it exists
Added to `CLAUDE.md` under "How work is recorded", alongside the three rules already there.

A numbered notebook opens by saying what it is for and what it is not for, and that purpose is
agreed in conversation before the notebook is written. Two reasons, and the second is the one
that prompted this:

1. **A notebook nobody asked for is scope growth with a table of contents.** Two prior attempts
   at this project died that way.
2. **The purpose is the context that stops a later reader misreading the data.** Without
   "`01` indexes historic frames of varied reliability, for testing", the temperature spread in
   that index looks like a rig fault instead of a description of a corpus — which is precisely
   the mistake this session made before Denis corrected it.

`CLAUDE.md` carries the table of agreed purposes, so a session that reads its boot documents
knows what each notebook is claiming to be.

### D38. `LEGACY.md` — a fifth Markdown file that exists to be deleted
D13 allows exactly four Markdown files, "and no fifth without deleting one". This is the fifth,
and the exception is granted on one property no other document has: **its success condition is
its own deletion.**

D13 exists because `learn_astro` carried eight overlapping *permanent* documents and the
knowledge thinned until restarting beat reading. A queue with a termination condition has the
opposite failure mode — it either drains or visibly does not. So the exception is safe only while
draining stays mechanical, which is what the schema and the tests are for.

**What it holds.** 32 claims harvested from `astro/` and `learn_astro/`, none verified here. Five
required fields per entry: `Claim`, `Source`, `Consumed by`, `How to check`, `Lands in`. The last
two are what make it a work item rather than a note. Entries are grouped by the build step that
consumes them and cited by number from wherever they land, so the trail survives the deletion.

**What was excluded, deliberately:** anything MISSION scopes out (auto-STF, stretching); anything
already independently confirmed here (the 12-bit shift, MAD on quantised data — D24); and method
aphorisms, which are writing advice rather than hypotheses.

**Nothing in it is treated as fact.** It came from a codebase without this project's provenance
discipline, and `learn_astro/kb/measurements.md` explicitly retracts one of its own published
fits (L27). Every number is a prediction to falsify — which is the more useful form in any case:
if our own PTC independently reproduces their 9.382 e⁻/ADU, that is far stronger evidence than
inheriting the number would have been.

**Enforced by three tests** in `tests/test_record.py`: every entry carries all five fields, ids
are unique, and the file must not survive empty — the last one asserts the termination condition
rather than hoping for it.

**Rejected:** copying `kb/` wholesale into `vendor/` (2 547 lines of another project's docs,
mixing verified and unverified); citing the retired repos by path instead (they are retired and
may be deleted); and folding the entries into the existing four (they are neither decisions nor
findings until checked, and would distort both files).

### D39. No data is harvested from the retired projects — supersedes D33 and D16's step 3
Denis's call, 2026-08-27. The old sweeps are not re-analysed and their frames are not used. What
crosses over is **claims, not data**, and those go through `LEGACY.md` as hypotheses this project
verifies for itself (D38).

D33 left the ordering of build step 3 open between re-analysing the harvested sweeps and
capturing fresh. That question is now closed: there is nothing to re-analyse. D16's step 3,
"re-analyse the harvested PTC / offset / linearity sweeps", is void, and every constant in
MISSION's table comes from a measurement this project makes.

**The reason is the one the whole record discipline rests on.** A number inherited from a
codebase without this project's provenance rules cannot carry `{value, unit, uncertainty,
source_frames, measured_on, notebook}` (D14), so it could never enter the model anyway. Held as
a *prediction* instead it is worth more: an independent measurement that lands on 9.382 e⁻/ADU
is far stronger evidence than the number would have been on its own.

**The cost, stated plainly: D16's promise that "steps 1 to 4 need no hardware" no longer holds.**
`asi.py` and a working bench become prerequisites for `model.py` rather than build step 6. The
"no clear sky" half survives — the PTC, dark current, linearity and offset are all desk
measurements with the camera on a table.

**Consequence for `results/`:** it stays empty of constants until the bench runs. `frame_index.csv`
is the only artifact, and it indexes a test corpus rather than measuring the sensor (D36).

### D40. `protocols/` opens, and its items cite `LEGACY` rather than restating it
`protocols/bench-setup.md` is the first file in a folder D13 allocated and nothing had used. It
is a **pre-flight to be run**, not a document to be read: an ordered sequence of actions before
the first frame of any bench session.

**Each item cites the `LEGACY` entry that justifies it instead of repeating the reasoning.** That
keeps a claim in exactly one place while it is unverified — writing L01's white-balance argument
into both files is the duplication D13 exists to prevent. As an entry is verified and harvested
out of `LEGACY`, the action stays and its citation is replaced by the destination it landed in.
The protocol is therefore useful immediately, before any of it is confirmed.

**Item 0 is ours, not inherited: run the iPad for ten minutes before the first frame.** It is a
precaution against an untested hypothesis — LED backlights dim as they warm, which fits the
timescale of L31's unexplained 1.79% instability at gain 100 and survives the settling check the
retired project ran. It costs ten minutes of a session lasting hours.

**And it carries its own removal condition**, which is the part worth keeping: *if the L31
stability trace shows a flat line from cold, delete item 0.* A precaution whose reason has been
falsified is a ritual, and rituals are how a protocol grows until nobody reads it.

**Rejected:** adding the warm-up to `LEGACY.md`. That file holds claims *inherited* from the
retired attempts; putting our own ideas in it blurs what it is and breaks the story that it
empties itself.

### D41. One unit for the whole project: the ADC count — supersedes MISSION's file-units `g(gain)`
The camera digitises to 12 bits and stores the value bit-shifted ×16 into a 16-bit FITS
container. That has been true since the first frame; what changes here is that we stop
*compensating* for it at every use site and instead convert once, at the edge.

**Everything this project measures, publishes or models is in ADC counts = stored / 16.** Full
scale 4095, gain-252 pedestal 77. The canonical statement lives in `CLAUDE.md` under "Rules that
are not negotiable", and every other document cites it rather than restating it — the same
discipline D40 applied to `protocols/` and `LEGACY`.

**The reason is a trap with a countdown on it.** Header `EGAIN` is quoted per ADC count, so in
file units it must be divided by 16 before use or electron counts inflate 16×. That rider was
repeated in seven places, and a fact that has to be remembered at every use site eventually is
not. In ADC counts `EGAIN` simply applies, and every external figure — L25's table, the ZWO
datasheet, SharpCap — is directly comparable instead of needing a conversion first.

**The conversion is exact, and that is not an assumption.** `mult16_frac` is 1.000000 at min,
mean and max across all 15,090 readable frames (`FINDINGS`, 2026-08-27), so `x >> 4` loses
nothing and stays integer. `stats.to_adc` performs it and **raises rather than truncates**: a
value with low bits set did not come from this camera's raw path, and shifting it away would turn
a file we do not understand into a plausible number. `frame_features` measures `mult16_frac` on
the stored values *first*, because reading the check off converted data would be circular.

**Four places keep stored units, deliberately**, and `CLAUDE.md` names them so they are not
"fixed" later: the raw reader `fits.read` and its `% 16` test; `mult16_frac` itself; L01's
white-balance step-of-16 diagnostic in `protocols/bench-setup.md`, which goes vacuous when the
step is 1; and the PixInsight boundary, where PI normalises by 65535 and the conversion is
therefore `v × 65535 >> 4`, never `v × 4095` (L20 — 65535/16 is 4095.9375).

**Consequences.** `stats.FULL_SCALE` becomes `ADC_FULL_SCALE = 4095`, and `sat_frac` tests
`>= 4095` exactly instead of the `65535 - 15` fudge that existed only because 65535 is
unreachable. `FLAT_MIN_LEVEL` is a *fraction* of full scale and so needs no change. The
bright-pixel floor `max(sig, 1.0)` now means one quantiser step rather than a sixteenth of one,
which is the correct semantics and will lower `tail_frac` on the 546 frames whose sub-plane MAD
is exactly zero — all saturated lights, typed by the `sat_frac` branch before clumping is
consulted, so no `measured_type` should move.

**D24 is not edited.** This file is append-only and its arithmetic (MAD lands on multiples of
1.4826 × 16 = 23.72) is correct in the units it was written in. In ADC counts the same statement
reads: MAD returns multiples of 1.4826, one quantiser step. The reasoning is untouched.

**Not yet done at the time of writing:** `results/frame_index.csv` is still in stored units and
must be rebuilt by re-running `notebooks/01` — with the existing CSV moved aside first, since
`needs_rescan` skips unchanged frames and would otherwise preserve the old numbers under a fresh
timestamp. `FINDINGS` and `notebooks/02` restate their figures afterwards. `CLAUDE.md` carries a
dated pending line until that lands.

**Rejected:** converting the index arithmetically instead of re-running it — the file would no
longer be what `stats.py` produces, which is exactly the traceability D33 exists to protect.
Also rejected: converting inside `fits.read`, which would destroy the evidence for the check that
licenses the conversion, and would make `fits.py` interpret a value.

---

## 2026-08-28 — Build session 5

### D42. The documents split three ways: canonical, archive, and Denis's — supersedes D13's four-file symmetry
D13 gave four Markdown files equal standing and `CLAUDE.md` a boot order that read all of them.
In practice that made every rule a two-hop lookup: `CLAUDE.md` stated a rule and cited `D41`,
which stated it again with the reasoning, and `FINDINGS` restated the numbers a third time. Three
copies of a rule is three chances for them to disagree, and no way to tell which one is live.

**The four files no longer have equal standing.**

- **`MISSION.md` and `CLAUDE.md` are canonical.** Every live rule is stated in one of them, in
  full. Nothing a session must follow sits behind a citation. They reference each other and
  `results/` and nothing else.
- **`DECISIONS.md` is the archive.** Still append-only, still the record of what was chosen and
  rejected and why. It is *history*, consulted for the reasoning behind a rule, never to find out
  what the rule is. It drops out of the boot order.
- **`FINDINGS.md` is Denis's** — see D43.

The direction of citation is now one-way and downhill: the archive cites the canonical documents,
the canonical documents cite `results/`, and `results/` cites the frames. Nothing cites upward.

**What moved to stay canonical.** The classifier's known blind spot — the 684 `light`-labelled
frames measuring as `dark`, and the warning that selecting `measured_type == "light"` may be
short by up to 367 frames — was only ever in `FINDINGS`. It changes how frames are selected, so
it is a rule, and it now sits in `CLAUDE.md` under the frame-type rule it qualifies. The x16
container fact now cites `results/frame_index.csv` directly instead of prose about it, which is
one link shorter and one interpretation fewer.

**`LEGACY`'s `Lands in` field is retargeted.** Ten entries named `FINDINGS` as their destination.
A measured number now lands in `results/` with provenance; a rule lands in `CLAUDE.md`; a choice
lands here. "Lands in prose" was never a real destination — it is how a number arrives without a
unit, an uncertainty or a source frame, which D14 exists to forbid.

**The four `FINDINGS` citations already in this file are not edited.** This file is append-only.
They stand as historical text; from here, entries cite `results/`.

**Enforced, not just agreed.** `tests/test_record.py` asserts that the canonical documents carry
no citation out (excepting the one "Document status" block that names the other two in order to
de-reference them), and that nothing in the repo cites `FINDINGS.md`.

**Rejected:** keeping bare `D41`-style tags in `CLAUDE.md` as provenance-only markers. A tag you
are not meant to follow is decoration, and it is how the two-hop lookup grows back. Also
rejected: deleting `DECISIONS.md` outright. The reasoning behind a live threshold is the thing
this project exists to preserve; de-referencing it is not the same as discarding it.

### D43. `FINDINGS.md` is Denis's, and it is not a log
It changes owner. It is his own notes on what he has learned from this rig — kept small, written
for him, and **overwritten freely** rather than appended to. The dated-entries-and-marked-
corrections contract it carried is dropped: git is its log, and a file that must never lose a
sentence grows until nobody reads it, which is exactly how `learn_astro` died.

**The consequence that matters: nothing may depend on it.** It is cited from nowhere, so it can
be rewritten or emptied without breaking anything. Anything load-bearing that lived there has
moved — to `CLAUDE.md` if it is a rule, to `results/` if it is a number, to here if it is a
choice. An agent does not write to it unless asked.

**Rejected:** leaving it as the shared findings log and merely relaxing the append-only rule. The
problem was never the rule; it was that a file Denis wants to keep small was also the place ten
`LEGACY` entries and two notebooks pointed at. Ownership without dereferencing would have lasted
one session.

### D44. The index is rebuilt in ADC counts, and D41's predictions are checked
D41 left the rebuild undone. It is done: `results/frame_index.csv`, 15,102 rows, 15,090 readable,
12 zero-byte, snapshot `2026-08-28T10:58:06`, with the previous CSV moved aside first so
`needs_rescan` could not preserve stale numbers under a fresh timestamp.

Compared row-by-row against the stored-unit index at `a7d81ab`:

- **The conversion is exact everywhere.** `old.level / new.level` is 16.0 at min, median *and*
  max across all 15,102 rows — not 16.0 on average, 16.0 on every frame.
- **No frame changed `measured_type`.** D41 predicted none should; zero did. The thresholds D24
  through D28 reasoned about are unaffected by the unit change, which is what licenses keeping
  their reasoning without re-deriving it.
- **One prediction did not hold, and it cost nothing.** D41 expected the bright-pixel floor
  `max(sig, 1.0)` — one quantiser step in counts rather than a sixteenth of one — to lower
  `tail_frac` on the frames whose sub-plane MAD is exactly zero. It did not: mean `tail_frac`
  moved from 0.00896739 to 0.00896736, and **no frame moved from a non-zero `tail_frac` to
  zero**. 546 frames have at least one sub-plane MAD of zero and 532 of them already read
  `tail_frac == 0` in both indices. The 520 with *all four* planes at zero are all lights with a
  median `sat_frac` of 1.0 — saturated frames, typed by the `sat_frac` branch before clumping is
  consulted, so the floor never reached them. Recorded because a prediction that turns out
  immaterial is still a prediction that was checked.

Six columns are new this run — `mean`, `median`, `min`, `max`, `std`, `sampled_px` — whole-frame
orientation for `notebooks/02`, read by nothing in `classify`. `std` there is pooled across the
CFA planes and so is dominated by channel balance rather than noise; `sig_*` is the uncontaminated
counterpart, and the two sit side by side so the gap D4 exists to prevent can be seen.

### D45. The controlled gain comparison is one night: 2025-08-19
Rescued from a `FINDINGS` correction footnote before that file changed owner (D43), because it is
a constraint on how the NGC 7000 set may be used, not an observation about it.

The set is a 2 x 6 grid (D28), and **verified exact at both gains** against the rebuilt index:
gain 50 runs 448/224/112/56/28/14 and gain 252 runs 416/208/104/52/26/13, every rung landing on
exactly 6 720 s and 6 240 s of integration respectively.

**But gain is confounded with night everywhere except one date.** Gain 252 ran 2025-08-17, 08-18
and 08-19; gain 50 ran 08-19, 08-20, 09-18 and 09-19 — a month apart but for the overlap. Only
**2025-08-19 carries both gains, each a complete ladder**, 221 frames at gain 252 and 219 at gain
50, same target, same sky. Any cross-gain comparison drawn from the set as a whole is comparing
observing conditions as much as gain. **Cross-gain comparisons come from 2025-08-19.**

**And the folder is not the dataset.** It also holds **301** frames from 2025-08-08 and 08-09 that
are not part of the grid — 300 at 60 s plus a single 120 s frame — at sky levels of 704 and 1 503
counts against the ladder's 281–295 at the same exposure, so moonlit, twilit or differently
framed. Included, they make the 60 s rung read 404 and the 120 s rung 53, and the design looks
broken when it is not. That single stray 120 s frame is the whole of the second discrepancy; the
earlier record described the strays as "300 frames, 60 s only" and missed it.

Sky is otherwise consistent within a gain: median level at the 15 s rung varies under 4% across
the gain-50 nights and under 5% across the gain-252 nights. All frames commanded −10 °C, all
achieved between −10.5 and −9.0 °C — the one temperature-consistent subset in the archive.

### D46. Two rules that were only ever habits: stripped notebooks, and no unreviewed commits
Both were already true in practice and neither was written anywhere a session would find it.

**Notebooks are committed with outputs stripped.** D13 has said so since the repo was laid out,
but D13 is the archive now, there is no `nbstripout` filter configured, and notebook 01 reached
the staging area with six cells of execution outputs during this session — caught by looking,
not by anything checking. The rule moves to `CLAUDE.md` where a live rule belongs, states plainly
that stripping is a manual step before staging, and `tests/test_record.py` now asserts it.

The test reads **`HEAD`, not the working tree**. A working copy full of outputs is the normal
state right after a run, and a suite that goes red every time `01` finishes is a suite that gets
ignored; what must never happen is that state reaching a commit. An `execution_count` fails on
its own, without outputs beside it — that is the half left behind when someone clears outputs by
hand, and a notebook carrying it looks clean in a diff while it is not.

**Nothing is committed without Denis's review and explicit confirmation.** The realistic failure
is not a commit from nowhere, it is reading "that looks right" as a green light, so the clause
says in as many words that silence is not confirmation and neither is an approving remark. It
covers `push`, `amend`, `rebase` and `reset`, because a rule naming only `commit` is satisfied by
an amend — which is worse, since an amend rewrites something already reviewed. And it is not
waived by a previous session having said yes: approval attaches to a change, not to a habit.

This is the first rule in `CLAUDE.md` that no test can assert, because it constrains behaviour
rather than an artifact. Recorded here so that limitation is deliberate rather than an oversight
someone later tries to "fix" with a hook.

**Rejected:** configuring a `filter.nbstripout` clean filter instead of the test. It would
prevent rather than catch, which is better — but it rewrites content silently on the way into
git, and this repo's habit is to assert rules visibly rather than hide them in machinery. Worth
revisiting if stripping is ever missed twice.

### D47. Notebook 02 re-executed against the ADC-count index, and what a unit change broke in it
D41 renamed `stats.FULL_SCALE` to `ADC_FULL_SCALE`. **`notebooks/02` referenced the old name and
had been broken since a7d81ab** — nothing noticed, because the test suite reads notebook JSON
for `results/` writers and never executes a cell. Re-running it was the first time anyone found
out.

Four more things were wrong in it, all the same species: a unit convention changed and the
notebook's *prose* was updated last session while its *arithmetic* was not.

- **The raw-pixel branch was still in stored units.** `F.sample_blocks` returns stored values
  deliberately (converting in the reader would destroy the evidence for the check that licenses
  converting), so 02 must convert, and did not. It now calls `ST.to_adc` once where the blocks
  arrive. The quantisation demonstration printed `MAD = 16 -> sigma = 23.72` directly under
  markdown asserting 1.4826, and the bright-pixel figure applied `max(sig, 1.0)` to stored values
  — a sixteenth of a quantiser step, which is the exact wrong-semantics D41 was written to fix.
- **A threshold silently loosened 16x.** `sigma < 100` meant 6.25 counts when it was written and
  100 counts once the index converted, turning a claim about 70% of frames into one about 98%.
  Replaced with a threshold expressed in rungs, which cannot rot the same way.
- **`0.9% of the frame` was wrong by 10x.** Six 32-row blocks of a 2160-row frame is 8.9%, and
  `sampled_px` now says so in the notebook rather than being left to arithmetic.
- **The `35x` figure does not exist in the data.** `stats.py`'s docstring and `01` both claimed
  the pooled `std` runs about 35x the per-plane `sig_*` on an archive flat. **No flat in the
  archive reaches 19x** — the distribution is a median of 14.5x, a maximum of 18.9x, and 02's own
  exemplar flat is 5.6x. Corrected in both places to the measured distribution. The claim was
  never checked against the index; it is retracted rather than adjusted.

**02 also gains the section it was missing.** `01` forward-referenced "see `02`, where `std` sits
next to `sig_*`" and 02 had no such content: the six summary columns D44 added were unexplained,
which contradicts 02's agreed purpose of explaining the measured columns. It now covers them, and
the ratio turns out to be worth having on its own — **bias and dark sit at 0.6-1.2x, where the
pooled and per-plane spreads agree because there is no colour, and everything with colour sits
above 5x.** That makes the ratio a light-leak detector: a "dark" reading 5 saw light.

**The lesson, and it is not about units.** Nothing in this repo executes a notebook. A notebook
can reference a symbol that no longer exists, print a number that contradicts the paragraph above
it, and pass every test — because the tests read notebooks as JSON, never as code. That is a real
gap in "the record is the only thing that survives a restart", and it is why 02 is now re-run
whenever the library's public names or units change, not merely re-read.

**Rejected for now:** executing notebooks in the test suite. It needs `Z:`, takes minutes, and
the suite is deliberately runnable on a copy that has neither the archive nor a checkout.
**Left open:** a cheap middle path — a test that parses `ST.`/`F.`/`S.` attribute references out
of the notebook JSON and asserts each one still exists in the package. That would have caught
`FULL_SCALE` in milliseconds with no frames and no kernel. Not written yet, and not written
without agreeing it first.

### D48. The off-diagonal cell resolved, and the frame-type rule scoped to the archive
*2026-08-28.*

**Two changes to the same rule.** D18 said frame type is determined from pixels, not from
`IMAGETYP`, and said it about every frame. It was only ever an argument about `Z:` — a year of
ordinary imaging shot before this project had conventions, where dark folders mix gain and
temperature and some darks carry a Light subframe type. Frames captured *for* this project land
in `data/` under a protocol that sets the subframe type deliberately. **Their declared type is
trusted.** Running a classifier on them is a diagnostic worth reaching for when a bench run looks
wrong, not a gate every frame must pass; a project that does not trust its own capture protocol
has a protocol problem, not a classification problem.

**The blind spot is resolved, and it was four populations wearing one number.** 684 frames
labelled `light` measured as `dark`. A dozen of each group opened whole:

- **200 genuine darks.** Gain 252, object `FOV`, sitting in `dark/002` and `dark/003` under a
  Light subframe type. Level exactly 77.000 on all 200 — the gain-252 pedestal — spread at the
  MAD floor, `block_spread` 0. The classifier was right.
- **117 genuine lights.** Gain 252, `Barnard142`, level 304-613 against that same pedestal of 77.
- **150 genuine lights.** Gain 50, level ≥ 85 against a pedestal of 65; whole-frame star
  clumping 0.86-0.96.
- **141 blanks.** Gain 50, level ≤ 75, spread at the MAD floor, no clumped bright pixels at full
  frame. Lights by intent that caught neither sky nor stars. `dark` is honest about the pixels,
  but at 4-10 counts above the gain-50 pedestal they are not usable as darks either — a third
  category the index has no word for.
- 76 more at level 75-85, mixed, whole-frame clumping averaging 0.30.

**The prior text was wrong about its own numbers**, and the correction matters more than the
count. It claimed all 317 gain-252 frames "sit exactly on the pedestal"; only 200 do, and the
other 117 are five times above it. It warned that darks "may be contaminated by up to 317" when
the 200 are the soundest darks in the group and the contamination is 141 frames at the *other*
gain. Reading the level column would have shown this at any point. The lesson is that a
disagreement between two labels is not a finding — the pixels are the finding, and nobody had
looked at them.

**The cause is a self-referential threshold.** `bright_pixels` is called at `med + 5·sigma` with
sigma being that frame's own MAD. Sky raises the MAD, which raises the star threshold, which
empties the tail; `tail_frac` goes to zero, `clump_frac` divides by nothing, and `classify` falls
through to its terminal `return "dark"`. **The brighter the sky, the more star-blind the test
becomes** — the failure lands hardest on the frames with the most signal, which is why the worst
cases name real targets. Re-measured with the threshold pinned to the dark MAD floor, whole-frame
clumping across the gain-50 level bins runs 0.00 → 0.02 → 0.30 → 0.86 → 0.84 → 0.96, and the
transition sits where the sky lifts off the pedestal.

**Not fixed here, deliberately.** The repair is a threshold that does not scale with the frame's
own sky, and that is physics in `stats.py` plus a rebuild of `results/frame_index.csv`. Both are
a build step, agreed before written. Until then the selection warning stands, corrected:
`measured_type == "light"` is short by 267 real lights and up to 76 more, and
`measured_type == "dark"` is contaminated by 141 blanks and not by the 200 `FOV` darks.

**Rejected:** classifying on `level` above a per-gain pedestal. It reads as the obvious fix and it
is unavailable — the pedestal is a measured constant this project has not measured yet (it is the
offset sweep, build step 3), and hard-coding 65 and 77 from the index would put an unprovenanced
constant inside the classifier that produced the index. **Left open:** whether the 141 blanks earn
a fourth measured type. They are neither light nor dark in any usable sense, and calling them
`dark` is what would put them in a master.

### D49. `LEGACY` loses its `Source` field, and CLAUDE.md stops arguing from the dead projects
*2026-08-28.*

`astro/` and `learn_astro/` have been deleted from disk. Three consequences, taken deliberately.

**`Source` is dropped from the `LEGACY` schema — five fields become four.** Its stated meaning
was "which repo and file, so it can be re-read", and there is nothing left to read. A field that
names an unreachable file is not provenance, it is decoration, and 32 entries carried one.
`tests/test_record.py` enforces the four-field schema and records why the fifth went. Four
fragments were folded into their claims first, because they were content wearing a provenance
label: the patch page's screen wake lock; the conflicting short `-r=` CLI form; the warning that
the PixInsight noise-estimator numbers cannot be reproduced because their frames are gone; and
one dead `How to check` that told a reader to run a script that no longer exists.

The header now says plainly that no claim can be re-read at its origin. **That is the real
change.** `LEGACY` was written assuming an entry that looked wrong could be checked against its
source; with that closed, the cost of a bad transcription goes from "go look" to "reshoot", and
a file whose whole job is to be believed provisionally has to say so at the top.

**`CLAUDE.md` stops justifying its rules by the retired projects.** Scope discipline and the
recording rules were each argued from "the previous two attempts died of it". A rule that leans
on a story about dead code is a rule a reader can discount once the code is gone; both now assert
the principle directly. The retired attempts survive in this file, which is where history
belongs.

**The archive is described once, and the description shrank.** `Z:` had been spread across a
frame-type rule, a "two data sources" rule, a reshoot rule, a freeze rule and an `Environment`
entry. All of it is now nested under the two-sources rule, in the order source-then-properties,
with the archive second — because *no published constant comes from it*, a sentence that was
nowhere and is the thing that makes the rest safe to condense. Nesting the frame-type rule under
the corpus it governs also removed the scope caveat added earlier the same day: the nesting says
it. `Environment` lost the duplicate archive entry, the ASI SDK path, and a free-space figure
that would have gone stale.

**Rejected:** keeping `Source` in a compressed form that preserved the date and the kind of note
(`gotchas` versus `measurements`). It is defensible — the date says how stale a claim is — but it
keeps a field alive for a fraction of its purpose, and `LEGACY` is a queue that exists to be
emptied, not a bibliography.

### D50. The classifier reads one number, and `light` becomes the fallback
*2026-08-28.*

**The rule.** A frame's type is decided by how far it sits above the pedestal for its gain.
Exposure settles bias before a pixel is read; a frame three orders of magnitude above the
pedestal is a panel at seconds and sky at minutes; what remains is `dark` if it sits on its
pedestal and `light` if it does not. `classify` reads exactly one feature, `level`, plus two
trusted inputs — the exposure time and the pedestal.

**Why the old rule failed, and it was not a tuning error.** D48 traced it: `bright_pixels` was
called at `med + 5·sigma` with sigma being the frame's own MAD, so sky raised the MAD, which
raised the star threshold, which emptied the tail. The brighter the sky, the more star-blind the
test became — the failure landed hardest on the frames with the most signal. But the deeper
problem was that no repair to a star test could have worked: **141 of the misclassified frames
have no stars in them at all.** Denis opened them; they are lights shot through trees and cloud,
on four nights, in five contiguous runs, each one a session where the sky went away and came
back. A discriminator that requires stars cannot type a frame that has none.

**The evidence.** Against a hand-established truth for all 15,090 readable frames, `level` minus
the pedestal separates with **no overlap**: 2,177 darks reach at most pedestal + 1.00 counts,
10,465 lights start at pedestal + 1.75, flats start at + 983. `DARK_MAX_ABOVE_PEDESTAL = 1.5`
sits in the gap. Zero disagreements. 484 frames move from `dark` to `light`; the 200 `FOV` darks
D48 identified stay `dark`.

**`light` is the fallback, and that is the safety property.** The old classifier fell through to
`return "dark"`, so every failure of the star test drained into the one bucket where
contamination does real damage — a light in a dark master is subtracted from every science frame.
A dark wrongly called light is thrown out by registration. Inverting the default makes the
classifier fail toward the harmless direction.

**The pedestal is a parameter, not a constant, and this is what unblocked the rule.** D48
rejected classifying on level because the pedestal is unmeasured (the offset sweep is build
step 3) and hard-coding 65 and 77 from the index would put an unprovenanced constant inside the
code that produced it. Both objections dissolve when the pedestal is *passed in*: `01` measures
it from bias frames, which are selected by **exposure time alone** — a trusted capture setting,
so no pixel argument is made and there is no circularity — and hands it to `classify`. It is
exact: 65.000 over 320 gain-50 bias frames, 77.000 over 200 at gain 252, standard deviation zero
in both. A gain with no bias frames behind it returns `unknown` rather than a guess, and the same
three thresholds hold at gains this archive does not contain. The header cannot supply it:
`OFFSET` is 15 across the whole archive at both gains.

**Domain of validity, stated in the docstring.** The dark branch holds only while dark current
sits below the quantiser floor. On this rig it does — 480 s darks sit on the pedestal to the
digit, identical to 3 s darks, at −20 and −10 °C, which is strong confirmation of **L14** (not
consumed here; its exit is the `D(T)` measurement). Warm the sensor far enough and darks climb
into the gap, and this function would need a per-exposure allowance.

**What the index lost.** `tail_frac`, `clump_frac`, `clump_h`, `clump_v` — the bright-pixel
family, which existed only to feed the retired test. `spatial.bright_pixels` and `TAIL_K` went
with them rather than sit uncalled, and `CLAUDE.md` no longer lists bright-pixel connectivity as
`spatial.py`'s remit; `spatial.py` is now `split` alone. Also dropped: `sig_r`, `sig_g1`,
`sig_g2`, `sig_b`. Per-plane spreads are still *computed* — D4 governs how a statistic is
computed, not how many columns it becomes — but only their mean is stored, as `sigma`, because
across 2,497 zero-light frames the four planes are identical to the digit in every one.

**What the index kept, and why each earned it.** `med_*`: the index's only colour, `level` is
exactly their mean, and 60 zero-light frames show plane disagreement — a light leak, findable
with a `sort_values`. `block_spread`: 111 zero-light frames carry structure they should not,
and 51 of those are invisible to `med_*`, so the two are not redundant. `sigma`: of 2,497
zero-light frames exactly one has left the MAD floor —
`dark/tests/480/Dark_480.0s_Bin1_20250908-230957_0001.fit`, at gain 252, which is *also* the
frame with the most structure and colour. One column, one catch, and the catch is real. `sigma`
is also what makes the classifier's domain-of-validity assumption auditable from the index.

**Rejected: chromaticity as the discriminator.** Darks are achromatic by construction — dark
current does not know which filter sits above the pixel — so `max(med_*) − min(med_*)` detects
transmitted light without mentioning stars *or* the pedestal. It works, and it is worse: 22 of
the 141 collide with 20 darks at a plane-spread of exactly 1.0 count, and no second feature
separates them. Level above the pedestal has no overlap at all. Kept as a *quality* query, which
is what the `med_*` columns are now for.

**Rejected: a fourth measured type for the 141.** D48 left it open. Denis opened the frames and
settled it: they are lights with an obstruction in frame, and `light` is what the classifier
should say. `measured_type` answers "how much light arrived", not "is this frame usable" — the
quality columns answer that, and conflating the two is what a fourth type would have done.

**Consequence for the record.** `results/frame_index.csv` must be deleted and `01` re-run; the
incremental rule keys on file identity, not on code identity, so a refresh would skip every row
over a stale schema.

---

## 2026-08-28 — Mission review

### D51. `MISSION.md`'s model section keeps the statement and sheds the derivation

**The problem.** `## The model` had grown to ~80 lines and was doing three jobs at once: stating
the SNR model, *deriving* consequences from it, and *arguing* for a decision already recorded in
the definition of done. Only the first is mission-level. Worse, the section read as settled —
same rhetorical register as `## The criterion`, which is a commitment that no measurement can
overturn — while containing claims that the PTC and gain sweeps can falsify outright.

**What stays in `MISSION.md`.** The equation, `η_comb`'s status as measured, the `R²/t` and
`t_dead` sentence, the star-colour inequality, and the per-plane point that the exposure floor
and the clipping ceiling bind on different CFA planes. Plus a new `### What the model assumes` —
four bullets, each naming the assumption and the sweep that settles it. That list is deliberately
*in* the canonical document and self-contained: an assumption a bench session must check is a
live thing, and D13's rule that nothing required lives behind a citation applies to it. The
argument for each assumption is here; the fact of it is there.

**What moved here: the sky-limited derivation.** MISSION carried the standard form as a
reassurance that this model reproduces the textbook rule:

```
SNR(T, t) / SNR(T, t→∞) = sqrt((F_obj + F_sky + D) / (F_obj + F_sky + D + R²/t))
                        = sqrt(m / (m+1))    when sky dominates, m = F_sky·t / R²
```

with the familiar anchors 3·R² → 87%, 10·R² → 95%. It is a *special case* of the model, obtained
by dropping `F_obj` and `D` from the denominator — never an input to it, and nothing consumes it.
It belongs in the model notebook where it can be plotted against our own denominator, not in the
spec. Its one load-bearing job — distinguishing this derived quantity from `η_comb`, which is
measured — survives as the word "measured" on `η_comb` in MISSION and in the constants table.

**What moved here: the three exceptions to gain cancellation.** MISSION listed where the
`R²/t = F_sky/m` substitution is blocked and gain therefore becomes a live axis:

1. `t` capped, by the mount or by cloud and gust loss — lower `R` is then not paid for by a
   longer sub, and it is worth real SNR;
2. the **HCG discontinuity**, where `R` drops without the full well shrinking in proportion, so
   the usual read-noise-for-well trade does not apply across it;
3. the star-colour constraint, which binds on full well and therefore on gain directly.

This is rationale for a decision already made — D2's ranking test requires a pair straddling HCG,
and (2) is why. Rationale is what this file is for. MISSION now states the requirement and the
cancellation that motivates it; the enumeration lives here.

**Rejected: moving the assumptions here too.** Denis asked for details *and* assumptions to move.
The details did. The assumptions did not, because this file is cited from nowhere and is opened
to find out *why* a rule is, never *what* it is. An assumption list that only exists in the
archive is invisible on the morning of the PTC sweep, which is the one morning it matters. Split
instead: fact in MISSION, argument here.

**Rejected: a fifth Markdown file for the provisional.** The document set distinguishes canonical,
archive and Denis's, with no slot for "true today, under test". A subsection with an honest
heading is cheaper than a file, and `LEGACY.md` — the only existing queue-that-empties — is
scoped to claims inherited from the retired attempts, which these are not.

**Consequence.** `MISSION.md` goes 148 → 135 lines; the model section proper goes ~80 → ~45, and
the 20 lines it gained back are the assumption list, which is new. No code, no constants and no
`results/` artifact is affected — nothing in the package had consumed the derivation.

---

## 2026-08-29 — Harvest of session 01's LEGACY entries

**Eleven entries leave the queue: L01–L08, L13, L26, L27.** Each had its consuming build step run
and its claim land somewhere durable, which is the whole condition for deletion. `LEGACY.md` goes
32 entries → 21. Numbers are never reused, so every citation already written keeps pointing at a
claim that can still be traced through this entry.

| entry | where it landed |
|---|---|
| L01 white balance on RAW16 | `CLAUDE.md` non-negotiable rule (new, below), `asi.neutralise_white_balance`, `stats.value_step`, `bench-setup.md` §2, gate 1 of `01-bias-sweep.md` |
| L02 SDK vs driver, ASIAIR holds the camera | `bench-setup.md` §1, and the two-cause message in `asi.open_camera` |
| L03 the three cooler lies | `asi.py` (`CoolPowerPerc`, `temperature` returning −1, the power-cycle rule), `bench-setup.md` |
| L04 cooling settles, and rings | `asi.cool_to` with its settle window, `bench-setup.md` |
| L05 gain 0–600, ROI must be even | `asi.py` validated range and the `set_roi` guard, with tests |
| L06 iPad as light source, three iOS settings | `bench-setup.md` §3 |
| L07 grey level exhausted below ~25% | `bench-setup.md` |
| L08 diffusers are not independent filters | `bench-setup.md`, as "measure, never extrapolate" |
| L13 clipping is a fraction | `results/bias_constants.json` — `offset_min_safe`, `offset_zero_clipping`, `project_offset` |
| L26 HCG threshold is 200 | `results/bias_constants.json` — `hcg_threshold_gain`, reproduced |
| L27 the pedestal has two branches | `results/bias_constants.json` — `pedestal_fit`, `pedestal_per_offset_unit` |

**L13's destination moved, deliberately.** The entry said `stats.py`, "as the saturation/clipping
test, with the threshold recorded". It landed in `results/` instead. The reason is that the thing
worth keeping turned out not to be a function: `zero_frac` is one line of arithmetic, and the
*judgement* — 0.1% clipped **and** at least 15 R of headroom above the floor — is a pair of
measured numbers with a bracketing argument behind them, which is a constant with provenance and
not a library predicate. Putting it in `stats.py` would have hard-coded a threshold the sweep had
just finished measuring.

**L31 is trimmed rather than deleted.** Its dark arm ran as session 01's drift block and came back
flat (−0.00133 ± 0.254 counts/min), so the camera is cleared; the backlight hypothesis needs arms
that need the light source. The entry now says so, and `bench-setup.md` item 0 survives on the
grounds it was written on.

**Rejected: deleting L10 as well.** Session 01 *used* its method — `R` from bias pairs, and
`read_noise_at_hcg` is the result — but the entry's `Consumed by` is the PTC ladder design, and
the second half of the claim (log-space the ladder, keep the fitted intercept as a cross-check)
has nothing to check it against until the PTC runs. Half a claim is not a harvest.

**One new rule in `CLAUDE.md`, which is L01's stated destination.** The white balance is stated as
a non-negotiable, with the pixel-level test rather than the control read-back, because "the
control took" is exactly the evidence that failed before. `CLAUDE.md`'s own instruction on reading
`LEGACY` used L01 as its worked example; it now uses L14, which is live and is the next session's.

---

## 2026-08-29 — The explainer pair, and notebooks `00` and `04`

**Denis's rule, adopted:** a measuring notebook is followed by an explaining one. The measuring
notebook talks to the camera and writes `results/`, and is written for someone checking it. The
explainer reads those published files back and is written for someone deciding what to do next.
It measures nothing, writes nothing, and if it disagrees with `results/` then `results/` is right
and the explainer is the bug. `CLAUDE.md` now states this under *How work is recorded*.

**Both were built rather than one.** Denis offered them as alternatives — an explainer per
session, *or* a single `00` bringing him up to speed on the statistics. They are not
alternatives: with an explainer per session, a shared `00` is what stops each one re-teaching
sigma, quadrature and standard error from scratch. `00` was written first so `04` could cite it.

- **`00_statistics`** — twelve ideas, in the order the work needs them, every one demonstrated on
  session 01's own frames. It requires `data/session01/frames/` and has **no simulated fallback**:
  fabricated pixels in a repository this careful about provenance is a habit bought cheaply.
- **`04_sweep_read`** — session 01 explained, in nine sections. `04_dark_bound` becomes
  **`05_dark_bound`**; nothing else referenced the old number.

**Three claims died on contact with the executed output**, which is the argument for executing an
explainer rather than reasoning about it:

1. **`R_mad` is not a robustness diagnostic at low gain — it is pinned to the quantisation grid.**
   `bias_sweep.csv` carries *exactly* 1.048356 at gains 0 through 100 and at 200, because
   `median(|d|)` on quantised data lands on the integer 1 every time, and
   1.4826 / sqrt(2) = 1.0484. The ratio `R_sd / R_mad` therefore runs 0.63 at gain 0 (MAD
   over-states) to 1.36 at gain 100 (MAD under-states) for reasons that have nothing to do with
   outliers. Above ~190 it means what the textbook says it means. `00` section 6 now says so.
2. **The branch-split residuals must be read as percentages.** In absolute counts the per-branch
   fit looks *worse* at its extreme — 16 counts against the single fit's 13 — because the
   pedestal itself spans 63 to 1035 and the largest residual lands where the pedestal is largest.
   As a fraction of the value being predicted, which is how a subtraction error actually
   propagates, it is 14.5% against 0.8% and 2.4%. The wrong denominator reverses the conclusion.
3. **Excluding gain 600 from the offset criterion does not prevent a contradiction, it prevents a
   wrong answer.** With gain 600 left in, offsets 45 and 50 still pass, so the criterion would
   have returned **45** — a number set by where telegraph pixels clear an arbitrary headroom line,
   wearing the label of an answer about clipping. That is worse than an obvious failure.

**Found, not fixed: `pedestal_drift_rate`'s `uncertainty` field is the wrong uncertainty.** It
carries 0.254, the scatter of the points about the fitted line. The uncertainty on the published
*slope* is 0.00277 counts/min — about ninety times smaller, because 450 points over 15 minutes
pin a line far better than any single point is known. The conclusion is unchanged and stronger:
slope over its own error is −0.48, under half an error bar, so the honest statement is a bound of
|rate| < 0.0055 counts/min. The published field is conservative rather than wrong, but it answers
a different question from the one an `uncertainty` field is asked. Left for Denis to decide, since
changing it means re-running `03` and reissuing a constant.

## 2026-08-30 — `00` is rebuilt to a slow build-up, and section 0 becomes physics

Denis asked why read noise "cannot be averaged away", and the answer that satisfied him was
longer and slower than the notebook that was supposed to have already explained it. `00` was
written dense, for a reader who mostly knows this material and wants it pinned down. That is the
wrong reader: the notebook exists so a later session does not have to re-derive the vocabulary,
and a dense reference does not teach the thing it is being cited for.

**The rebuild rule is one sentence: every term is defined before it is used, and no section
leans on one that has not happened yet.** Nothing else about the notebook's purpose changed — it
still measures nothing, writes nothing, and introduces no threshold.

**Three choices, all Denis's, all deliberate:**

- **Section 0 is physics, and that widens the notebook's stated purpose.** The old header claimed
  "nothing here is specific to astronomy", which was already a slight fiction — every example is
  a bias frame from this camera. The chain from photodiode to FITS value now opens the notebook,
  because *where* an effect enters it is what makes the statistics that follow reasons rather
  than rules. `CLAUDE.md`'s purpose row is amended to say so, and to scope it: section 0 is the
  section that says what the gain multiplies and what it does not. It is not a sensor
  engineering text and must not grow into one.
- **Renumber freely, and fix the citations.** Variances-add moves from 4 to 3, because section 2
  was forward-referencing it — the exact defect the rebuild exists to remove. Two directions of
  spread moves from 3 to 4. Sections 5 to 12 keep their numbers, so `04`'s five citations of `00`
  needed two repointed, not five.
- **Delivered in passes, reviewable between them.** Pass 1 is the header, section 0 and sections
  1 to 4.

**The state this leaves, and it is not an accident.** Sections 5 to 12 are still in the old dense
voice, kept verbatim apart from one cross-reference the swap invalidated. **A future session
should not "fix" that inconsistency by compressing sections 0 to 4 to match** — the arrow points
the other way. Pass 2 rebuilds 5 to 12 in the pass 1 voice, and it is gated on Denis reading
sections 0 to 4 and giving a verdict on the pace, because that verdict governs eight sections and
is cheaper to get wrong at four. Sections 6 and 10 are the ones judged to need the most
expansion: both currently state a conclusion before the reader has the machinery to see it
coming.

**One finding came out of writing section 0, and it is a reading of published data, not a new
constant.** The pedestal is two things added at two different points in the chain. Fitting
`pedestal` against `offset` separately at each gain in `bias_sweep.csv` gives a slope of
**4.000 ADC counts per offset unit, unmoved in the fourth decimal across amplifications spanning
1x to 1000x**, while the fitted intercept climbs from 2.7 counts to 978. Since the gain stage
multiplies everything upstream of it and nothing downstream, the `Offset` control is applied
after the amplifier and the intercept is the analogue baseline that the gain does amplify.
`R_at_offset` is flat across offsets at every gain, so the addition carries no noise of its own —
which is what integer arithmetic looks like and what an analogue injection would not.

This does **not** license 4.000 as a constant. Nothing was written to `results/`, it carries no
provenance block, and it is a straight-line fit through eleven points that `03` already
published. What it licenses is section 11's model, `pedestal = A + B * amplification`, which now
has a measured reason for its shape instead of an assumed one. It also cannot separate "an
integer added after the ADC" from "a noiseless analogue offset at the ADC's own reference" —
both are downstream of the gain, which is all any later section needs.

## 2026-08-30 — `CLAUDE.md` sheds operational state, and the numbers that proved its rules land here

Adding a mid-rebuild note about notebook `00` to `CLAUDE.md`'s notebook table made a problem
visible that predated it: the canonical file had been accumulating things that change. Denis
asked for it stripped back to what is stable and canonical, and asked first whether `DECISIONS.md`
should join the boot sequence instead.

**It should not, and the reason is what the file is for.** `DECISIONS.md` is append-only and a
reversal is a new entry, so it deliberately holds *both sides* of every reversed decision with
nothing inside an entry marking it superseded. Booting it means loading retracted claims with no
marker saying which are live. It is also 1,238 lines against `CLAUDE.md`'s 242 and grows every
session, so the boot cost would scale with project age rather than staying flat. And it would
corrode the promise that makes `CLAUDE.md` worth trusting — *nothing you are required to follow
lives behind a citation* — because once the archive is read on boot, rules start migrating into
it. The archive stays out of the boot sequence.

**The test that decided each line, and the one to apply next time:**

> A line belongs in `CLAUDE.md` if a session must **follow** it. If a session only needs to
> **know** it, it belongs with the thing it describes. If it only **proves** a rule, it belongs
> here or in `results/`.

**What left `CLAUDE.md`, and where it went:**

- **The notebook purposes table.** All five notebooks already state their purpose in their own
  opening cell — the rule requires it. The table was a second copy of five things, and it had
  already drifted: it said "twelve ideas" while `00` said thirteen. The rule stays and now says
  the purpose lives in the notebook's opening cell and is copied nowhere else.
- **"How a frame's type is decided".** `stats.classify`'s docstring already carries the same
  argument in more detail, with the evidence. Deciding a frame's type is physics, and physics
  lives with the code. One line under the archive rule points at it.
- **The mid-rebuild note about `00`.** Moved into `00`'s own header cell, where it is visible to
  exactly the session that needs it and cannot drift from the thing it describes. A separate
  `STATE.md` in the `LEGACY.md` mould was considered and rejected as a mechanism built for n=1;
  if a second and third case appear, that is the signal to build it.
- **Package versions** (numpy 2.5.2, astropy 8.0.1, scipy 1.18.1, photutils 3.0.0, jupyterlab
  4.6.3, zwoasi 0.2.0, ZWO SDK v1.41.0.0). `requirements.txt` is now the only place they are
  written down. The disk-budget rule in the same section is canonical and stays.
- **Proof-numbers inside rules.** `mult16_frac` is 1.000000 at min, mean and max across all
  15,090 readable frames; the archive holds 15,102 frames; 141 of its lights were shot through
  trees and cloud. Each proved a rule rather than letting anyone follow one, and each tracks
  `results/frame_index.csv`, which is rebuilt. They are recorded here and the rules now point at
  the index instead of quoting it.

**One number was deliberately kept**, against the same test: *"read noise came out ~17% high at
every gain in a retired attempt until this was found"*, in the white-balance rule. It fails the
letter of the test and passes its purpose. Every number removed above tracks an artifact that
gets rebuilt and can therefore go stale; this one is the frozen outcome of a project that no
longer exists, so it cannot drift — and it is the consequence that makes gate 1 read as
non-negotiable rather than fussy. **Stale-risk, not word count, is what the strip was for.**

**Raised separately, then checked and resolved: *"the gain-252 pedestal is 77"* leaves the units
rule.** It was raised on the suspicion that it was stale, and that suspicion was wrong on both
counts. **The number is right**: session 01's own sweep gives gain 252 at offset 15 as 77.169 ADC
counts — the per-offset fit at that gain has slope exactly 4.0000 and intercept 17.169, and the
value is bracketed by measured rows at offsets 10 and 20. **And the gain is the right gain.** Two
different 252s were conflated: 252 is wrong as an *HCG threshold*, which is the L26 belief that
died and was replaced by 200, but 252 is the archive's dominant working gain — the 1,701 NGC 7000
frames were shot at it — and so it is the gain a classifier most often needs a pedestal for.

It goes anyway, for the reason the rest of this entry is about rather than for being wrong.
`results/bias_constants.json` publishes `pedestal_fit` and `pedestal_per_offset_unit`, so the
value is derivable from `results/` *with* provenance. A bare 77 in `CLAUDE.md` was a second,
uncredentialed copy of a published constant — the same pattern as the notebook table, which had
already drifted. The rule keeps full scale 4095, which is the anchor the convention actually
needs, and now says pedestals are published in `results/` and not quoted here.

**A real data gap surfaced while checking, and it is left open.** `bias_sweep.csv` has gain 252
at offsets 0, 5, 10, 20, 25, ... 50 and **no offset-15 row**, with `R_sd` and `n_pairs` empty at
that gain throughout. The seven other offset-sweep gains all have an offset-15 row because they
are also in the 77-gain grid, which runs at offset 15; 252 is not in that grid — it steps by 10
through 250 and 260 — so its offset-15 cell had nothing to merge with. Nothing published depends
on it, and `00` section 0's table quietly shows seven gains rather than eight for this reason.
Worth a row when `03` is next re-run, not worth a re-run of its own.

Net: 242 lines to 226. The length saving is modest and was never the point — every item removed
was one of the few things in the file that changes.

### D52. Gain above 450 leaves the project
Four things happened, in order. The decision is the fourth, and it is only defensible because of
the three before it.

**1. The camera turned out to run to 600, past where anyone publishes.** The retired project
assumed the gain control stopped at 400. It does not: the SDK's own range says **0–600**, and that
is where L05 came from. ZWO's published charts stop at **450**. So the moment the range was read
off the hardware rather than assumed, the top third of it had no vendor curve to be checked
against — which was a reason to *measure* it, not a reason to avoid it. Session 01 measured it:
the coarse block walks 0 to 600 in steps of 10.

**2. It measured it, and 450–600 does not behave like the rest of the range.** Four findings, all
in `04_sweep_read`, none fatal alone:

- **Gain 600 has pixels reading zero at *every* offset in the arm** — including offsets where the
  pedestal sits over a thousand counts clear of the floor and clipping is arithmetically
  impossible. Left in the offset criterion it produces no contradiction, which would at least be
  obvious. It quietly drags `offset_min_safe` from **10 to 45**: a threshold answering a question
  about telegraph pixels while wearing the label of an answer about clipping. It had to be
  excluded by hand, and the exclusion needed the pixels themselves to justify it.
- **The fixed-pattern ratio breaks its own flat line there.** 1.011 ± 0.007 across 77 gains, and
  **1.02 at gain 600** — the same telegraph pixels turning up in the spatial spread.
- **The pedestal fit is an order of magnitude worse on the branch that contains them.** Worst
  residual **0.62 counts on LCG, 16.17 on HCG**, and HCG is the branch where the exponential term
  reaches 965 counts.
- **The vendor comparison degrades exactly where the vendor curve ends.** The ratio to ZWO's
  read-noise prediction holds 0.94–1.05 from gain 0 to 300, then drifts to 0.85 at 350 and 1.27 at
  450.

Together they are a pattern rather than four separate curiosities: **every analysis in session 01
needed an exception carved for the top of the gain range.** An exception is a term in the model
that exists to describe a setting nobody uses, and it is paid for at every future use site.

**3. And the bench is dramatically easier below 450.** The attenuation scout measured 839,000
counts/s at gain 100 on a bare screen — `t_sat(gain 0)` of 15.2 ms. Gain 600 is 1000× gain 0, so
the faintest ladder rung (0.3% of `t_sat`) lands at **0.035 µs**, three orders of magnitude under
the camera's 32 µs floor; clearing it needs **~4000×** of attenuation, which paper and grey level
cannot deliver. Gain 450 is 178×, and the same rung needs **125×** to clear the floor or ~790× for
comfortable margin. Capping the range turns an infeasible light source into a reachable one and
the session into about five minutes of shutter-open time.

**4. So gain above 450 is out of scope, because there is no practical use to pay for the
trouble.** Session 01's own `pedestal_fit` puts the pedestal at **1025 of 4095 counts** at gain
600: a quarter of the scale gone before a photon arrives, leaving 3070 of headroom and, at ZWO's
predicted `g₀ = 9.4`, about **29 e⁻ of full well**. L25's retired-project table — measured
independently, years earlier, on the same sensor model — says **26 e⁻ and 4.92 stops** of dynamic
range there, against 12.51 stops at gain 0. Two sources with nothing in common agree that gain 600
cannot hold a sky background. Nobody was ever going to shoot with it.

**450 is kept as a comparison point and not as a usable one.** Its own well is only ~204 e⁻ and it
would fail the practical test on its merits. It stays because it is the vendor chart's last point,
and dropping it would leave the top third of the gain law with no external check at all.

**What this is not.** It is a scope decision, not a finding about the sensor. The claim that gain
600 is useless rests on a *prediction* — ZWO's `g₀` carried up by the gain law — together with
session 01's measured telegraph noise. Nothing in this project will measure it now, and the record
must not later read as though something did.

**Measurements already taken above 450 stay.** Session 01's rows above the ceiling remain in
`results/bias_sweep.csv` exactly as measured, and `04_sweep_read`'s account of the gain-600
exclusion stays with them: it is the evidence for this entry. Descoping decides what we
characterise from here; it is never a licence to delete data that cost a night.

**Rejected:** teaching `asi.py` to refuse gains above 450. The camera's control runs to 600 and the
library reads its range from the SDK (L05). A library that lies about what the hardware does in
order to enforce a project policy is a library that cannot be trusted about anything else.

### D53. `bench-setup.md` becomes `light-source.md`, and loses five of its eight items
D40 opened `protocols/` with an eight-item bench pre-flight because nothing else existed to hold
those actions. Since then the library grew guards and the numbered protocols grew gates, and the
file was quietly hollowed out — which is how a reader came to open it and ask what it was for.

**Five items left because code now refuses rather than reminds.** `asi.open_camera` raises naming
both the ASIAIR and the missing Windows driver (item 1); `neutralise_white_balance` runs on every
open and gate 1 of each protocol checks the pixels (item 2); `asi.cool_to` holds its settle window
and carries the power-cycle rule (item 4); `asi.set_roi` rejects an odd ROI before the Bayer phase
can shift (item 5). **A checklist item whose failure mode is already an exception is a checklist
item nobody needs to read.** Item 7's shrink-the-ROI-for-linearity rule left too, but for a
different reason: L09 and L12 are still queued in `LEGACY`, so the claim already has a home and a
consuming session.

**Worse than redundant, it was contradictory in shape.** `01-bias-sweep.md` said "run items 1, 2,
4, 5" and then stated gates that restate items 2 and 4 in full. Two documents describing the same
action is the duplication D13 exists to prevent, and it had grown inside the folder D13 created.

**What survives is what no code can check**: the ten-minute panel warm-up, the three iOS settings,
and the attenuation measurement. All three are light-source items, so the file is named for that
and cap-on sessions do not run it at all. It is deliberately *not* folded into `02-ptc.md`: the
linearity sweep that MISSION needs for `ceiling(gain)` uses the same panel, the same warm-up and
the same settings, and would otherwise copy them back out.

**Two dangling citations were cleaned up on the way.** L06, L07 and L08 were harvested in D51 with
`bench-setup.md` named as their destination, but the file kept citing them — pointers to entries
that no longer exist. Their content is stated in full in the new file and the citations are gone,
which is what harvesting was supposed to leave behind.

**Rejected:** deleting the pre-flight entirely and folding its two human-only items into
`02-ptc.md`. It reads well today, with one document open at the bench, and costs a silent
duplication the moment the linearity protocol is written.

---

## 2026-08-31 — Harvest of session 02's LEGACY entries

### D54. Five and a half entries leave the queue: L10, L11, L25, L29, L30, and L32's PRNU half
Build step 3 has run, so the entries whose `Consumed by` named it are due. Each has a verdict
published with provenance in `results/ptc_constants.json`, which is the condition for deletion.
`LEGACY.md` goes 21 entries → 16.

| entry | verdict | where it landed |
|---|---|---|
| L10 read noise from a bias pair, not the intercept | used, not merely believed | `protocols/02-ptc.md` — the geometric ladder (×1.679, 0.3–90%) and the one-parameter fit; the free-intercept fit retained as `R_fit` and `g_free` in `results/ptc_gain.csv`; the argument in `00_statistics` and `06_ptc_read` §3 |
| L11 two-point photon transfer on ordinary frames | agreed: **+1.31%** at gain 50, **−0.33%** at gain 252 | `ptc_constants.json` → `archive_cross_check` |
| L25 the headline sensor constants | `g₀` **9.3967** against a predicted 9.382, inside the 9.38–9.46 band named in advance; six of seven shared gains inside 0.7% | `ptc_constants.json` → `g_at_gain0`, `system_gain`, `vendor_prediction` |
| L29 the 0.1 dB gain law, unity gain ~194 | shape reproduced, precision refuted: slope **−0.005102** (1.020× the law), unity gain **192.6**, residual **1.34%** against a 1% test | `ptc_constants.json` → `gain_law` |
| L30 two of ZWO's panels are measured, two derived | confirmed: **no step in `g`** at the HCG threshold, −0.88% against 1.34% fit scatter | `ptc_constants.json` → `hcg_step_in_gain`; `06_ptc_read` §7, where well and DR are computed as arithmetic and labelled as such |
| L32's PRNU half | refuted: **1.02% ± 0.45%** against a claimed 0.61% | `ptc_constants.json` → `prnu`, `fpn_term_present` |

**L25's table is carried here in full, because a citation outlives the entry.** `CLAUDE.md`'s
gain-domain rule quotes its 4.92 stops at gain 600, and D52 quotes its 26 e⁻; both must still
resolve. Per **real** (12-bit) ADU, from the retired 61-gain sweep:

| gain | e⁻/ADU | read noise (e⁻) | full well (e⁻) | DR (stops) |
|---:|---:|---:|---:|---:|
| 0 | 9.382 | 6.18 | 36 057 | 12.51 |
| 50 | 5.425 | 4.95 | 20 837 | 12.04 |
| 100 | 2.994 | 4.22 | 11 492 | 11.41 |
| 190 | 1.051 | 3.39 | 4 017 | 10.21 |
| 200 | 0.927 | 1.13 | 3 558 | 11.62 |
| 250 | 0.513 | 1.03 | 1 964 | 10.89 |
| 300 | 0.284 | 0.97 | 1 083 | 10.12 |
| 600 | 0.009 | 0.85 | 26 | 4.92 |

**Its read-noise column got a verdict too, and it splits at the cliff.** `R_e` in `ptc_gain.csv`
is session 01's `R` in counts carried by this session's `g`, so the comparison is a composite of
two sessions against one: **+0.4%, −0.2%, +0.9%, +1.7%** at gains 0, 50, 100, 190, and then
**−12.2%, −13.9%, −17.3%** at 200, 250, 300. Below the HCG threshold the two rigs agree to under
2%; above it this camera reads materially quieter than theirs. Two readings are available — a
genuinely better part, or a threshold that lands differently — and nothing here separates them.
The measured value is ours and stands on session 01's bias pairs; L25's is recorded above as the
prediction it is.

**Its full-well and DR columns were not reproduced, and were never going to be.** Both are
arithmetic on `g` and the pedestal — L30's point, now confirmed — so reproducing them tests the
multiplication and not the sensor. The measurement that would make a well figure real is L28's
1%-departure point, and L28 stays in the queue with a note saying so.

**L29 leaves even though half of it failed.** An entry's job is to be tested, not to be right,
and its verdict is published: the slope is 1.020× the 0.1 dB law rather than L29's 1.005×, and
the 1.34% residual fails the interpolation test `02-ptc.md` set in advance. What follows from
that failure — widen the gain set, densest around the two suspect points 0 and 300, before any
`g` is read off between measured gains — is *this* project's work item, recorded in
`ptc_constants.json`'s `gain_law` note and in `06_ptc_read` §11. `LEGACY` holds inherited claims;
it is not the backlog.

**L32 is split rather than deleted.** The PRNU half has a measurement and leaves; the sky rate
needs lights and stays, with a line inside the entry saying where its other half went. Same
treatment L31 got on 2026-08-29, and for the same reason — an entry that is half consumed is not
harvested, but it should not keep advertising the half that is.

**Rejected: harvesting L09 and L12 as well.** Session 02 *used* both — the full 1024×1024 ROI
rests on L09's own PTC exemption, and every rung is placed against a `t_sat` solved per plane on
L12's grounds. Relying on a claim is not checking it: nothing in this session read a bend, so the
1.34× saturating-exposure spread and the shared bend level are as unverified as they were. Both
entries now carry a note saying they were leaned on, which is the honest version of the record.

**Rejected: cleaning the citations out of `02-ptc.md` and the notebooks.** D53 removed L06–L08
from `light-source.md` because that file restated their content in full and the numbers had become
dangling pointers in a live instruction. These are the opposite case: a protocol that says
"geometric and not linear because of L10", and a notebook that prints `vs_L25`, are recording
*which prediction was tested*, and the number is the trail `LEGACY`'s preamble promises will
survive the file. They stay.

**The queue is regrouped, not just shortened.** Sections are named for the consuming step —
linearity (L09, L12, L28), the dark bound (L14), stacking (L15), PixInsight (L16–L24), open
questions (L31, L32) — because the old "Numbers to reproduce — build step 3" heading would
otherwise have been left holding one linearity entry. Fifteen of the sixteen survivors are now
one bench session away from a verdict; L32's sky rate is the exception, and needs a clear night.

## 2026-08-31 — Session 03 planning: the dark bound is a pedestal measurement

`protocols/03-dark-bound.md` was written before session 02 ran and has sat unrun since. Three
things measured in the meantime changed it, so it is amended in place — it is still a plan, and
amending a plan is not editing a record.

### D55. Session 03 shoots at gain 250, not the 252 the protocol was written for
The protocol's analysis rule 1 said "e⁻/px/s using `g(252)` when session 02 provides it". Session
02 did not provide it, and said so: `gain_law.residual_pct` is **1.344** against the 1% rule
`02-ptc.md` fixed in advance, so **`g` is not interpolable** and 252 falls between measured
points. The choice was to carry a ~1.3% conversion uncertainty or to move.

Moved. **250 is a swept point in both sessions**: `g = 0.51303 ± 0.00097` e⁻/count from
`ptc_constants.json`, pedestal 76.66 counts and `R = 1.728` counts at offset 15 from
`bias_sweep.csv`. Every number the night leans on is now measured rather than fitted, including
the two used by the pre-flight gates.

The cost is real and small. 252 was chosen partly for **commensurability with the archive**,
which was shot there — and that buys this session nothing, because no published constant comes
from the archive (`CLAUDE.md`) and nothing tonight is compared against it. The quantisation
argument that picked a high gain is untouched: 0.513 e⁻ per count at 250 against 0.497 at 252 is
not a distinction, and both are the six-fold improvement over gain 100 that L14's failure asked
for.

**Rejected: widening the gain set first so that 252 becomes readable.** That is `gain_law`'s own
work item and it is real, but it is a second PTC session standing between here and a dark bound
that does not need it. Nothing about `D` requires gain 252 specifically.

### D56. The interleave is on a 20-minute clock, because the frame count was never the limit
Working the sensitivity out before the night changed what the night is. Per plane, per 10-frame
bias block, the statistical floor on the plane mean is `R/√(N_px·N_frames)` = **1.1 × 10⁻³
counts**; propagated through `g(250)` over a 600 s lever arm that is **1.3 × 10⁻⁶ e⁻/px/s**.
L14's inherited floor is `< 0.01 e⁻/s`. **The design is four decades finer than the number it is
testing**, so no frame count in the capture table is doing any work for `D`.

What *is* the limit is the pedestal. **11.7 counts** of wander across a bracket would fake
`D = 0.01 e⁻/px/s`; **0.12 counts** would fake 10⁻⁴. That is the whole of L14's negative dark
current — a master bias four hours from its dark, and a result whose sign was set by which way
the pedestal moved in between.

So the cadence, not the frame count, is the design parameter, and it was tightened: bias after
every **4** darks in D3 and every **2** in D4, so no bracket spans more than ~20 minutes. More
bias frames buy nothing statistically. What bracketing buys is that linear drift cancels
*exactly*, leaving only curvature over the bracket span, which falls as the square of it —
halving 40 minutes to 20 quarters it. Bias frames are 32 µs plus readout, so the tightening costs
**≈30 s** of a five-hour night; it was mispriced at 15 minutes when first proposed and taken once
the arithmetic was done. Analysis rule 1 now says the bias level is **interpolated in time**
between the bracketing blocks rather than taken from the nearest one, which is what makes the
cancellation available at all.

**The bias blocks are therefore a published result, not scaffolding.** Fifteen evenly-spaced
pedestal measurements across five hours at gain 250 answer the question `pedestal_drift_rate`
answered over 15 minutes, on the span an imaging night actually occupies — and the residual
scatter of that series about its own trend *is* the published uncertainty on `D`. A session
designed to bound one constant bounds two.

### D57. A dark-stack stall now means DSNU, and it is a result rather than a disappointment
When the protocol was written, a stall in σ-versus-N was L15's warning about registration. Two
measurements since have made it sharper. Session 02 published `prnu = 1.021%` and
`fpn_term_present = true`, refuting MISSION's first assumption; session 01 published
`bias_fixed_pattern_ratio = 1.011`, i.e. essentially no fixed pattern at bias level. Fixed
pattern is identical in every frame of a dark stack and cannot average down, so the stack must
stall at exactly the dark-signal non-uniformity floor — and since the bias level carries none,
**a stall at 300 s is a DSNU measurement**. Rule 4 now requires it reported in counts before it
is reported as a loss factor, and rule 5 makes the full-frame block the same question asked
spatially, with disagreement between the two named as the interesting outcome.

### D58. `asi.capture` gets a deadline, because 600 s is a failure mode 32 µs never was
`zwoasi.Camera.capture` polls `while get_exposure_status() == WORKING` with **no bound at all**.
Sessions 01 and 02 never exposed longer than a couple of seconds, so this was survivable and
invisible. At 600 s it is neither: a stalled exposure leaves the status at WORKING forever, and
an unbounded poll reports nothing, logs nothing and never returns — a notebook still polling at
breakfast with the night gone and nothing written.

`asi._expose` replaces it with the same three SDK calls plus a deadline of `2 × exposure + 30 s`,
which stops the exposure and raises a `TimeoutError` naming it. Two smaller refusals came with
it: a non-SUCCESS status raises rather than returning bytes as pixels, and an image type that is
not RAW16 raises rather than silently losing the 12-bit value the whole project measures.

The timeout is **a deadlock detector, not a performance budget** — generous on purpose, with a
test asserting that a merely slow frame is still waited for, and the error text saying not to
widen it. `FakeCamera` grew the three exposure primitives so both paths are tested on a fake
clock rather than in real time.

**Rejected: wrapping the binding's `capture` in a watchdog thread.** It blocks synchronously, so
there is nothing to interrupt; the bound has to live inside the poll. Reimplementing the poll
costs ~30 lines and removes a dependency on image-type branching this project never uses.

### D59. The 600 s path was tested on the camera before the night used it, and it refuted two of this session's own claims
`asi._expose` (D58) had only ever run against a fake clock and a fake camera, which tests the
deadline arithmetic and says nothing about whether the SDK returns bytes in the shape assumed.
A smoke test on 2026-08-31 ran gate 1, gate 2, a cool-down, one 600 s dark on the session ROI and
one 600 s dark full frame. Frames land in a scratchpad, not in `data/session03`: these are not
protocol frames and nothing here is published.

**The path works.** 600.2 s and 600.3 s for 600 s exposures — an overhead of +0.2 and +0.3 s
including a 16.6 MB full-frame readout, against a deadline of 1230 s. Stored values stayed on the
16-grid and the headers carried gain 250 / offset 15.

**It also refuted the claim that this night's thermal load would be lighter than session 02's.**
The argument was that darks read the sensor 60× less often per hour and readout is what heats it.
Measured: duty settled at 64%, then **75% after one 600 s dark and 77% after two**, still rising
half an hour in, with the sensor at exactly −10.0 °C throughout. `SETTLE_S` is satisfied long
before the camera is in equilibrium — the sensor is cold and the body is still warming. 23%
headroom remains and the night is not threatened; the protocol now states the measurement instead
of the prediction.

**And it found the pedestal moving 1.1 counts in ten minutes, on the same pixels.** Nine times
the 0.12 counts that fakes `D = 10⁻⁴ e⁻/px/s`. The first hypothesis — that the pedestal depends
on readout mode — was tested directly by alternating ROI and full-frame bias four times over
eight seconds, and **refuted**: the mode offset is **−0.022 ± 0.004 counts**, resolved at ~5σ and
fifty times too small. So the movement is in time, and the only other quantity moving over that
half hour is the duty.

Two changes follow. **FF is bracketed** by 5-frame full-frame bias blocks either side, where it
used to sit unbracketed for 40 minutes at the end of the night; five frames beat the ROI blocks'
ten because a full frame has eight times the pixels. And **cooler duty is recorded per frame**,
with analysis rule 3 requiring the pedestal series be regressed on it. Sensor temperature was
flat at −10.0 through the entire drift and cannot see this; duty can. One USB read per frame
turns a confound into a measurement.

**This is D56 arriving as data rather than as arithmetic.** That entry argued from a sensitivity
calculation that the pedestal, not the frame count, is the error bar on `D`. Ten minutes of real
frames then produced a 1.1-count pedestal excursion and two 600 s darks whose implied dark
currents are `+5.3 × 10⁻⁴` and `−3.3 × 10⁻⁴ e⁻/px/s` — one number and its own negation. The
bracketing is not a precaution against something hypothetical.

**Rejected: treating the 1.1 counts as a result.** It is one pair of frames, and the drift and
duty hypotheses are confounded in it exactly as mode and time were before the alternation test.
The night measures this properly, fifteen times, with the duty column beside it; a scratchpad
smoke test does not get to publish a drift rate.

## 2026-09-01 — Session 03 ran, and found a state the model did not have

The night captured clean: **244 of 244 frames, 0 retaken, 0 out of band, 5.03 h**, every block
at −10.0 °C. The analysis is `07_dark.ipynb`; the constants are
`results/dark_constants.json`, with `pedestal_series.csv` and `dark_blocks.csv` beside them.

### D60. The camera's black level occupies discrete states ~1 ADC count apart
**Measured: 0.9931 counts**, on every plane at once and uniformly across the frame, in
**4.1% of the night's 244 frames**. Zero in the first 160 frames, then intermittent from
**161 minutes** into a five-hour run at a fixed configuration — so it is not a property of the
settings.

It was found by asking why identical 600 s dark blocks disagreed by ±0.55 counts when the bias
series was stable to 0.06. Three eliminations got there: the scatter is in the **clipped** mean
and not the tail, so it is a level and not cosmic rays or hot pixels; it survives taking the
pedestal from the block before, the block after, or the interpolation, which moves the excess by
at most 0.04 counts against a 1.2-count swing, so it is not the interpolation; and per-frame bias
levels turn out to be **bimodal at 76.48 and 77.51**, with the wild block — blk27 — having *both*
of its 600 s darks in the far state.

**This refutes protocol rule 1 as written.** Dark-minus-bias measures the state, not the sensor,
whenever the two frames are not in the same one, and the step is **four times the entire dark
signal a 600 s exposure produces here**. The rule is not repaired by better bracketing or more
frames; it needs the state classified first.

**The good news is that it is rejectable.** A plane mean separates the states by roughly a
thousand sigma — the within-state scatter of a plane mean is 0.0072 counts against a 0.99-count
step — so a threshold at 0.5 counts is a formality rather than a judgement. Rejecting the ten
anomalous frames took the pedestal series' residual scatter from 0.061 to **0.0206 counts** and
brought the three surviving 600 s blocks into agreement at 0.005.

**Open, and named as open.** Why it happens, and why it began 161 minutes into a fixed
configuration. This night varied nothing that could cause it and therefore cannot answer it.
There is a second thread: the 600 s and 300 s dark levels differ by **+0.811 counts** against a
0.993-count step, which looks like the two exposures sitting in different states — if the state
is exposure-dependent, that is a bigger fact than the intermittency and it is a candidate
session, not an analysis.

### D61. `D` is published as a bound, and the bound is set by the state
**`|D| < 5.34 × 10⁻⁴ e⁻/px/s` at −10 °C**, against L14's inherited `< 10⁻²`.

The bound comes from the **longest lever arm and nowhere else**, and the first version of this
analysis got that wrong: taking the largest implied rate across exposures let the 1 s block —
0.04 counts of offset divided by one second — set a "bound" of 2 × 10⁻², which says nothing about
dark current and everything about dividing by one second. A fixed offset divided by an exposure
always looks like a rate, and only the longest exposure converts a level error into a tight one.

What makes this a bound rather than a measurement: the implied rate is **−3.7 × 10⁻⁴ at 300 s and
+5.3 × 10⁻⁴ at 600 s**. It changes sign. A dark current cannot. So the excess is an offset, and
what limits the night is the state (8.5 × 10⁻⁴ e⁻/px/s over 600 s) and not the statistics, which
sit at 1.3 × 10⁻⁶ — a factor of 650 below. **More frames would not have helped**, which is D56's
argument confirmed from the other side.

**The consequence for MISSION is that the dark term is settled, and settled as absent.** Even the
bound is four orders of magnitude under the sky rate L32 predicts, at every exposure this project
will use. `D` leaves `σ²`. **This is a change to a canonical document and is not made here** —
MISSION's constants table still lists `D(T)` from a temperature sweep, and retiring that row is a
conversation.

### D62. `η_comb` moves from the dark stack to the bias stack
L15 required frames that need no registration, and darks satisfy that. They also **stall on their
own dark-signal non-uniformity**, which is a property of darks and not of combination: the
32-frame stack stalls at **0.930 counts** against an independently measured **DSNU of 0.852
counts at 300 s** (single-frame variance minus pair-difference variance). Those are the same
number. Protocol rule 4 pre-registered exactly this reading, on the strength of session 02's
`fpn_term_present` and session 01's `bias_fixed_pattern_ratio`, so it is confirmed rather than
rationalised.

Bias carries no DSNU, so `η_comb` is measured on the **143 clean bias frames** instead:
**0.986 at N = 2, 0.976 at N = 4, 0.944 at N = 8**, then falling as the stack approaches a
fixed-pattern floor of **0.2426 counts**. Session 01's `bias_fixed_pattern_ratio` of 1.011
predicts 0.2592 for that floor — an independent reproduction of a session 01 number from
different frames, which neither session was designed to provide.

It remains an **upper bound**: no registration, no resampling, and the sky half unmeasured.

### D63. There is glow, and the ROI sits in the quiet part of the frame
**Worst corner minus centre: +0.3329 counts at 600 s**, from median-combined full-frame darks
against their own full-frame bias. Bottom-left +0.874, top-left +0.788, centre +0.541, and the
session ROI +0.555 — indistinguishable from the centre.

**This is measurable precisely because it is spatial.** A uniform offset state cancels in a
difference between two regions of the same frame, so D60 does not touch it, and neither does the
pedestal. The same immunity is what makes the DSNU number in D62 firm. Two of the night's four
results survive the state entirely, and both are the ones defined as differences in space rather
than in time.

Protocol rule 5 asked whether `D` is position-dependent. It is, at the 0.33-count level across
the frame — and the ROI the model uses is in the quiet part, which is the answer the rule wanted.

### D64. L14 and L15 leave the queue; `LEGACY` goes 16 → 14
| entry | verdict | where it landed |
|---|---|---|
| L14 dark current is below the detection floor and must be reported as such | **confirmed, mechanism corrected**. It is below the floor, and the floor is the offset state rather than session-to-session pedestal drift. Quoted as a bound, never signed | `dark_constants.json` → `dark_current_bound`, D60, D61 |
| L15 per-pixel statistics across a stack are meaningless before registration | **confirmed and sharpened**: unregistered frames are necessary and not sufficient — darks also stall on DSNU, so the constant is measured on bias | D62; `dark_constants.json` → `eta_comb` |

L14's advice not to fit a temperature model stands and was never tested: MISSION fixes the
setpoint, so no temperature axis was opened.

**Rejected: publishing a dark-current value by dropping blk27.** Excluding the one 600 s block in
the far state and fitting the remaining three gives a clean-looking positive rate. That is the
same move as L14's negative dark current with the sign reversed — an artefact of which state the
surviving frames happened to occupy — and the 300 s blocks, equally clean, still disagree in sign
with it. The night bounds `D`; it does not measure it.

**Rejected: MAD and medians as the estimators.** The first pass used both and produced a DSNU of
exactly 0.0000 and glow figures of exactly +0.5000 and +0.0000: on 12-bit-quantised data they
return multiples of the code size and cannot see below one count. That is L14's own failure mode
arriving in this project's analysis rather than the retired one's. Means and variances
throughout, and the published numbers are all from the second pass.

---

## 2026-09-01 — Session 04 runs, and the one hand-typed field defaults

### D65. `equilibrated_at_power_on` is True, on evidence rather than on memory
Session 04's protocol takes no manual ambient reading, deliberately: "one that has to be
remembered after three hours is one that gets defaulted." The one field it does leave to a
human is `EQUILIBRATED_AT_POWER_ON` in `09` cell 19, and **it had defaulted** — it carried
`False` with a comment citing a 16.0 C first sample, which was a previous run's number. Tonight's
first cool-down sample is **19.0 C**.

Set to **True**, on two recorded numbers rather than on recollection: 19.0 C at cooler-on reads
as room temperature, and cooler duty is **flat at 60-61% from the first frame through arm A**,
where session 03 saw 13 points of climb over a comparable stretch. A body still cold from an
earlier run warms, and this one is not warming.

**The flag gates nothing.** It is written once into `session_record.json` and read by no
capture decision, no threshold and no gate; every frame is valid whichever way it reads. What
it carries is the *interpretation* of arm A: if duty stays flat for three hours and no state
appears, the null bounds less than the protocol's outcome table assumed, because no warm-up
transient was in the window to find one in. `10` writes that caveat.

**Rejected: treating the flag as the instrument.** Duty is recorded per frame for the whole run
and outvotes anything anyone remembers. The flag is a cross-check on the proxy, not the primary
evidence, and it was over-weighted in conversation before the duty trace was read.

### D66. Outstanding for the morning: the comment, not the value
The value was changed in the running notebook; **the comment was not**, and now reads
`True # still cold from an earlier run; see the 16.0 C first sample`. The boolean and its
justification disagree, and the justification cites a temperature that is not in tonight's
`cooldown.csv`.

To apply tomorrow, in `09` cell 19:

```
EQUILIBRATED_AT_POWER_ON = True    # 19.0 C at cooler-on and duty flat at 60-61%
                                   # from the first frame: the body was at rest
```

**Why it waited.** The notebook was open and autosaving mid-run — the file grew 65,361 to
68,038 bytes as arm A's outputs accumulated — so any write from outside would have been
clobbered by the editor's next save within minutes. Nothing depends on the timing: cell 19
writes only the boolean, so the record is correct tonight and only the audit trail is not.

**The general point, which is why this is an entry and not a note.** The comment survived a
deliberate edit *to the line above it* because attention went to the token under discussion.
A justification that cites a recorded number is checkable against `cooldown.csv`; "still cold
from an earlier run" never was, which is how it lasted a session while being wrong. Prefer the
former in any hand-typed field.

---

## 2026-09-03 — Session 04's verdict: the state is analog, and it was in session 01's frames

The night captured clean: **810 frames, 2.79 h**, every block at −10.0 °C, gate 1 passing at
every reopen and gate 3 at 0.0164 counts against its 0.1 limit. The analysis is
`09_offset_state.ipynb`; the constants are `results/offset_state_constants.json`, with
`offset_state_frames.csv` and `offset_state_settings.csv` beside them.

### D67. The offset state is H2 — it happens before the gain stage
**Measured: H2.** RMS residual against the two pre-registered predictions, both normalised to
session 03's 0.9931-count step at gain 250, is **0.2665 counts for H2 against 6.6130 for H1**.
The step is **0.1581 ± 0.0020 counts at gain 0** and **10.3079 ± 0.0371 at gain 450**, against
H2's predicted 0.154 and 9.931 — 2.6% and 3.8% out. All four CFA planes step together, to within
0.0006 counts at gain 0 and 0.014 at gain 450, so it is one level shift and not a per-channel
effect.

In electrons the same step is **1.4856 e⁻ at gain 0 and 0.5008 at gain 450**. That is the whole
finding: a step roughly constant in *electrons* and varying 65× in *counts* is a statement about
the sense node, upstream of the analog gain. H1 — a digital or post-ADC level — required a
constant number of counts and misses by 6.6.

**The unit conversion is the consequence.** MISSION's model works in electrons, where the state is
0.5–1.5 e⁻ against a sky delivering thousands per sub; the bench works in counts, where at gain
450 it is 10.3 against the quarter-count of dark signal a 600 s exposure produces. **The state is
a calibration problem and not an imaging problem.** The SNR model's *predictions* are untouched;
what is touched is the bench-measured constants it consumes, and D68 takes them one at a time.

**H3 is refuted directly.** 0 of 40 pairs straddling a no-op `configure` and 0 of 10 straddling a
close/reopen changed state, against arm A's frame-to-frame baseline of 0. Reconfiguration does
not trigger it, so *do not reconfigure mid-block* does not become a protocol rule. A rule we do
not have to add is a result, and it was pre-registered as one.

**Session 03's fixed 0.5-count threshold is retired, and the night refutes it rather than
arguing with it.** At gain 0 the step is 0.158 counts, so the old rule found **0** far frames
where the modal-separation rule found **20 of 60**; `offset_state_rule_agreement` is published
`false`. A fixed 0.5 is only correct if the step is 0.993 everywhere, and H2 is precisely the
claim that it is not. The replacement threshold is a function of the measured separation at each
setting, which is what `offset_state_settings.csv` carries per row.

**Rejected: reading the 4.32% occupancy as a rate.** 35 of 810 frames, but they are not spread:
**33.3% at gain 0, 25% at gain 450, and 0 at gains 100 and 250**. An occupancy averaged over a
gain sweep describes no setting anyone uses.

### D68. What it costs each constant, and `R` is not one of them
Taken one at a time, because "high gain is in question" was too coarse and sent the first pass
after the wrong constant.

**`pedestal` — hit, and demonstrably.** Session 01 published **234.2696 counts** at gain 450 /
offset 15. Tonight's two states sit at **236.3312 ± 0.0386** (45 frames) and **226.0233 ± 0.0292**
(15 frames). The published value is *neither*: it sits 2.06 counts below the near state, which is
where a mixture mean lands. Backing out the implied occupancy gives **20.0% far in session 01's
own frames against 25.0% tonight** — two nights, four days apart, agreeing. Session 01's
high-gain pedestals are mixture means of a distribution nobody knew was bimodal. **The pedestal
is not a number at a gain; it is a number at a gain *and a state*.**

**`R(gain)` — safe, by the mechanism that saved D62 and D63.** It is measured as pair-difference
σ/√2, a *spatial* spread. A uniform state shift moves the mean of a difference image and not its
width, so R in counts is immune. This corrects a claim made in conversation before the method
note was read: the first pass reasoned "high gain amplifies it, so R is inflated" without
checking how R was computed, and that was wrong.

**`g(gain)` — the real exposure, and it is a re-analysis rather than a re-shoot.** The PTC is
"the slope of pair-difference variance against signal, weighted 1/var², **with the intercept
fixed at session 01's R²**". The variance axis is immune as above; the signal axis is
`mean − pedestal`, and the intercept is *fixed rather than fitted*. Pin the intercept and shift
the signal axis, and the error lands in the slope, which is 1/g. **How exposed depends on how
`05_ptc.ipynb` took its pedestal per rung** — a systematic ~2-count offset at gain 450 is one
thing, per-rung bias frames independently hopping ±10 counts is another and worse. That check
reads existing frames and is the next session.

**`R` in electrons — hit only by inheritance**, since `R_e = R_ADU · g` and carries whatever bias
`g` carries at high gain.

**`ceiling(gain)` and the star-colour constraint — untouched.** 2 counts against 4095 is 0.05%,
an order under the ±5% of reading a vendor chart. Not worth a re-measure.

**`D` — already right.** D61 published a bound and not a value *because* of this state; the
mechanism now has a name and the bound does not move. **`η_comb`, `t_dead`, `F_sky` — untouched**,
being differences, timestamps, and an on-sky quantity where 0.1 e⁻ is nothing.

### D69. H2 predicted a gain nobody could resolve, and session 01's frames already held it
The modal rule resolved nothing at gain 100: the predicted step, 0.488 counts, sits under that
setting's 0.776-count resolution limit. But the frame-to-frame level scatter there is **0.2587
counts against 0.0145 at gain 250** — 18× — and an unresolved two-state mixture with a 0.488 step
predicts √(p(1−p))·step ≈ 0.24. So the scatter says *hopping, unresolved* where the classifier
says nothing.

**The test needed no camera.** `results/pedestal_drift.csv` is session 01's 450 bias frames at
**gain 100** over 15 minutes, captured 2026-08-28 for an entirely different purpose. Its pedestal
distribution is starkly bimodal — two tight clusters with an **empty interior gap of 0.4849
counts**, against H2's predicted 0.488, agreeing to **0.6%**, with roughly 45/55 occupancy and a
spread of 0.2539 counts matching tonight's 0.2587.

**This is the strongest evidence the session has, and it is out-of-sample in three ways at once**:
a different night, a different notebook, and a gain that this night's own classifier could not
resolve. The in-sample fit chose H2 over H1; this predicted an unobserved separation to within a
part in 160 before anyone looked.

**It also explains a published uncertainty rather than merely adding to it.**
`pedestal_drift_rate` reads −0.00133 ± 0.254 counts/min. That ± is not measurement scatter, it is
the mixture width. The slope is genuinely flat, and a state hopping frame-to-frame contributes
no slope at all — only spread. Which is exactly how L31's dark arm concluded "nothing in the
camera drifts on this timescale" and cleared a camera that was switching states throughout.

**L31 stays in the queue.** It now has a named mechanism and a cheap test, and that is not the
same as being verified: its `Lands in` is a repeatability figure in `results/`, the numbers above
come from a scratchpad check rather than a notebook, and nothing enters `results/` except through
one. **A lead is not a harvest.** The entry is drained when a notebook reproduces the bimodality
and reports the separation with provenance — and if it holds, L31's gain-100 irreproducibility
(1.79% against gain 200's 0.011%) stops being unresolved and becomes this state seen from the
other side.

**Rejected: treating tonight's anchor as confirmed.** The whole H2 normalisation hangs on session
03's 0.9931 counts at gain 250, and **gain 250 showed nothing tonight — 0 far frames in 510, at a
0.043-count resolution limit where a 0.993-count step would have stood out at 23σ.** Session 03
saw it in 4.1% of 244 frames at that same setting. The step *sizes* fit H2 to a few percent and
D69 confirms the law out of sample, so the mechanism call stands; but the recurrence is
condition-dependent in a way nothing here explains, and **the anchor gain is the one gain where
this night has no data of its own**. Gain 200 — unmeasured, predicted at 0.5585 counts, and the
HCG boundary — is the point that would put the law on its own feet.

### D70. D66's fix went stale in one run, and there was a second copy of it
Caught while staging D67: the comment D66 prescribed reads **19.0 C at cooler-on and duty flat at
60-61%**, and tonight's `cooldown.csv` opens at **16.5 C** with duty at **58%**. The 19.0 C night
is not in `data/session04` at all — `capture_log.txt` holds exactly one run, `session 04 starting
2026-09-02 20:45`. D66 was written on 09-01 about a night that was then re-run.

**The value was right and the evidence was from the wrong night.** 16.5 C is room temperature and
duty is flat at 58% from frame 0 to frame 110, so `True` stands; only the citation moved. Both
numbers are now tonight's, and both are checkable against files in the same directory — which is
the whole of D66's argument, applied to D66's own output.

**The second copy is the more serious half.** The markdown cell above the cool-down, untouched by
D66, still read *"**Tonight it had not** — 16.0 °C at cooler-on, in a warmer room, because it was
still cold from an earlier run."* So the notebook asserted in prose the exact negation of the
`equilibrated_at_power_on: true` it published, and would have been committed that way. **A record
that contradicts itself is worse than one that is merely wrong**, because both halves look
authoritative and nothing flags the disagreement. Fixed to match.

**The general point, and it is not the one D66 drew.** D66 concluded *prefer justifications that
cite recorded numbers*, and that rule worked exactly as intended — the citation was checkable, so
it got checked, and it failed in under a day. What D66 missed is that a hand-typed justification
is **per-run state living in a file that outlives the run**, and it goes stale on the next
execution whether or not anyone edits it. The durable fix is not a better comment: it is for the
cell to *derive* the sentence from `trace` and the duty column, so re-running the notebook
rewrites its own justification. **That is a change to `09` for the next session and it is not
made here**, mid-commit, on a notebook whose outputs have just been stripped.

**Rejected: fixing the value as well as the comment.** Nothing about `True` is in doubt — two
recorded numbers support it — and re-litigating a flag D65 settled, while correcting the prose
around it, is how a correction turns into a second decision nobody asked for.

---

## 2026-09-03 — The explainer reads the verdict back, and three of its numbers move

`10_offset_state_read.ipynb` is session 04's explaining half: it reads `results/` back, measures
nothing and writes nothing. Writing it moved three numbers that were settled less than a day ago,
which is what an explainer is for — the measuring notebook is checked by whoever runs it, and the
explainer is checked by whoever has to state the result in a sentence.

### D71. D69's out-of-sample agreement is 5.1%, not 0.6% — the estimator was wrong, not the finding
D69 confirmed H2 out of sample on session 01's `pedestal_drift.csv` — 450 bias frames at **gain
100**, a gain this night's own classifier could not resolve — and quoted the separation as
**0.4849 counts against H2's predicted 0.4878, agreeing to 0.6%**. That 0.4849 is the **empty
interior gap** between the two clusters: the largest run of unoccupied values, measured
edge-to-edge.

**That is not the quantity H2 predicts, and it is not the one the session publishes.** H2 predicts
the distance between state *centres*, and `stats.offset_state` — the rule protocol 04 fixed before
the frames existed, and the rule every number in `offset_state_settings.csv` comes from — estimates
it as the difference of cluster means. Run that same published classifier over that same published
column and it returns **0.5129 counts**, with a within-state scatter of 0.0049, an occupancy of
0.429, and a largest departure of 1.01 steps (so no third state). Against H2's 0.4878 that is
**+5.1%**.

An edge-to-edge gap is biased low by both clusters' tails, by construction and by roughly the
amount seen here: two tails of ~0.005 counts each on clusters 0.51 apart.

**The finding is unchanged and the correction makes it more consistent, not less.** H1 predicted
0.9931. The in-sample residuals at gains 0 and 450 are 2.5% and 3.8%; an out-of-sample 5.1% sits
with them, where 0.6% sat oddly far below them and should have been the tell. Two nights, two
notebooks, one law with no free parameters, agreeing to a few percent at three gains spanning a
factor of 65 in step size.

**Rejected: editing D69.** It is history and it is append-only; a reversal is a dated entry. What
was rejected more specifically is quoting *both* numbers as if the choice were stylistic. The
published rule is the classifier, `10` prints what the classifier says, and a record that offers a
reader two estimators without saying which one governs has not made a decision.

**The general point.** D69's numbers came from a scratchpad check, and a scratchpad is exactly
where an ad-hoc estimator gets invented — `np.diff` on a sorted column is one line, and the
published classifier is an import. The rule that caught it is the one already written down:
**nothing enters `results/` except through a notebook.** L31 stays queued for that reason, and the
notebook that eventually drains it must use `stats.offset_state`, not a gap.

### D72. Cooler duty is confounded with the arm, not with the gain — and half of that is breakable
Not previously recorded, and it changes what arm A's null is worth. Duty steps from **58-59%
through the whole of arm A to 60-62% from the arm B boundary onward**, and stays up: arm B's bias
frames come back-to-back with no gaps, a heavier thermal load than arm A's one frame per 26 s.

So **every one of the night's 35 far frames was taken at 60% duty or above, and arm A's 290-frame
null sits entirely at 58-59%.** Arm A does not clear duty. It cannot: duty is confounded with the
arm, and therefore with the randomised idle gap as well, and `offset_state_regressors` publishes
`None` on all four regressors because there is no far/near label inside arm A to regress against.

**The half that breaks is the more useful half.** Gain 250 has **212 frames at 60% duty or above,
184 of them at 62%, and not one of them far** — at a 0.0435-count resolution limit where a
0.993-count step would have shown at 23 sigma — while gains 0 and 450 at that same 62% duty do go
far. **Duty does not explain the pattern across gains.** What it is confounded with is arm A's
silence, not arm B's structure.

**Nothing here touches D67.** The verdict rests on the *size* of the step at each gain, and a duty
effect would have to reproduce a factor of 65 in counts to reach it. What stays open is what
governs *how often* — which is D67's own "Rejected: treating tonight's anchor as confirmed", now
with a named candidate that this night's design cannot test.

**What it costs the next session.** If duty is to be a regressor rather than a passenger, the arms
have to stop being duty regimes: draw the idle gap in arm B as well, or run a block of the
baseline gain at arm B's cadence. That is a change to protocol 04's shape, not to its analysis
rules, and it is cheap — it costs frames, not hours.

**Rejected: reading the first pass, "every far frame was taken at 62% duty".** Written into a
commit message before the crosstab was made. It is false — the far frames are spread over 60, 61
and 62 — and it made the confound sound total when it is one-sided. The crosstab took one cell.

### D73. The factor of three in electrons is the conversion-gain branch ratio, not a residual
D67 published the step as **1.4856 e⁻ at gain 0 and 0.5008 at gain 450** and read it as "roughly
constant in *electrons*", against a factor of 65 in counts. The remaining factor of three was left
unexplained, and it does not need to be.

**The two resolved gains straddle the HCG threshold.** Session 01's pedestal law carries a separate
analog term on each side, and `B_hcg / B_lcg` = **0.362**. The measured ratio of the step in
electrons is **0.337**. Those agree to **7%**, on constants from three sessions that were not
measured together.

So the sharper statement, and the most physically specific one the session can reach: **the state
is a fixed packet of charge at the sense node — about 1.5 e⁻ in low conversion gain and 0.5 e⁻ in
high — and it changes across the threshold by exactly the factor the sensor's own conversion gain
changes by.** Everything else, the factor of 65 in counts included, is the amplifier chain
faithfully doing its job on it.

**This is a sharpening, not a correction**, and it is an entry because the record did not have it:
"roughly constant" invites a reader to treat the factor of three as slop in the measurement, when
it is a third independent confirmation of the same branch structure H2 was built on.

**What it does not license.** Two resolved gains, one per branch, cannot show the step is constant
*within* a branch — that reading is still what gain 200 would buy, and it stays the point that
would put the law on its own feet.

## 2026-09-12 — Protocol 05 is redesigned around a balanced source, and its first run is deleted

### D74. One white-ish source does not fill four planes, and L12 said it would
Protocol 05's first run captured 593 frames, passed every gate, and **published no ceiling at
all** — sixteen nulls, one per (gain, plane). Two independent faults, D75 and D76 below. This
entry is the one that forced a redesign rather than a repair.

**The design rested on L12's number and L12's number is wrong for this bench.** L12 claims the four
CFA channels saturate at exposures differing by **1.34×** under a white-ish source. At 1.34× a
single grey ladder very nearly covers all four planes and the protocol's shape is sound. The run
measured, at gain 0 and grey level 160, in counts per second:

| plane | R | G1 | G2 | B |
|---|---|---|---|---|
| counts/s | 63.5 | 35.1 | 34.9 | 25.6 |
| share of R | 1.000 | 0.553 | 0.549 | **0.403** |

That is **2.48×**, not 1.34. Our panel is far redder than whatever theirs was. At 2.48× the design
cannot work at any exposure: `t_sat` at gain 0 was already **63.8 s** against the protocol's 22 s
target, meaning the panel was flat out at its brightest usable level, so reaching blue's saturation
would have needed ~158 s to saturation and ~182 s top rungs. Gain 0 alone becomes most of a night.

**Second measurement, and it is the one that shapes the new gate.** Blue is 0.403 of red at grey
level 160 and **0.625 of red at grey level 64**. The panel's colour shifts with its level, because
the backlight leaks through nominally-closed subpixels and the leak is not the colour of the panel
driven hard. **Any balance has to be re-solved at every gain**, since each gain runs at its own
level.

**The redesign.** The panel is an LCD with three subpixels; driving them to three different codes
changes the colour of the light without touching the backlight. The new Gate 4 solves, per gain,
for the triple that makes all four planes collect equal flux. One ladder then takes every plane to
its own saturation together — four independent measurements out of one session, and no exposure
longer than the balanced `t_sat` demands.

**The new protocol hardcodes neither 1.34 nor 2.48.** Replacing their constant with ours would
break the day the iPad is replaced or a diffuser sheet moves. Gate 4 starts from grey, reads the
four plane fluxes back, and solves — so it works at 1.34×, at 2.48×, at 5×, and needs no number
from the deleted run to be written down. That is what made a clean rewrite possible rather than a
patch.

**Run 1 is deleted in full — frames, gate tables, published files.** It was 1.2 GB against 11 GB
free, so this was not a disk decision: it is a complexity one, Denis's call and the right one.
Leftovers exert design pressure, and every number run 1 could justify is re-measured by Gate 4 as
its first act, at more gains and on the light actually used. What it could not re-measure is the
account above, which is why that account is here and in no other file. **The numbers in this
section are quoted from a run whose data is gone. They are the reason for a design, never a
measurement to cite.**

**What is lost, and it is worth naming.** Run 1's refit by hand showed red straight to ~4045 counts
at all four gains, with the last unclean-free rung departing only −0.44% to −1.15%, and the bend
arriving only where pixels start pinning — the converter, not the well, which is L12's and L28's
core claim answered for one plane. Gain 0's red crossed 1% at **4016 counts** against L28's
predicted 3984. Publishing a one-plane ceiling we are about to supersede is worse than publishing
nothing, so it went with the rest.

**Rejected: a new `07-linearity.md` beside the old 05.** Two protocols for one measurement, and the
next session has to work out which is live. Nothing published depended on 05 — the three
`results/` files were never committed — and its LEGACY entries L09, L12 and L28 were still queued,
which by this repo's own rule means the step had not finished. An unfinished step is rewritten, not
forked. Git holds the old text.

**Rejected: keeping the frames in `data/session05-run1/`.** Argued for on re-derivability, and the
argument is weak: the new Gate 4 re-measures all of it by design. A folder nobody may publish from
is a folder that invites the question every session.

### D75. A gate that could never pass, and the fallback that ate the session
Run 1's flicker gate compared frame-to-frame scatter against the **shot noise of the mean**. On a
1024×1024 ROI that is 262 144 pixels per plane, so the shot floor is **0.006%** of signal. The
panel's real wobble is 0.1–0.2%: measured scatter of 2.43, 1.58 and 5.21 counts on signals of
1007, 2009 and 3981. The ratios were therefore **37.6×, 17.3× and 40.6×** against a threshold of
3.0. **No panel could have passed it**, however good.

**And it was testing a region the ladder never visits.** Gate 4 already guaranteed every rung ≥150
redraws, so the shortest exposure the gate could reach was 341 redraws. The question it asked —
does a *sub-redraw* exposure collect a proportional share — had no rung to be asked about.

**The fallback is what did the damage.** With no passing exposure the floor fell back to
`max(periods) * 2` = **2733 redraws = 46 s**, and every rung below that was cut from the line *and*
the bend search. Only rungs at 75% of `t_sat` and above survived; the reference line is fitted on
rungs *below 50%*. No overlap, no line, sixteen nulls. The protocol's prose had promised a
different fallback — "the reference line will be fitted on the long rungs only" — and the code did
something else.

**The fix is to delete the gate, not to re-tune it.** Its honest content is the question "does
measured flux depend on how long the shutter was open", which the stability gate's second arm
already asks directly and answered **0.9925** in run 1. The two are merged. The new protocol has
**no flicker floor anywhere in the analysis**, stated as a rule: Gate 4 refuses to shoot a gain
whose rungs are too short, so by analysis time there is nothing left to cut, and a cut that fires
anyway is a cut that has gone wrong. Seven gates became six.

**The general point, and it is not about flicker.** A threshold compared against a floor that falls
as `1/sqrt(N_pixels)` is a threshold that tightens silently as the ROI grows. What made it fatal
was not the bad threshold but the **unbounded fallback**: `max × 2` is a number with no physical
meaning that was allowed to become a cut on real data. A fallback that cannot be justified in the
same units as the thing it replaces should raise instead.

### D76. Gate 4's balance loop needed a capped scale, and a simulation found it before the bench did
The loop has two knobs per iteration: balance the three codes toward the dimmest channel, then
scale all three to move `t_sat` toward 22 s. The first implementation clipped each code
independently at 255.

**That is exactly backwards at the ceiling.** When the panel is already too dim, the scale term
pushes every code up; the channels that reach 255 stop, the ones with headroom keep climbing, and
the balance just bought in step 1 is spent by step 2. Run against a simulated panel — per-channel
gamma, Bayer crosstalk so panel-blue lifts the red plane, and a backlight leak that never turns
off — it **failed 5 of 7 cases**, one ending at rgb 222,255,255 with a 62% spread.

**The fix: the common scale factor is capped so no channel is asked for more than code 255 can
give, and the ratios are kept.** What is given up is brightness, which is the thing this session
can afford to lose — a slower `t_sat` costs session time and nothing else, and the protocol already
names removing a diffuser sheet as the escape hatch. Same seven cases: **7 of 7 balanced inside
5%, in 4–5 iterations of the 8 allowed**, including a deliberately blue-heavy panel that the loop
correctly drives *red*, which is the check that it is not tuned for one direction.

**Worth recording that the simulation was cheap and the bench night is not.** The loop is the one
genuinely new piece of control logic in the session; it was driven by a fake panel that knows
things the loop does not, and it caught a failure that would have shown up as four unbalanced
gains at two in the morning.

**Also changed, and small:** `light-source.md` item 2 now lists **True Tone** beside Night Shift.
Both retune the panel's white point — Night Shift on a clock, True Tone from an ambient sensor, so
it can change between two frames because someone turned a lamp on. It was already on the panel
page's checklist and missing from the protocol. A session that chooses the panel's colour on
purpose cannot have iOS choosing it too.

### D77. The dry run answers "are we ready", and Gate 5's second arm was answering its own question
Notebook 13 was run end to end before any bench time: **real** `astropix.fits` / `spatial` /
`stats`, the **real** `patch-server.py` over HTTP with a thread playing the part of the iPad page —
`/applied` handshake included — and a **simulated** camera whose four plane fluxes differ, whose
three panel channels have different gammas, whose subpixels crosstalk and whose backlight leaks. A
soft roll-off is planted at a known level so the published ceiling has something to be right or
wrong about. Only sizes and durations were overridden: ROI, crop boxes, arm length, frame gap. No
threshold, rule or formula was touched.

**It passes, and on the thing run 1 failed at.** 1064 frames written over 1649 captures; **all
sixteen (gain, plane) fits yielded a ceiling and `not_measured` came back empty.** Plane balance
landed at **2.86–3.02%** against the 5% bar. The published ceiling sits **0.30–0.49% below** the
planted answer — low, which is the direction rule 6 already argues for — and the residual is
linear interpolation across one rung of a curving departure, rungs being 4% of `t_sat` apart. The
verdict came back `converter`, correct, since the roll-off was planted at a fixed count level.
Gates 4 accepted `t_sat` of 74.4 s and 41.8 s at gains 0 and 50 against its 22 s target, which is
the flat-out-panel outcome the protocol names rather than a failure.

**The finding is Gate 5 arm 2, and it was mine, not the retired project's.** As first written the
arm compared counts per second at **10% and 90%** of `t_sat`. The long leg landed at **3525 counts**
— above the planted knee at 3200 — so the arm reported **0.967**, and the notebook's own note reads
that as "the measured flux depends on how long the shutter was open". It does not. That is the
*sensor's* roll-off, which is the quantity this session exists to publish.

**An arm placed inside the region under measurement answers its own question with its own answer.**
Gate 5's job is to *license* the ladder, and it cannot do that using the ladder's result. Both arms
now sit at or below `LINE_MAX_PCT` — **10% against 45%** — which keeps a 4.5× lever on exposure
length, and that is all the arm needs: a redraw-envelope error goes as one pulse in `N`. Re-run,
the ratio comes back **1.000** with both legs at 405 and 1823 counts.

**The general point.** This is the same shape as D75's unpassable gate, one level up. There the
threshold was compared against a floor that moved with the ROI; here the diagnostic was placed
where the effect under study lives. Both are gates that cannot return a clean answer no matter how
well the bench behaves, and neither is visible by reading the code — the first showed up as
sixteen nulls after a bench night, the second in a dry run that cost minutes.

**Not committed: the simulator.** It is a scratchpad harness, not a library module and not a test
of one, and `tests/` mirrors the package. What it produced that is durable is this entry. If a
second session wants it, it is cheap to rebuild and should probably then earn a place — noted
rather than decided.

**Housekeeping.** The dry run writes into `data/session05/` and `results/`; both were deleted
afterwards. Simulated numbers must never be left where a reader would take them for measurements.

### D78. The first real bench attempt stops in Gate 4, and the panel turns out to fall asleep
Gate 4 raised on its second iteration at gain 0: *the page never confirmed patch [180, 213, 231]
within 10 s*, whose message went on to blame an old copy of `grey-patch.html`. **The message was
wrong and the page was fine.** The server's own state showed `applied` carrying seq 8 and rgb
[180, 213, 231] — the page had painted the colour and confirmed it, just late. Three round trips
timed against that same live page immediately afterwards came back at **0.21 s, 0.34 s and
0.41 s**, and it was reporting its frame rate every 2 s on the dot.

**What it was.** Gate 4's first reading at gain 0 came back `t_sat` = 141.6 s at grey 128, so the
probe walked its exposure up toward the 60 s clip: minutes pass with nobody touching the iPad, the
screen sleeps, and iOS stops servicing the page. It woke, polled, painted and confirmed — outside
a 10 s window.

**The handshake timeout was the symptom. The bug it exposed is much worse.** A slept screen is a
**black panel**. Any frame captured across a sleep is a dark frame wearing a flat's header, and
nothing in the pixels says so. The monitor bracket would have caught it downstream — a dark
monitor makes its correction explode — but that is after the night, and the session is the
expensive part. Nothing in the notebook was watching the panel *during* capture.

**Three fixes, and only the first is the one that was reported:**

- `set_patch` waits **60 s**, not 10, and treats a throttled page as slow rather than gone. On
  failure it prints what the server actually heard — last `applied` seq, and how old the page's
  frame-rate report is — and names the screen-sleep cause first, since a page that is still
  reporting is demonstrably not an old copy.
- **The page's frame-rate report is now the panel's liveness signal across every written frame.**
  `capture_frames` retakes on a dark panel exactly as it retakes on an out-of-band temperature,
  on the same budget. **Recency alone is not enough**: a page that slept through a 60 s exposure
  and woke at the end reports a fresh timestamp, so for frames longer than a few reporting periods
  the timestamp must also have *moved*. Elapsed wall time is used rather than commanded exposure,
  because what matters is how long the panel had to stay lit, readout included.
- `GAINS` is no longer filtered in place. Gate 4 ended with
  `GAINS = [g for g in GAINS if g not in dropped_gains]`, so a **second** run of that cell started
  from the already-shortened list and dropped more. That trap is armed precisely when it would be
  sprung: the protocol's own escape hatch for a too-slow gain is to pull a diffuser sheet and
  re-run Gate 4, which would then have silently shot three gains instead of four. `PLANNED_GAINS`
  is now the constant and `GAINS` is re-set from it at the top of the cell.

The guard was tested rather than assumed: an awake page across a long frame is accepted, a frozen
page is caught by the movement test on long frames and by the staleness test on short ones, and
the raised message names Auto-Lock. The full simulated session still returns all sixteen ceilings
at 0.28–0.57% below the planted answer.

**What this says about `light-source.md` item 2.** "Auto-Lock set to Never" was written there as
bench hygiene in a list of three. It is not hygiene — it is the only thing standing between this
session and a ladder of dark frames, because the Screen Wake Lock does not exist over plain
`http://` and the page says so itself. The protocol now states that, and the notebook now enforces
it rather than trusting it.

**The general point, and it is the third of these in a row.** D75's gate could not pass, D77's
gate answered its own question, and this one trusted a device to stay awake without checking. All
three are the same omission: **a condition the measurement depends on, with nothing measuring it.**
The bench found this one in eight minutes, which is the cheapest of the three.

---

### D79. The ladder finds no bend, and `ceiling(gain)` is published as a null with three constants in its place
456 frames, three gains, four CFA planes, four analysis boxes. **Nowhere below the clip does the
response depart 1% from its own line.** The worst departure anywhere between 50% of `t_sat` and
the last unclipped rung is **0.42% at gain 50, 0.39% at gain 100, 0.83% at gain 200** — against a
reference line whose own rungs scatter **0.23%, 0.23% and 0.41%** about it. The departure is
roughly twice the noise floor of the measurement that found it, which is enough to say *no bend*
and nowhere near enough to say *this much curvature*. It is published as `worst_departure` beside
`line_resid` so that nobody can read the first without the second.

**L28 is refuted, and the refutation is specific.** Its claim was a 1% bend at 3984 counts, 97.3%
of the top code, "measured twice with 0.05% agreement". This ladder places rungs either side of
3984 and the response through them is straight to 0.42%. What sits near 3984 is where pixels
begin to pin — at gain 50 the 95%-of-`t_sat` rung is 1.6% pinned and the 99% rung is 99.98%
pinned. A plane mean taken across pinning pixels is dragged down, and a 1% drag arrives within a
rung or two of where L28 put its bend. **The most likely reading of L28 is that it measured the
onset of clipping and called it non-linearity**, which is exactly the failure rule 6 of
`protocols/05-linearity.md` exists to prevent and why that rule was written before the session
rather than after it.

**Rule 5 could not be satisfied, so four constants carry what the ladder did establish.**
`ceiling` and `ceiling_per_plane` are published null, with `not_measured` giving the reason for
all twelve (gain, plane) fits. In their place:

| constant | gain 50 | gain 100 | gain 200 |
|---|---|---|---|
| `linear_to_at_least`, counts | 3958 ± 78 | 3889 ± 45 | 3854 ± 35 |
| `worst_departure`, % | 0.42 | 0.39 | 0.83 |
| `line_resid`, % | 0.23 | 0.23 | 0.41 |
| `clip_level`, counts | 4095.000 | 4094.997 | 4094.994 |
| `full_well`, e⁻ | 21718 | 12027 | 3710 |
| `full_well_at_linear_to`, e⁻ | 20982 | 11413 | 3488 |

`linear_to_at_least` is **a bound and is named so it cannot be read as an edge**: the response is
straight up to there, and above there the pixels are pinned and this ladder has nothing further to
say. Its resolution is one rung — 4% of `t_sat` — and the per-plane scatter quoted as its
uncertainty is not sensor behaviour but where gate 4's residual 3–5% imbalance left each plane on
the rung grid. A plane running 2% bright pins one rung earlier and its bound comes out one rung
lower. That is why the scatter shrinks with gain exactly as `plane_balance` does.

**Full well went up, not down.** L28 subtracted 2.9% from the clip for a bend that is not there,
and `full_well` is now `(clip_level − pedestal) × g(gain)`. The conservative figure is published
beside it as `full_well_at_linear_to`, the same arithmetic against the proved-straight bound, so
anything that would rather under-run the sensor than trust a bound has a number to use. **What
changed is not mainly the value but the reason**: the well is now what a pixel holds when the
converter runs out of codes, not what it holds when the response starts to lie.

**Rule 8 was answered, and more decisively than it was designed to be.** It was written expecting
a bend to test. With no bend, it runs on `clip_level` — and the logic is stronger that way, not
weaker. Saturation varies **0.0002%** across gains in ADC counts and **0.0003%** across the four
planes at one gain, against L12's 1.6% yardstick; the same saturation in electrons varies
**144%**, falling as `1/g`. A bend at a common level is consistent with a well that happens to
fill there. A straight line into the same top code at three gains spanning two octaves is not.
**The converter binds, at every gain this session shot.** L12's conclusion survives; what does not
survive is its route to it.

**L12's other half is confirmed and was load-bearing.** Measuring per channel was not optional:
gate 4 needed a per-gain patch colour to get all four planes saturating on one ladder at all, and
`plane_balance` records that it only ever got within 3.3–4.6%. The pinned-pixel plateaus at 25%
then 75% that L12 used to infer per-plane sensitivity did not recur, because the source was
balanced so that they could not — all four planes pin together.

**L09's illumination map is real and its ROI rule is not load-bearing here.** Gate 6 measured the
spread directly and reproduced L09's ordering — 0.20% at the central 128 box rising to 3.36% at
1024, against L09's 0.53% / 3.8%, the same shape with this bench about 0.5% flatter. But the
consequence L09 predicted does not appear: across those boxes `linear_to` moves **0.303%** and in
the *opposite* direction to the prediction that a wide box reads low, and the worst departure from
straight moves **0.014 percentage points**. Both are far inside the effect they would need to
have. The central 256 box is kept because it costs nothing, **not** because a wider one was shown
to fail, and `roi_curvature` is published alongside `roi_sensitivity` because curvature is
continuous where the bound is quantised to a rung and is therefore the sharper test of the same
claim.

**L31's two light-source arms ran, and the result is mixed.** Arm 1: **+0.314 ± 0.047 counts/min**
over 4.6 minutes at gain 100 with the panel warm — small, but seven sigma from zero, and session
01's dark arm was −0.00133 ± 0.254, so this is upstream of the sensor and is the panel. The
per-rung monitor bracket is what absorbs it and `monitor_factor` shows it doing so, spanning
0.79–0.93% per gain. Arm 2: a long/short flux ratio of **0.9886** with repeat scatter of 0.089%
long and 0.299% short. **L31's 1.79% at gain 100 is not reproduced** — this bench is six times
better at the same gain — so whatever the retired project hit is either theirs or was fixed by
something this bench does differently. **L31 is not deleted.** Its cold-start question is
untouched: arm 1 was run warm, so `light-source.md` item 1's ten-minute warm-up is still a ritual
whose reason has been neither confirmed nor falsified, and the entry is narrowed to that.

**One repo bug found on the way out.** `13_linearity.ipynb` published its constants with
`CONSTANTS.write_text(json.dumps(...))`, and `tests/test_record.py`'s writer detector matches
`json.dump(` — so `linearity_constants.json` read as an orphan that no notebook cell writes, and
the suite failed on it. Every other publishing notebook uses `with open(CONSTANTS, "w") as fh:
json.dump(...)`. This one now does too. The detector was right and the notebook was the outlier;
widening the detector would have been the wrong fix, because the value of that test is that there
is one recognisable way to publish.

**What this leaves open.** MISSION lists `ceiling(gain)` as a published constant. On this bench it
is null and is likely to stay null, because the response reaches the ADC's last code without
bending and there is nothing for a 1% test to find. Whether MISSION should keep asking for it, ask
for `linear_to_at_least` instead, or ask for both, is a change to a canonical document and is
Denis's call, not this session's.

### D80. `ceiling(gain)` takes the proved-straight bound, not the clip

D79 left this open and named it Denis's call. It is made: **MISSION's `ceiling(gain)` is
`linear_to_at_least`** — the highest level the linearity ladder proved straight — and the model's
star-colour constraint reads that, not `clip_level`.

**Why.** The two differ by 3–6%: 3958 / 3889 / 3854 counts at gain 50 / 100 / 200, against a clip
at 4095. The asymmetry of being wrong decides it. Under-exposing a star by a few percent costs a
little SNR on that star and nothing else. Over-running into counts nobody proved straight costs a
star colour, which is the quantity the constraint exists to protect. `full_well_at_linear_to`
follows for the same reason and is what the model consumes in electrons.

**What was rejected.** Using `clip_level` (4095) as the ceiling. It is the truer physical
statement — D79 established that nothing lied below it, the converter binds at every gain, and
the well is what a pixel holds when the codes run out. It is kept and published as `full_well`
for exactly that reason. But `linear_to_at_least` is a *bound*, and the 3–6% above it is a region
this bench has nothing to say about rather than a region shown to be good. A model that spends
that margin is spending measurement it does not have.

**What was also rejected.** Asking MISSION for both and letting the reader choose. A constant
with two values is two constants, and the one the model consumes has to be named in one place.
Both numbers stay published in `results/linearity_constants.json`; only one is the ceiling.

**What changed.** MISSION's `ceiling(gain)` paragraph now states the three things that can bind
— codes, well, bend — says which one does here, says the published `ceiling` is a null with a
reason on all twelve fits, and names `linear_to_at_least` as what the model reads instead. Its
constants table row says the same. No code, no notebook and no published number moved: this is a
decision about which already-measured constant the model consumes.

### D81. The library budget goes to 2000 lines — supersedes D13's figure

D13 set the library at **~1000 lines across six modules** before a single module existed. That
figure is now raised to **~2000**. Six modules, the one-way dependency chain, the "a seventh is a
conversation" rule and `tests/` sitting outside the budget are all unchanged; only the number
moves.

**Why.** The budget was binding on the wrong thing. At the point it was raised, `astropix/` held
1027 lines across four modules — `fits.py`, `spatial.py`, `stats.py`, `asi.py` — and those four
cover the *bench* half of the project only. `model.py` and `pixinsight.py`, the two modules the
validation gate actually needs, were both still unwritten. A budget already exhausted by the
modules it has seen, with a third of the library still to come, no longer discriminates between a
library that is growing usefully and one that is growing badly. It just says no to everything.

**What the budget was actually protecting, and what really protects it.** The fear D13 names is a
library that swallows the analysis — notebooks reduced to `import astropix; astropix.run()`, with
the reasoning locked inside functions nobody reads. The rule that prevents that is not the line
count. It is the pair already written in this file: *the library does one frame, the notebook does
the loop*, and *what must never move into a notebook is physics*. Those two put orchestration in
the notebook and reasoning beside the code, and they bind on structure rather than on volume.

The line count is also a poor proxy here because of how this library is written. `stats.py` is 377
lines and a large share of them are docstring — `classify` explains why `light` is the deliberate
fallback and where its domain of validity ends; `offset_state` explains why the separation is the
*smallest* spacing and not the mean; the module docstring explains why its own `sigma` must never
be fed to a fit. That prose is the thing that makes the physics re-checkable a year later, and it
is exactly what a tight line budget taxes hardest. A budget that makes the library terser makes it
worse.

**The immediate trigger, named so the reasoning is not mistaken for a principle invented to fit
it.** `stats.sky_level` — the modal sky level `F_sky` is defined on — took the package from 978 to
1027. It is unambiguously physics: a measurement with a threshold and a quantisation argument, used
by every sky rate the project will publish. Under the old budget the only compliant homes for it
were a notebook, which the physics rule forbids, or a deletion elsewhere to pay for it, which is
budget-driven surgery on working code. That is a rule producing a worse repo, which is the
condition CLAUDE.md names for changing a rule rather than working around it.

**What was rejected.** Removing the budget entirely. It still has a job: it is the tripwire for a
module quietly taking over a notebook's work, and 2000 is set where it will fire for that rather
than every time the library explains itself. Also rejected: exempting docstrings from the count,
which would make the number unmeasurable at a glance and invite the terse-code outcome the budget
is supposed to prevent.

**What changed.** `CLAUDE.md`'s *Library budget* section, one figure and a paragraph saying why
2000 is 1000 corrected rather than 1000 doubled. No code, no notebook and no published number
moved.

---

## 2026-09-18 - Session 07's cold arm is lost to a gate that judged an idle cooler

### D82. Gate 2 becomes a loaded soak, and the duty bar comes down from 90% to 75%
Session 07's first attempt ended with a `TimeoutError` twenty-five minutes into the -20 C arm:
the sensor had drifted to -18.0 C and could not get back inside the band in 300 s. 168 of 408
frames were taken. Arm 1 is complete, arm 2 is eight rungs of twelve at one gain, arm 3 never ran.

**The gate saw it and let it through.** `data/session07/cooldown_gate2_probe.csv` ends at
**-19.5 C on 86% duty, still climbing** - 85 -> 86 in its last readings, and -20.0 never reached
at all. The bar was `DUTY_HEADROOM_MAX = 90`, in the notebook, applied to a settled *idle* cooler.
So the failure was legible ninety minutes before it bit, in the trace of the gate that passed it.

**Two mistakes, and they are different mistakes.** The gate judged an idle cooler, when what runs
out over an arm is not the TEC's instantaneous pull but the camera body's ability to shed the heat
the TEC moves into it - which only appears once the body has soaked, so no instantaneous reading
could have predicted it. And it accepted the warm edge of `BAND_C`. That band is correct for
*accepting a frame*, where the sensor's 0.5 C quantiser is the whole story; it is wrong for
*judging a cooler*, because a TEC that cannot reach the setpoint has already reported its limit.

**What changed.** `asi.judge_cold_soak` takes a soak trace and answers three questions at once: no
reading warmer than the setpoint itself, duty at the end under `SOAK_DUTY_MAX_PCT = 75`, and duty
flat across the soak's second half (`SOAK_DUTY_RISE_MAX = 3` points, the smallest climb that cannot
be integer-percent quantiser noise). `SOAK_S = 600` is the loaded hold. Notebook 15's gate 2 cools,
then shoots and discards ten minutes of frames at the shortest exposure the session uses anywhere -
the heaviest readout load any arm will ask for, since most of a ladder is spent integrating on long
rungs. Ten minutes at the gate buys what the first attempt took ninety minutes to learn.

**The thresholds moved into `asi.py`.** `DUTY_HEADROOM_MAX` lived in the notebook, and a bar that
decides whether a cooler is fit to measure with is a threshold, which CLAUDE.md puts beside the
code. The three new bars sit with `BAND_C`, `SETTLE_S` and `RECOVER_S`, with the reasoning above as
their provenance. The library goes 1027 -> 1102 lines, inside D81's 2000.

**`BAND_C` is untouched, deliberately.** Tightening it globally would change which frames every
session accepts, on the strength of one cooler's bad evening. The stricter test belongs to the
gate, not to the band.

**What was rejected.** Widening the band or lowering the setpoint to -15 C and interpolating -
protocol 07 forbids both by name, and the second would put an interpolation inside the one
comparison the session exists to make. Also rejected: resuming session 07 from its 168 frames. The
arms are -10, -20, -10 **in one sitting**, and the error bar on every temperature coefficient is
half the gap between arms 1 and 3. Pairing arm 1 from one evening with arm 2 from another measures
drift across a week and calls it drift across an evening. The retry is a fresh session and arm 1's
frames become a pilot run.

**What is not fixed by any of this.** The gate is now honest about the room; it does not change the
room. Ambient sets how far the TEC can pull, and the first attempt asked for 33 C from a 13.0 C
idle sensor. If the retry runs into the same room it will fail the new gate in ten minutes instead
of failing the old one in ninety - which is the improvement, and is not a pass. Protocol 07 now
requires ambient recorded at the start and end of the session, which it did not before.

---

## 2026-09-19 — The sky session publishes, and L32 leaves the queue

### D83. `F_sky` is measured, and L32's verdict is that there is no such constant
Notebook `17` ran on `data/session06` against session 07's −20 C constants and published
`results/sky_constants.json`, `sky_frames.csv` and `sky_pairs.csv` — 20 constants, 16 measured and
4 published null with a reason. The three it was written to deliver:

| constant | value | what it settles |
|---|---|---|
| `F_sky` per plane | R 1.8171, G1 1.9333, G2 1.9328, B 1.1098 e⁻/px/s | MISSION's third assumption — the dimmest and brightest planes differ by **74.2%**, so the per-plane Pareto framing buys something |
| `t_dead` | **31.46 s** ± 10.41 | at 30 s subs, **51% of the night collects no photons**; at 120 s, 21% |
| `eta_comb` on registered lights | null, with a reason | needs registration and integration — build step 5 |

**The estimator validated itself and nothing was arranged for it to.** The four cells are two
gains differing by a factor of six in `g` and two sub lengths differing by four, and they agree on
one sky to **2.8%**. That agreement has no route to happen unless the pedestal, the gain and the
modal sky level are all right at once, and it is the strongest evidence in the session precisely
because no cell was fitted to any other.

**`t_dead` is the session's surprise, and it is not a small one.** Protocol 06 bracketed it at
0.7–19 s from the archive's own cadence. The measured 31.5 s is above the top of that bracket,
because this night dithered after *every* frame where the archive dithered after every second one.
The consequence is the argument for long subs on this rig, and it is not the read-noise argument:
at 30 s, half the night is overhead before a single photon is counted.

### D84. L32 leaves the queue; `LEGACY` goes 3 → 2
| entry | verdict | where it landed |
|---|---|---|
| L32 the suburban sky rate, to be re-derived from our own frames | **checked, and the answer is that it is not a constant**. Measured green **1.9330 e⁻/px/s** against L32's 1.594 — 21.3% high, with R and B high by 21.1% and 22.0%, the same fraction on all three planes | `sky_constants.json` → `F_sky`, `F_sky_trend`, `L32_comparison` |

**The three planes being wrong by the same fraction is what makes the disagreement readable.** A
21% error in the estimator would have no reason to land identically on planes whose rates differ
by 74%. A different night would. So the magnitude is right and the estimator works, which is what
L32 was worth; the number itself is weather.

**And it moves inside the session too.** `F_sky` rose **+0.143 e⁻/px/s per hour** over 4.8 hours
— +20.7% from the first half of the night to the second — where L32 reported about −5% across two
hours as its target rose. Sky brightness is moon, cloud and town lighting, and MISSION already
extracts `F_sky` per frame from the lights themselves for that reason. This session confirms the
reason rather than supplying a constant that would have contradicted it.

**What the number is not.** It is an **upper bound on true sky**. The box is the darkest of four
corners in a field of NGC 7000 and unresolved nebulosity inside it cannot be separated — the
brightest corner sits 5.0 counts above the darkest. That is the right bound for the model, which
wants the level sitting under the faint signal rather than the zodiacal sky in the abstract.

**Two entries remain in the queue**, L23 and L31, and `LEGACY.md` stays.

---

## 2026-09-19 — Contract 2 is built, and L23 turns out to be two claims

### D85. The pedestal is the fix; the 32-bit float is the belt
L23 said a difference of two 16-bit unsigned images clips every negative value,
halving the apparent read noise, and prescribed subtracting in 32-bit float about a
`+0.5` pedestal with `rescale` and `truncate` off. It was checked the way the entry
demanded — a known sigma injected into a synthetic pair, not a real bias inspected —
and it **splits into two claims that are not equally load-bearing**.

At a realistic bias-pair spread (sigma 20 ADC counts per frame, 28.3 in the
difference, 0.7% of PixInsight's range), all eight combinations of format and
truncation recover the injected sigma **exactly, provided the pedestal is there**.
Every failure is a difference left centred on zero:

| pedestal | format | truncate | result |
|---|---|---|---|
| 0.5 | any of four | any | exact |
| 0.0 | f32 | false | exact — negatives survive in float |
| 0.0 | f32 | **true** | **−41.6%** |
| 0.0 | i16 | false | **+7063%** |
| 0.0 | i16 | **true** | **−41.6%** |

**−41.6% is the half-normal, and "halves" was an approximation.** Clipping a
zero-centred normal at zero leaves `sqrt(1/2 − 1/(2π))` = 0.5838 of the spread.
The engine and numpy agree to two decimals, and `tests/test_pixinsight.py` asserts
the factor in pure numpy so the claim survives without a PixInsight to run.

**The failure mode L23 did not name is the safe one.** Storing a negative in an
unsigned 16-bit container with truncation off gives a sigma seventy times too large
— unmistakable garbage. So `truncate = false` is safe twice: it prevents the quiet
failure, and where it fails it fails loudly. `truncate = true` is dangerous
precisely because it is quiet, **and it is the default**, alongside a sample format
of `SameAsTarget`. A fresh `PixelMath` doing `a - b` lands exactly on the −41.6%.

**Where the float does earn its place is a wide difference.** At sigma 600 counts
per frame, 3 sigma exceeds the 0.5 pedestal and 0.8% of pixels go below zero
anyway; only f32 with truncation off stays exact, against −1.4% and −2.5% for the
others. No bias pair is ever that wide, so the prescribed configuration is kept in
full — but the reasoning is now recorded rather than inherited.

**What was rejected.** Publishing a read-noise constant from this. Contract 2
measures the *arithmetic*, not the sensor; every read noise in this repo already
comes from a pair difference computed in numpy, and none of it moved.

### D86. The console is retrievable after all, and it is what found the rest
`pjsr/NOTES.md` has opened since contract 1 with "PixInsight has no console, and
everything follows from that". That premise stands — console output still reaches
no caller — but **`console.endLog()` returns the log as a string in this build**,
so `harness.jsh` now wraps every run in `beginLog()`/`endLog()` and attaches the
tail to the result on both paths.

**It was not a refinement; it was the only way to diagnose the failure that had
stopped the work.** `ImageIntegration.executeGlobal()` returned a bare `false`
under every combination of rejection, normalization and stack size, across three
launches, with no message anywhere. The reason was in the console: `weightMode`
defaults to **PSF Signal Weight**, which weights each frame by its detected stars,
and a synthetic frame has none — "Zero or insignificant PSF Signal Weight
estimate". So `integrate.js` states its weighting and never inherits it.

Two smaller findings came the same way and are in `NOTES.md`: **three source
images is a hard floor** for `ImageIntegration`, so the N=2 rung of a doubling
ladder cannot be measured through this engine at all — which matters, because
session 03's `eta_comb` ladder on darks has one. And **`for...in` over a process
prototype is an access violation** that takes the core down; probe by name.

### D87. Averaging loses nothing, so `eta_comb` is a measurement of the rejection
Thirty-two synthetic frames, sigma 20 ADC counts injected, ten integrations in one
launch. With rejection off the engine reaches the ideal `sqrt(N)` to within **0.2%
at every rung** from 3 to 32 — scatter on the estimate, not a loss. With Winsorized
sigma clipping at 4.0/3.0 it costs **7.3% at N=3, falling to 1.5% at N=32**.

**That settles what `eta_comb` is a number about.** It is not the arithmetic, which
is exact. It is the combination — the rejection algorithm, its thresholds, the
weighting, and, once frames are registered, the resampling kernel. MISSION already
required its provenance to record the stack size and the rejection settings; this
is the measurement that shows why, since the same setting costs five times more at
N=3 than at N=32.

These frames have no structure, no registration and no outliers, so the rejection
column is the **pure cost of rejecting when there is nothing to reject**. On real
frames it buys something back, and that difference is contract 3's to measure.

### D88. L23 leaves the queue; `LEGACY` goes 2 → 1
| entry | verdict | where it landed |
|---|---|---|
| L23 subtracting two 16-bit unsigned images clips every negative difference | **confirmed, and decomposed**: the clipping is real and costs 0.584 rather than 0.5, but the pedestal alone prevents it at any spread a bias pair has; the float is for a wide difference. A fourth failure mode, unsigned wrap, was not in the claim | `pjsr/NOTES.md` §11, D85; the factor asserted in `tests/test_pixinsight.py` |

`pjsr/NOTES.md` has no *Still unchecked* section any more: L23 was the last
inherited claim about that folder. **One entry remains in `LEGACY.md`**, L31, and it
belongs to the bench light rather than to anything in build step 5.

---

## 2026-09-19 — The model lands, and the line budget goes

### D89. `model.py` is written, and it has no `optimal_t`
The module MISSION exists to produce. Three parts: a **provenance gate** that loads
`results/*.json` and refuses a constant missing any of the six fields, a published null (raising
*with its note*, which is nearly always the instruction for what to use instead), or a name two
files disagree about — `setpoint` is the real case, −10 C from the bench sessions and −20 C from
the cold one, both correct. Then the two gain-dependent terms, and then the model itself.
`tests/test_model.py` loads every committed JSON file through the gate, so a notebook that
publishes without provenance is caught by the suite rather than by a wrong answer later.

**There is no interior optimum in `t`, and the module is shaped around that.** Differentiating
the SNR at fixed wall clock, the stationary condition reduces to `t(R² + A·t_dead) + 2R²·t_dead
= 0`, whose left side is strictly positive for every positive `t`. SNR climbs monotonically with
sub length and flattens toward an asymptote; it never turns over. `eta_comb` pushes the same way,
since a longer sub means fewer subs and this rig's combination efficiency falls with stack size.

So a function called `optimal_t` would have had to invent a stopping rule to return anything at
all. What the model owes the decision instead is **how much of the asymptote a given `t` reaches**
(`efficiency`) and **where the star-colour ceiling bites** (`t_max_colour`); the gap between them
is MISSION's Pareto curve. A test fails if the SNR ever turns over.

**`efficiency` factors into two fractions, and the decomposition is the finding.**
`eff(t) = sqrt( t/(t+t_dead) · A·t/(A·t+R²) )` — the fraction of the night that is exposing,
times the fraction of the noise that is sky and thermal rather than read. Run on the ladder's own
gain of 252 with this project's published constants, the second factor is **0.974 at 15 s**:

| t (s) | exposing | sky-dominated | efficiency |
|---|---|---|---|
| 15 | 0.3228 | 0.9739 | 0.5607 |
| 30 | 0.4881 | 0.9868 | 0.6940 |
| 60 | 0.6560 | 0.9934 | 0.8072 |
| 120 | 0.7923 | 0.9967 | 0.8886 |
| 240 | 0.8841 | 0.9983 | 0.9395 |
| 480 | 0.9385 | 0.9992 | 0.9683 |

**Read noise is already beaten at the shortest rung on the ladder.** The whole sub-length
question on this rig at this gain is `t_dead`, not `R²/t` — which is not what MISSION's own text
expects ("the whole sub-exposure question lives in `R²/t`"), and is a direct consequence of D83's
31.5 s of overhead. 90% of the asymptote needs 136 s, 95% needs 295 s, 99% needs 1570 s.
The prediction is provisional until the constants it eats are published properly — see D90.

**`eta_comb` refused to extrapolate and that is the gate working.** A 15 s sub over a six-hour
night is N=464, and session 03's ladder stops at 128. The short rungs cannot be scored until
`eta_comb` is measured on registered lights, which is contract 3's job.

**No FPN term was added**, though `fpn_term_present` is True and `prnu` is 1.02% of signal. A term
earns its place by changing a decision (MISSION) and nothing has yet shown this one does. Where it
will show up if it does is `eta_comb`, which is where noise that fails to average away is counted.

### D90. Two constants the model needs are not published, and one notebook will fix it
`R(gain)` lives in `bias_sweep.csv` and `ptc_gain.csv` — sweeps, not provenanced JSON — so the
model cannot legally consume it, and the table above was produced by reaching into the CSV by
hand. `linear_to_at_least` stops at gain 200 while the validation ladder sits at 252, so the
star-colour ceiling has no number there.

**Rejected: letting `model.py` read the sweep CSVs directly.** Cheap, and it would put a hole in
the provenance rule on the first day that rule had teeth.

**Chosen:** a numbered notebook assembles `results/model_constants.json` from the published
sweeps, citing the notebook that measured each. It is the first `results/` file derived from
other `results/` files rather than from frames, and its provenance stanzas name the originating
notebook rather than itself.

### D91. The library line budget is removed
It was 1000, then 2000, and both figures were set before the modules they were meant to bind
existed — a tripwire that fired hardest on code nobody had seen yet. With `model.py` written the
package stands at 1850 lines, and the remaining work is contract 3, which lands in
`pixinsight.py`. Re-raising the number a third time would be admitting it was never measuring
anything.

**What it was trying to buy is bought by the rule next door**: a measurement, a threshold or a
correction never moves into a notebook, so the reasoning sits beside the code. Counting lines
while most of them are docstring was measuring the wrong thing. `CLAUDE.md`'s *Library budget*
section is now *Library shape*, and what replaces the count is taste stated so it can be checked:
concise, idiomatic Python — the shortest version a fluent reader would write, not the shortest
possible. Long docstrings welcome, long functions not. The six-module ceiling and the two
invariants that keep the modules apart are untouched.

---

## 2026-09-19 — The constants assemble, and the sub-length question turns out to be about dithering

### D92. `model_constants.json` is published, and the assembler signs only its own work
Notebook `23` wrote `results/model_constants.json`: **11 stanzas, 10 measured and 1 published null
with a reason.** Eight are moved whole from the notebooks that measured them, provenance intact,
with a bracketed prefix added to each note saying which term of the model it feeds. Two the
notebook wrote itself and signed. One is assembled:

**`read_noise_counts` is the point of the exercise.** `R(gain)` existed only in `bias_sweep.csv`,
and a sweep row carries no provenance, so the model could not legally eat it. It is now 62 gains
from 0 to 450 at offset 15, **and its `notebook` field says `03_bias_sweep.ipynb`, not the
assembler.** The chain of custody runs back to the frames; an assembler that signed its own work
would have broken it at the last step. 1,240 frames, per-gain standard error carried as the
uncertainty.

**The gain-domain rule was applied at the boundary, not to the source.** Session 01's rows above
450 stay in `bias_sweep.csv` where it left them — descoping decides what is characterised, never
what is deleted — they simply do not become a constant.

**One record decision was declined rather than made by default.** `g` is published twice: session
02's PTC fit and session 04's restatement after it found offset-state contamination in session
02's bias groups. Session 04's own note says it does not supersede and calls it a record decision.
So `23` moved the PTC table and published `system_gain_restated_move_pct` beside it — the size of
the disagreement, visible in the file the model reads, in a form nothing can eat by accident. The
two agree to better than 0.2% everywhere except **gain 300 (−1.16%) and gain 450 (+1.36%)**.
**The decision is still open.**

**The gap at the validation gain is a null, not an omission.** `linear_to_at_least` was measured at
gains 50, 100 and 200; the NGC 7000 ladder was shot at 252. Deliberately not interpolated: that
constant is the last rung a ladder *proved* straight, at a resolution of one rung, and a value
between two gains would be a guarantee no frame supports. `linear_to_at_ladder_gain` is published
null with that reason, so the consumer raises and quotes it rather than returning a wrong answer.

### D93. Above the HCG threshold, dead time is the whole sub-length question
Notebook `24` reads the file back through `model.py` and runs the model on published constants
alone for the first time. Three things fall out, and none of them is the received framing.

**Read noise in electrons is a step function, and the step is at gain 200.** It falls 3.448 →
0.992 e⁻ across ten gain units, a factor of 3.47, and then only 0.992 → 0.666 over the remaining
two hundred and fifty. That step is why `model.g_at` interpolates between measured rungs instead
of using the fitted gain law, which would smear a discontinuity the sensor really has.

**At a 60 s sub, dead time costs 19.01% of the asymptotic SNR at every gain. Read noise adds:**

| gain | 0 | 50 | 100 | 190 | 200 | 300 | 450 |
|---|---|---|---|---|---|---|---|
| read-noise cost | 13.34% | 9.10% | 7.00% | 4.76% | **0.42%** | 0.28% | 0.19% |

Above the threshold the read term is gone and **`t_dead` is the only thing left**. MISSION's own
text says the whole sub-exposure question lives in `R²/t`; on this rig, at this sky, above HCG, it
does not. That sentence in MISSION is now a hypothesis this project has tested and found
conditional — true below the threshold, false above it.

**And `t_dead` is an observing choice, not a sensor property.** D83's 31.5 s is what dithering
after *every* frame costs. Dithering every second frame instead lifts a 60 s sub from 0.807 to
0.887 of the asymptote — **worth more than every gain change above HCG put together**, and it is a
setting in the ASIAIR rather than a purchase or a bench night.

### D94. Gain 200 dominates everything above it, and that is not a trade
The star-colour constraint makes the longest unclipped sub proportional to `g`. Above the
threshold, efficiency at 60 s moves 0.8065 → 0.8084 from gain 200 to 450 — **0.24%** — while `g`
falls by a **factor of 19**. So there is no point between 200 and 450 that is better at anything:
it is Pareto *dominance*, not a Pareto curve.

MISSION's second assumption said "gain nearly cancels" and expected that to make gain a dull axis.
It does, but only above the threshold, and the reason it matters is the opposite of dull: it means
the gain choice is settled by the *other* constraint, and the answer is the lowest gain above HCG.
Below 200 a real trade remains — read noise still costs 4.8% at gain 190 and 13.3% at gain 0,
against longer unclipped subs to pay for it — but nothing recommends observing there.

**What this is not.** It is not a ranking of the exposure ladder, and `24` says so in its own
purpose. `eta_comb` in this file was measured on **bias stacks** and stalls against a fixed-pattern
floor, falling to 0.536 by N=128; its own note calls it an upper bound on the real loss. A
six-hour night of 15 s subs is N=464, past the end of that ladder, and `model.eta_at` refused to
extrapolate at four of the six rungs — the gate working, not a gap in it. Contract 3 is the
blocker, and it is now the only one for the SNR half of the model.

### D95. `pedestal_counts` joins `model.py`
`pedestal_fit` is published as `A + B·10**(gain/200)` per conversion branch, and the exponent is
not a fitted shape: the control is in units of 0.1 dB, so the amplifier's voltage gain is
`10**(dB/20)` and the analogue part of the pedestal rides on it exactly. Two branches because `B`
falls from 2.67 to 0.97 across the threshold — one fit over the whole domain would be a curve
through two different sensors. Asserted in `tests/test_model.py`, including that the branch change
is a step *down*, since a continuous pedestal there would mean the split was an artefact.

---

## 2026-09-19 - The frames move off C:, and the link that would have hidden it does not exist

### D96. `data/` splits across two drives, and `session06` is the half that stays
C: had 11 GB free against a 13 GB `data/` and a contract 3 that wants several GB of PixInsight
intermediates. The six retired bench sessions - 01-05 and 07, 10.5 GB - moved to
`Z:\pix\_astro\astropix\data\`. Their constants are published, their notebooks are finished, and
nothing re-reads their frames.

**`data/session06` did not move.** It is the 160 NGC 7000 lights of the sky-pair night, and it is
the input contract 3 exists to consume: `results/sky_constants.json` publishes
`eta_comb_registered`, `snr_repeatability` and `ranked_pairs` as nulls whose note reads *"The
frames are on disk and sufficient - only the engine is missing."* Registration and integration
re-read that set many times per run, and `Z:` is `\\ds1513\red` - a NAS over the wire, not a disk.
Moving it would have bought 2.5 GB and paid for it in every PixInsight pass.

**Rejected: moving all of `data/`**, which is what was proposed, for the reason above.

The one other frame a PixInsight contract has wanted from a moved session is notebook `19`'s
single bias, `session02/frames/bias_g200_000.fits`. That is 16 MB read once; it does not argue for
keeping 932 MB local.

### D97. There is no link back, and the notebooks keep their paths
The intent was a junction at each old `data/sessionNN`, so the finished notebooks would still
resolve after the move. Windows refuses. A junction requires a local volume target (*"Zum
Abschliessen dieses Vorgangs sind lokale Volumes erforderlich"*), and a directory symlink, which
does support remote targets, needs admin or Developer Mode - neither available here, and
Developer Mode is unset.

**Chosen: leave the notebooks alone and write the cost down.** Re-running `00`, `03`, `04`, `05`,
`06`, `07`, `09`, `10`, `11`, `13`, `15`, `16` or `19` now means pointing its `DATA` at
`Z:\pix\_astro\astropix\data\sessionNN` by hand. The cost is real and small: every one of those
produced constants that are already published, and `CLAUDE.md`'s bar is *a cell writes it*, not
*it byte-reproduces*. `tests/test_record.py` reads notebook JSON and never touched a frame.

**Rejected: editing thirteen finished notebooks to chase the path.** Changing a completed analysis
for a housekeeping move writes a drive letter into the record of how a constant was measured.
**Also rejected: an elevated shell to create the symlinks.** It is available for the asking, and a
per-machine admin change bought back a path nobody is re-running.

### D98. Contract 3's intermediates have an address
`Z:\pix\_astro\astropix\temp\contract3\`. Calibrated and registered copies of 160 frames are
roughly 5 GB in 32-bit float, and they are disposable by construction - written once, read by
`ImageIntegration`, deleted. They are remote, and that is the right thing to make remote: the
engine streams them, while `session06` is what gets hammered and stays local.

---

## 2026-09-26 - Contract 3 stacks the night, and the model passes while missing in one direction

### D99. The split approach: register each Bayer plane on its own
Contract 3 needed the 147 sky-pair lights on one grid without breaking the rule that every noise
statistic is taken on the CFA sub-planes. `pjsr/register.js` cuts each frame with `SplitCFA` and
registers each plane with `StarAlignment` against the same plane of **one reference for all four
cells** - the cell D frame nearest the middle of the post-flip night, chosen by rule and left out
of every stack, since it is the one frame never resampled. All 584 frame-planes solved, blue
included, at 0.6 px RMS or better.

**Rejected: debayer a copy to find the transforms, then apply them to the mosaic.** It needs a
CFA-aware resampler this build does not expose, and it interpolates across colours, which is the
thing the rule forbids.

Found on the way and recorded in `pjsr/NOTES.md` section 15: StarAlignment writes XISF whatever
extension it is asked for (so `fits.read_xisf` exists, checked against the XISF 1.0 specification
and pixel for pixel against PixInsight's own FITS export); `File.createDirectory` fails on a UNC
path; and the core's error text arrives in the system code page, so `pixinsight.run` reads the
result with `errors="replace"`.

### D100. Noise is measured at 4x4, from differences, and resampling is a wash
Resampling spreads each pixel's noise into its neighbours, so a per-pixel spread on registered
frames reads low. **Chosen: 4x4 binning** (`stats.NOISE_BIN`), which is also the scale of the faint
extended signal MISSION optimises. Binning recovers most of the smear, not all of it: linear
interpolation at a half-pixel shift still reads 0.81 at 4x4 against 0.375 per pixel, asserted in
`tests/test_stats.py`. Noise comes from differences (`stats.diff_sigma`), so no model of the signal
is needed: two registered frames, or two stacks of disjoint frames, differ only by noise.

**`eta_comb_registered` uses the registered single frame as its ideal, not the raw one.** The
principled version - divide by the measured resampling factor, so the ideal is the raw sub the
model's `SNR_sub` describes - was run and read 1.00-1.07, above `sqrt(N)`. Raw frames, lined up by a
whole-pixel shift, carry about 10% more 4x4 noise than white noise would (0.276 against 0.25), and
this night cannot say whether that is sky that did not cancel or correlated noise the sensor has.
Either way it inflates the raw ideal. The resampling factor is published beside the efficiency as
context (0.90 per pixel, 0.95 at 4x4) and nothing divides by it. Denis's call, 2026-09-26.

**A first run got this badly wrong and is recorded so it is not repeated.** It differenced raw
frames *unaligned*, in the sky corner; at 4x4 the dithered stars and nebula outweighed the noise
and the resampling factor came out at 0.42, which no resampling kernel can produce.
`spatial.integer_offset` (phase correlation, whole pixels only, so no noise is moved) replaced it.

**The published efficiency is still high by up to about 5%**, and the no-rejection arm is what
shows it: it reaches 1.05. A single registered pair keeps a little residue that a stack averages
away - seeing differences, half-pixel registration misfit - which inflates the ideal. Said in the
explainer rather than hidden; not corrected, because the size of it is known only to within the
same few percent.

### D101. Contract 3's numbers, and the placeholders they replace
Notebook `25` publishes `results/stack_constants.json`, `stack_ladder.csv` and `stack_pairs.csv`.
`eta_comb_registered` (Winsorized 4.0/3.0, 4x4) is 0.978 / 1.016 / 1.014 / 0.976 / 0.956 at
N = 3 / 4 / 8 / 16 / 18, against session 03's bias ladder at 0.976 / 0.944 / 0.883 for N = 4 / 8 /
16. **Dithered lights do not stall the way the bias stack did**: the fixed pattern that capped the
bias ladder lands on a different sky pixel in every registered frame and averages like noise. N
stops at 18, so nothing here reaches a night of hundreds of short subs.

The SNR estimator repeats to 0.7-3.0% per cell and plane. The repeatability used is the larger of
the protocol's half-split and the scatter of four quarter-stacks, a rule fixed before any number
was seen, because a half-split is a single draw.

**Notebook `17` no longer publishes `eta_comb_registered`, `snr_repeatability` or `ranked_pairs`
as nulls.** They were placeholders for exactly this work, and with the real values in
`stack_constants.json` the same names in two files were a `model.Conflict` waiting for the first
caller. Rerun from local frames; the diff to `results/` is those three stanzas and nothing else.
`sky_pairs.csv` keeps its empty measured columns: its predictions are what `25` reads.

### D102. The definition of done is met, and the model misses in one direction
Three of the four green pairs pass MISSION's test, one of them straddling HCG, and none is a tie:
the closest predicted separation clears its repeatability by 1.75x. `model.verdict` applies the
rule - a tie when the prediction is inside the repeatability, a pass when the winner is right and
the measured ratio is within 10% of the predicted one.

| pair | predicted | measured | verdict |
|---|---|---|---|
| gain 50, 30 -> 120 s | +43.1% | +37.7% | pass |
| gain 200, 30 -> 120 s | +27.3% | +17.6% | pass |
| 30 s, gain 50 -> 200 | +18.5% | +11.7% | pass |
| 120 s, gain 50 -> 200 | +5.4% | -4.6% | fail |

**The 10% bar is loose against a 2-3% measurement, and the misses show it.** In green every miss
has the same sign, a mean of -7.9 points and 1.8 to 4.2 times the repeatability; the one failure is
that shortfall landing on the smallest prediction. Blue misses by -2.6 points on average. Every
pair moves towards less read noise, so a noise term that does not shrink with `t` - MISSION's last
untested assumption - is the leading suspect. Two cheaper suspects push the same way and come
first: the prediction drops `F_obj` from the noise, and uses the -10 C dark bound on a -20 C night.

---

## 2026-09-26 - The green miss was star wings in the noise, and the model was right

### D103. The cheap suspects are ruled out by arithmetic
D102 named two suspects to try before anything costly: the prediction leaves out `F_obj`, and it
uses the -10 C dark bound on a -20 C night. Notebook `27` section 1 puts each one into `17`'s
prediction. Dropping the dark term moves no pair by more than 0.013 points: it is 0.0005 e-/px/s
against a sky near 1.9. Adding `F_obj` moves none by more than 1.52: the object is 6-7% of the sky.
The green misses are 5 to 10 points, so neither suspect comes close.

Chaining the pairs gave a shortfall for each cell, with A as the zero: green B -3.8%, C -5.7%,
D -12.9%. That is the same order as each cell's clipped-pixel fraction (0.006%, 0.019%, 0.026%,
0.096%), and blue, whose stars clip less, misses less. `stats.diff_sigma` clipped star cores at
5 sigma but not the wings of a star whose profile changed between two half-stacks, and those wings
widen the spread more as the stars get brighter in counts. That became the hypothesis.

### D104. One star mask for every cell, and the check replaced before any noise was seen
`spatial.star_mask` finds stars on a deep stack: anything more than 5 sigma above a 31-pixel
running median, grown into a disc. `stats.diff_sigma` gains a `mask`, which leaves out every 4x4
block that touches a masked pixel. `27` builds **one mask for all four cells**, the union over the
sixteen full stacks, so every cell is measured on the same patch of sky.

The verdict mask (`tight`, grown by 3) was fixed in advance, and so was a check mask grown by 6.
**The check was replaced before any noise was measured.** NGC 7000 sits in a Milky Way field, and
the check covered 90% of the signal ROI, leaving 756 blocks, below `diff_sigma`'s floor of 1000.
Growths of 0, 1 and 2 replaced it: if star wings are the cause, the noise should fall as the mask
grows and then level off. `tight` keeps 2427 blocks, 15% of the ROI.

**Rejected: a mask per cell.** That would keep more sky in the cells with fewer visible stars, and
then the four cells would be measured on different patches, which a ranking cannot allow.

### D105. The miss is gone, and it was the measurement
With no mask the re-run reproduces `25` to within 0.22 points on every pair, so what moves below
is the mask. The masked noise falls least in A and most in D, as the stars predicted: green
A -11.5%, C -14.1%, B -17.3%, D -22.8%. B and C swap against their clipped fractions, which are
close. It has already levelled off at growth 0: every growth from 0 to 3 gives the same drop to
within about 2 points. So the excess sat on the star pixels themselves and their
nearest neighbours, not far out in the wings.

| pair | predicted | measured, `25` | measured, masked | verdict |
|---|---|---|---|---|
| gain 50, 30 -> 120 s | +43.1% | +37.5% | +47.1% | pass |
| gain 200, 30 -> 120 s | +27.3% | +17.6% | +30.8% | pass |
| 30 s, gain 50 -> 200 | +18.5% | +11.8% | +15.2% | pass |
| 120 s, gain 50 -> 200 | +5.4% | -4.4% | +2.4% | pass |

**All four green pairs pass, and all four blue ones.** The green mean miss goes from -7.9 points
to +0.3, and what is left has mixed signs: two pairs over, two under, each within about 1-2 times
its repeatability. The published rule fired - every green pair moved by more than its
repeatability - so `27` writes `masked_pairs.csv` and `mask_constants.json`, under new names
(`ranked_pairs_masked`) that sit beside `25`'s rather than replace them.

**So MISSION's last untested assumption survives this night.** Nothing here asks for a noise term
that fails to shrink with `t`. The model was right and the SNR estimator was wrong, most of all in
the cell with the brightest stars.

**What this leaves open, named rather than fixed.**
- **`25`'s other two constants carry the same residue, and neither is re-measured.** Both come
  from `diff_sigma` in the signal ROI with no mask. Neither moves anything today, so a re-measure
  would pin down no model term. `snr_repeatability` decided none of the verdicts above: `27`
  measured each pair's repeatability again under each mask, and the masked verdicts use that. It
  is the `repeatability_pct` column of `masked_pairs.csv`. Every pair is predicted apart by at
  least 3.5 times it, so none is a tie either way. `eta_comb_registered` is not read by the model,
  whose `eta_comb` is still session 03's bias ladder in `model_constants.json`. It falls due the
  day someone proposes switching the model to registered lights, and is measured under the mask
  then.
- **Blue, gain 50, 30 -> 120 s, now overshoots by 9.0 points, 4.8 times its repeatability.** It
  passes the 10% bar, and its sign is opposite to the old green miss, so it is not the same
  problem. It is the largest miss left in units of its own precision, and nothing here explains
  it.
- **The masked noise is measured on the darkest 15% of the ROI**, the gaps between stars. The
  mask is the same in every cell, so the ranking is unaffected, but a masked SNR is not an SNR of
  the whole field and should not be quoted as one.

---

## 2026-10-03 - The star-colour constraint meets real stars, and holds

### D106. Star peaks come from raw subs lined up by whole pixels, not from PixInsight
Notebook `29` tests `model.peak_counts` on the sky-pair night: each star's peak is measured in
cell A, the model predicts it in B, C and D, and the prediction is set against what was measured.
Registration resamples, and resampling smooths a peak, which is the one number being measured. So
nothing is registered. Each raw sub is lined up with `25`'s reference by **whole-pixel shifts, one
per tile of a 4x4 grid** (`spatial.tile_offsets`, `spatial.realign`). One shift per frame was not
enough: the field turns over the night, and the corners drift about 2 px against the centre. A
star's peak is the brightest pixel within 1 px of its listed core (`stats.peaks`), and its peak in
a cell is the median over that cell's subs. The list is `spatial.stars` on the mean of the cell D
subs: 5 sigma above a 31-px running median, and **isolated**, with no other star within 5 px, so a
neighbour's core never sits in the box. 8033 stars.

The two tests and their bars were written into `29`'s purpose cell before any peak was read: the
median ratio of measured to predicted peak within 10% of 1, and the measured clipped fraction
inside the band the prediction gives when every peak is scaled by 0.9 and 1.1.

**A tile can fail, and the first run found it.** In eight cell A subs - the faintest frames of the
night - one tile, nearly always the same starless patch, correlated 50-230 px away. The margin
that keeps every shift inside the frame grew to 227 px and cut a third off every plane. It was
found from the spread between a frame's tiles, not from any peak. `tile_offsets` now fits each
frame's shift and small turn over its tiles, replaces a tile more than 2 px off the fit, and
raises if fewer than half agree. Re-run from the top under the same rules: margin 58 px, and the
verdict did not change.

**Rejected: peaks from `25`'s registered planes.** They exist only as a PixInsight run, and their
peaks are not the camera's.

### D107. All twelve cell-planes pass, and the gain scales exactly while time loses 2%
| cell | what moved from A | peak scale, green | green clipped, measured | predicted band |
|---|---|---|---|---|
| B | t x4 | 0.980, 0.979 | 0.91%, 0.92% | 0.86-1.06%, 0.83-1.10% |
| C | gain 50 -> 200 | 1.000, 1.000 | 1.52%, 1.43% | 1.31-1.68%, 1.28-1.67% |
| D | both | 0.966, 0.977 | 5.39%, 5.44% | 5.18-6.11%, 5.12-6.11% |

Red and blue follow the same pattern, and every cell-plane passes both tests.

**The gain ratio is exact at a star core.** C changes only the gain, and its peaks land at
0.994-1.000 of the prediction, each to about 0.006. `15`'s `g` at 50 and 200, measured on flats,
holds on star peaks.

**Time loses about 2%, and it is real.** B changes only `t`, and its peaks land at 0.979-0.982,
three to four standard errors below 1. D, which changes both, lands at 0.966-0.977, about B's loss
on top of C's none. This is the shape `29`'s purpose named for a star that blurs more in a longer
sub, through guiding and seeing. It is small against the 10% bar, and its sign makes the model
slightly *pessimistic* about long subs: they clip a little less than predicted, and the measured
fractions sit below the centre of the band in seven of the eight B and D cell-planes for that
reason.

**Near the ceiling the diagnostic is inconclusive, and says why.** Binned by predicted level, the
ratio dips by 1-3% in the top bins of every cell. But a star predicted just under 4095 that lands just
over it is read at 4095, which caps its ratio, so the top bins are biased low by construction. A
bend before 4095 on a star core is neither shown nor ruled out. `linear_to_at_least` stays the
ceiling, for MISSION's reason.

**What it publishes.** `results/star_peaks.csv`, one row per star, plane and cell, and
`results/star_constants.json`: `star_peak_scale`, `clipped_star_fraction` measured and predicted,
`star_clipping_verdict`, and `F_star_peak` as measured in A, per plane - the quantity
`model.t_max_colour` takes. **`F_star_peak` belongs to NGC 7000, this night's seeing and this
focus**, and its top is cut off: 8-17 stars per plane clip even in A.

**What this leaves open.**
- **Time's 2% has no model term.** `F_star_peak` is treated as fixed; on this night it falls
  slightly with `t`. It errs on the safe side and moves no decision at this size, so no term is
  added. If a longer sub, or a worse-guided night, made it larger, it would.
- **The Pareto curve itself.** Both halves of the model have now passed on this night. Putting them
  together over `t` and gain is the next notebook's job, and it needs its own agreed purpose.
- **One night, one field.** As for `27`.

---

## 2026-10-03 - The trade-off curve, and gain 50 wins it

### D108. The curve, and the two choices it was drawn under
Notebook `31` draws MISSION's deliverable for NGC 7000 on 2026-09-05. For each setting it computes
the faint-signal SNR over the whole 4.42 h night, in blue, as a share of the best setting, and the
share of `29`'s 8033 stars whose core reaches `linear_to_at_least` in any plane. The curve is the
settings no other setting beats on both. Sub length runs 10-600 s. Gain is **50, 100 and 200
only**, because those are the rungs where a ceiling was proved and `model` does not interpolate one.
Each star's light comes from its median peak in cell A through the new `model.f_star_peak`, the
inverse of `peak_counts`.

Two choices were Denis's, made before it was written:
- **No stacking loss, `eta_comb = 1`.** The bias ladder falls to 0.54 by N=128 and refuses beyond.
  Registered dithered lights measured 0.96-1.02 to N=18. Every setting on the curve needs at least
  25 subs on this night, so **the whole curve sits past N=18**, and `pareto_curve.csv` marks it.
- **A star has lost its colour if its core clips in any plane.**

**Rejected: the model's bias ladder.** It would have punished short subs for a fixed pattern that
dithering moves, and refused every setting past N=128.

`31` writes `results/pareto_curve.csv`, all 255 settings, and `results/pareto_constants.json`, the
63 on the curve. Both are model predictions, nothing measured.

### D109. Gain 50 wins nearly the whole curve, and D94's last paragraph is reversed
57 of the 63 points on the curve are gain 50. Read at a few budgets:

| stars allowed to clip | best setting | SNR, share of best |
|---|---|---|
| 0.5% | gain 50, 50 s | 0.674 |
| 1% | gain 50, 100 s | 0.815 |
| 2% | gain 50, 181 s | 0.894 |
| 5% | gain 50, 477 s | 0.972 |

Gain 100 and 200 appear only at the top, where 10-26% of stars clip, for the last 1-2% of SNR.

**Why: dead time, not read noise.** Gain 200 fills a star's core about six times faster, so for the
same clipping it needs subs about six times shorter, and every sub costs 31.5 s of overhead. At
1.9% clipped, gain 200 at 30 s reaches 0.709 and gain 50 at 181 s reaches 0.894. Gain 50's extra
read noise costs less than the night gain 200 spends not exposing.

**D94 is reversed in part.** Its first claim stands: gain 200 dominates everything from 250 to
450. Its last paragraph does not: *"nothing recommends observing below 200"* was reasoned without
real stars, and with them gain 50 is on the curve almost everywhere. `24` carries the same sentence
and is left as written, a record of what was believed then.

**What the result rests on, and which way each pushes.**
- **`eta_comb = 1` can only flatter gain 200.** Gain 200 needs the shorter subs and so the bigger
  stacks; any real stacking loss that grows with N hurts it more. A measured loss would widen gain
  50's lead, not close it.
- **`t_dead` decides it, and `t_dead` is a choice.** 31.5 s is dithering after every frame. With
  no overhead at all, gain 200's near-zero read noise would win at the same clipping. Somewhere in
  between the answer flips, and dithering less often is a setting in the ASIAIR (D93). Where it
  flips is not computed here.
- **The curve starts at 0.24% clipped.** The 19 stars already clipped in A are counted clipped
  everywhere, so no setting can show less. Below that the curve says nothing.

**What this leaves open.**
- **Where the gain answer flips with `t_dead`.** The next question this curve raises, and the
  cheapest to answer: arithmetic on published constants, no bench night.
- **Whether the mount tracks 181-477 s.** The curve's best points are long subs, and the mount's
  limit on sub length is unmeasured.
- **One night, one field**, as for `27` and `29`.

---

## 2026-10-04 - Where dead time flips the gain, and it is out of reach

### D110. The flip is computed from the published curve, not redrawn
Notebook `33` answers D109's first open question. It takes `31`'s curve and sweeps `t_dead` from
0 to the measured 31.46 s in 0.1 s steps. **Clipping is read from `pareto_curve.csv` unchanged**,
because it is a property of one sub and does not depend on dead time. Only the sub count moves, so
only the SNR is recomputed, with `model.snr_sub` and `model.subs_in`, and checked against `31`'s
`snr_B` at 31.46 s to 1e-6. Same night, same plane, same gains, same 10-600 s grid,
`eta_comb = 1` as agreed for `31`.

Dead time becomes a cadence through `t_dead(k) = download + settle / k`. The split is
`t_dead_decomposition`'s, inferred and not measured, so both downloads in the record are carried:
the archive's 0.68 s (not ours) and our night's 7.99 s upper bound.

**Not priced: what dithering less does to stacking.** `eta_comb` was measured only at every frame
and only to N=18. Fewer dither positions can only lose more, so every flip and every gain in `33` is
the most favourable case for dithering less, and for gain 200 most of all.

`33` writes `results/dither_flip.csv` and `results/dither_flip_constants.json`, model predictions.
`34` reads them back.

### D111. Gain 200 needs under 3.4 s, and the download alone may be 8 s
| stars allowed to clip | gain 200 beats gain 50 below | dithering needed, download 0.68 s | download 7.99 s |
|---|---|---|---|
| 1% | 3.4 s | every 12th frame or rarer | never |
| 2% | 3.3 s | every 12th frame or rarer | never |
| 5% | 3.4 s | every 12th frame or rarer | never |

At 0.5% gain 200 has no sub short enough on the grid. Gain 100 never beats gain 50 from 0.5% to 5%.
**The 10% row is the grid's edge, not physics**: gain 50's best sub there is the grid's last, 600 s,
clipping 5.8%, and `33`'s note says so.

**Even at zero dead time gain 200 wins by under 8%**, against the 27% it loses today. The one check
the record allows, the archive's 17-20 s when dithering every second frame, fits the 7.99 s download
(19.7 s) better than the 0.68 s one (16.1 s). **Gain 50 stays the setting.**

**Dead time is the lever, not gain.** At gain 50, dithering every 4th frame instead of every frame
buys 7-10% SNR at 1% clipped and about 2% at 5%, under either download. That is the upper bound,
for the reason in D110.

**What this leaves open.**
- **The download alone.** A few frames with dithering off, timestamps read, decides whether the
  flip is reachable at all.
- **Stacking loss at a lower cadence**, which decides whether the 7-10% survives. A night, not
  arithmetic.
- **Whether the mount tracks long subs**, as in D109.

---

## 2026-10-04 - The archive check was read wrong, and session 08 goes out to settle it

### D112. D111's archive check is withdrawn
D111 said the archive's 17-20 s, dithering every second frame, "fits the 7.99 s download better",
and `34` concluded the flip was "probably out of reach". **That was wrong.** The check used our
night's inferred settle, 30.8 s. The archive's own settle was about 35 s (`protocols/06-sky-pair.md`),
and with it the archive's 0.68 s download gives 18.2 s, inside its range. Both downloads fit, and
the archive measured the fast one directly, on frames that skipped a dither.

What stands from D111: the flip at 3.3-3.4 s, the cadences in its table, gain 200's ceiling of under
8% at zero dead time, and **gain 50 as the setting**. What changes: whether the flip is reachable is
**open**, not "probably not". `34`'s text is corrected to say so; no number in `results/` moves.

### D113. Session 08: one setting, dithering every fourth frame
`protocols/08-dither-cadence.md`. NGC 7000 at gain 50, 120 s, −10 °C, dither every 4 frames, one
moonless evening. One setting, so a dither landing on some frames treats no setting unfairly - the
reason session 06 dithered every frame does not apply.

Three frames in four have no dither in front of them, which measures the download directly and
turns `t_dead_decomposition` from inferred to measured. The night also extends `eta_comb` past
N=18 at the new cadence, and repeats session 06's cell B for star clipping on a second night.

**The decision rule, fixed before the data**: every-4th-frame dithering is kept if
`eta_comb(4 per position) / eta_comb(every frame)` stays above 0.92-0.94 at matched N, the break-even
for its predicted +6.4% to +8.6% SNR. 120 s rather than 180 s was Denis's choice, for star colour.

The protocol opens with a checklist, at Denis's request, whose first item is the −10 °C setpoint
session 06 missed.

---

## 2026-10-06 - Session 08 is checked before any notebook, and it ran

### D114. Session 08 passes its blocking gates; three things it did not deliver as planned
Checked from headers, pixels and the ASIAIR and PHD2 logs before `35` exists. 150 lights and
20 + 20 bias, gain 50, offset 15, 120 s, every frame −10.0 to −10.5 °C. Gate 1: step 16 on all four
planes of all 40 bias frames. Gate 5: a long gap before every fourth frame, 37 of 37. Bracket
pedestal 64.73 counts at both ends against `bias_sweep.csv`'s 64.76. Session 06's green cloud test
rejects nothing.

**What did not go to plan.**
- **The meridian flip came after frame 28, at 21:19 local.** The protocol said NGC 7000 transits
  "around 20:10 local"; it transits at about **21:20 CEST**. A flip before the first frame was
  impossible without waiting an hour. The error was in the protocol, not at the mount. Timing uses
  all 150 frames, since rotation moves no gap; anything that compares pixels uses the 122 after the
  flip, as `17` did.
- **The ASIAIR refocused every 2 hours**, before frames 57 and 113 (6792 → 6736 → 6703 steps). Not
  in the protocol, and not harmful: rule 3 excludes both gaps and the flip's.
- **The framing is off session 06's**, measured from both nights' plate solves: 204 px between the
  two reference frames, up to about 320 px between others.

**Decided with Denis.**
- **The ROIs follow the sky, not the pixels.** Both boxes are moved by the plate-solved offset so
  they cover the patch session 06 measured. Every cross-night number tonight is "same field", and a
  shift of 200 px near the centre changes the vignetting less than it would change the stars.
- **`data/session08` stays on C:**, the second on-sky exception beside session 06, for the same
  reason: PixInsight re-reads it many times. 5.5 GB for both. `CLAUDE.md` is changed to say so, and
  the protocol's "copy to Z:" line with it.

**The logs settle one more thing.** The ASIAIR log times every dither: 37 settles, mean 34.5 s,
one of them a timeout at 61 s before frame 101. The gaps give 34.2 s. The guide log is kept, but
gate 3 stays the cloud test: a guiding threshold chosen after seeing the night would be fitted to it.

---

## 2026-10-06 - Dithering every fourth frame is dropped

### D115. Session 08's verdict: keep dithering every frame
`35` ran the analysis half of `protocols/08-dither-cadence.md` and wrote
`results/cadence_constants.json` and `results/cadence_frames.csv`.

**The dead time is measured, not inferred.** Download 0.686 ± 0.006 s, on 112 frames with no dither
in front: the archive's 0.68 s, now ours. Settle 34.2 ± 1.9 s, against the ASIAIR log's 34.5 s over
37 dithers. Every timing prediction in the protocol landed inside its range. The 7.99 s bound in
`sky_constants` `t_dead_decomposition` is superseded as the working figure; it stays where it is.

**The download came out fast, so the threshold is 0.92.** The ratio
`eta_comb(4 per position) / eta_comb(every frame)` at matched N:

| N | 3 | 4 | 8 | 16 | 18 |
|---|---|---|---|---|---|
| ratio | 0.898 ± 0.024 | 0.902 ± 0.022 | 0.937 ± 0.017 | 0.967 ± 0.010 | 1.007 ± 0.022 |

It fails at 3 and 4, and the rule asks for every rung. **Verdict: drop it, dither every frame.**

**It is a wash, not a loss.** Tonight's own break-even, from tonight's dead times, is 0.914. The two
failing rungs sit under it by less than one standard error. Dithering every fourth frame neither
clearly wins nor clearly loses, and the rule was written to keep it only on a clear win.

**The loss is real, not the cross-night comparison.** The same-night control, one frame per
position, gives tonight's ladder at 0.92 of it at N = 3, 0.91 at 4 and 0.97 at 8: the same shape,
with no second night or setpoint involved. The mechanism is measured directly: 40% of a registered
single frame's noise in the greens is fixed to the sensor at 4x4 (R 44%, B 30%), and four frames at
one position carry that share together instead of averaging it.

**`t_dead` at this cadence, decided with Denis.** Published as `download + settle / 4`,
9.23 ± 0.48 s, not as rule 4's night mean, 8.64 ± 1.28 s. The three excluded interruptions, the flip
and two autofocus runs, each held a dither. That leaves 23.3% of the counted gaps as dithers instead
of 25%, so the night mean describes a night slightly better than a clean one. Both are published,
and they agree within their errors, which is the test of the cadence formula the protocol asked for.
This departs from rule 4 as written; the note on `t_dead` says so.

**What it changes.**
- **No model constant moves.** `model_constants` `t_dead` stays session 06's every-frame
  31.5 ± 10.4 s. Tonight's every-frame equivalent, 34.9 ± 1.9 s, is inside it.
- **The flip is not pursued.** With a fast download, gain 200 could have reached its 3.4 s only by
  dithering every 12th frame or rarer (D111). Every fourth frame already gives its gain back, and a
  rarer cadence has fewer positions still. **Gain 50 stays the setting**, and so does dithering
  every frame.
- **Star clipping, second night:** 1.42% of the shared star list clipped in some plane, against
  1.22% on session 06's cell B for the same stars. Across tonight's three focus positions,
  1.46-1.53%. A curve drawn from one night is good to about a sixth of its value on another.
- **`F_sky` green 2.13 e-/px/s**, against session 06's 1.93. A by-product, recorded and not acted on.

**Open, named rather than fixed.** Past N = 18 tonight's registered ladder reads 0.90 at 32 and at 56.
The model's `eta_comb` there still comes from the bias stack (0.79 at 32, 0.67 at 64), which its
note calls an upper bound on the loss. Tonight's numbers are on sky and registered, but at the wrong
cadence. Whether the model takes them is a conversation, not a default.

`36_cadence_read.ipynb` is drafted as the explainer; its purpose waits on Denis's agreement.

---

## 2026-10-06 - The stacking loss past 18 frames stays where it is

### D116. The model keeps the bias-stack `eta_comb`; session 08's ladder is evidence, not a constant
D115 left open whether the model takes session 08's on-sky ladder past N = 18. **It does not.**
`model_constants` `eta_comb` stays the bias stack (0.79 at 32, 0.67 at 64), the upper bound on the
loss its note already calls it. Session 08's 0.90 at 32 and at 56 is on sky and registered, but
dithered every fourth frame, and D115 measured that cadence carrying fixed-pattern noise that every
frame does not. It is the wrong cadence for the setting we keep.

**It changes no decision, which is why it is not adopted.** `31`'s curve was drawn with
`eta_comb = 1`, not with either ladder. D109 showed any real loss that grows with N can only hurt
gain 200, which needs the bigger stacks. Session 08 now shows that loss is real on sky past N = 18,
so the curve's assumption is shown to favour gain 200, and gain 50's lead is safer for it. No
number in `results/` moves.

**Reopens only** if a night dithered every frame stacks past N = 18; that ladder would replace the
bias stack as the measured value.

---

## 2026-10-06 - LEGACY.md is deleted with one claim untested

### D117. The panel warm-up stays a precaution, and the queue goes
LEGACY.md held one entry, L31: whether the bench panel drifts while it warms. Its other half had
already been settled by session 05, which did not reproduce the retired project's 1.79% scatter.
What remained needed one twenty-minute trace from a cold panel. **Denis chose not to run it.**

**What it changes.**
- `protocols/light-source.md` item 1, the ten-minute warm-up, **stays** as an untested precaution.
  It costs less than the test that would retire it. Its status note now says so.
- LEGACY.md is deleted, its boot-list item and the harvesting rule leave CLAUDE.md, and its tests
  leave `tests/test_record.py` and `tests/__main__.py`. The repo is back to four Markdown files.
- `Lnn` labels in the code stay. They mark where each claim landed.

**Reopens only** if a light session's data shows a drift the warm-up does not explain.

### D118. FINDINGS.md is deleted; its one unique line moves to CLAUDE.md
Denis asked whether `FINDINGS.md` held anything not recorded elsewhere. Almost nothing:
- the 12-bit container is CLAUDE.md's units rule;
- the MAD floor and whole-frame `std` are in `stats.py` and notebooks `00`-`02`;
- the NGC 7000 grid is D45 and notebook `02`;
- the 14% of archive frames off setpoint is D36.

Two parts were behind the record. It said the pedestal is digital and does not vary; session 03
found discrete black-level states, and `09` found them analog (`offset_state_mechanism` = H2). It
said the 684 `light`-as-`dark` frames were open; they were resolved into four populations.

**The one thing found nowhere else was why -10 C.** -20 C is out of reach on summer nights:
archive flats commanded -20 C read up to +4.5 C, rechecked against `frame_index.csv` today. That
line, and "match calibration by achieved temperature", now sit in CLAUDE.md's rig section.

`test_nothing_cites_findings` goes with the file. The repo is down to three Markdown files.

---

## 2026-11-21 - The on-sky sets leave C:, and the working-drive rule loses its exception

### D119. Every session is on Z:; nothing in the project expects frames on C:
A check of the environment found no `data/` folder on C: at all. Sessions 06 and 08, which
CLAUDE.md said stayed local, are at `Z:\pix\_astro\astropix\data\` beside the bench sessions:
160 files (2.5 GB) and 1083 files (39.0 GB). The rule described a disk that no longer exists.
**Denis asked for the project to stop expecting data on C:.**

**What it changes.**
- CLAUDE.md's working-drive rule has no exception: every session is on `Z:`. The two-sources
  rule and the layout block say the same.
- Notebooks `17`, `25`, `27`, `29` and `35` join the list of finished notebooks that still say
  `data/sessionNN` and are pointed at `Z:` by hand on a re-run, for the reason the bench sessions'
  notebooks were left alone (2026-09-19): a drive letter does not belong in the record of how a
  constant was measured. No notebook is edited.
- `protocols/08-dither-cadence.md` copies the night to `Z:` again.
- Lessons already read their frames from `Z:` and need nothing.

**What it costs.** Re-running contract 3 or the cadence ladder now reads its frames over the
network, many times per run. That was the whole reason for the exception. A run that needs the
speed copies its frames to C: for the run and deletes them after.
