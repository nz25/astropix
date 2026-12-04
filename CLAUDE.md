# CLAUDE.md

How a session boots. Read these first, in this order:

1. `MISSION.md` — what Denis is trying to understand, and how we know it has landed
2. `docs/curriculum-tree.md` — the parts of the course, where we are, what to open next
3. this file — how we work, and the rules about the data
4. `results/` — the answer key: the measured numbers a lesson's guesses are checked against

`Lnn` labels in the code and below name claims inherited from the retired attempts. The queue
that held them is gone; each label marks where its claim was checked and landed.

## Document status

**`MISSION.md` and this file are canonical.** Every live rule is stated in one of them, in
full. Nothing you are required to follow lives behind a citation: if understanding a rule means
opening a second document, the rule is in the wrong place. If a rule turns out to be wrong,
change it *here* — deliberately, in conversation — never work around it, and never leave the
written rule and the working practice disagreeing.

The repo holds a few other Markdown files, and none of them is read for rules. They are named
here once, so a new session knows what each is for and does not reach for one to find a rule:

- **`DECISIONS.md` is the archive.** Append-only history of what changed and why: choices made,
  choices rejected, and the work that followed from them. It is a log, and the name is older
  than the habit. Open it when you want the reasoning *behind* a rule — never to find out what the
  rule is. Never edit it; a reversal is a new dated entry.
- **`docs/` holds the course's working files.** `curriculum-tree.md` is the map: the parts
  and the initiatives, what is agreed, what is open. Read it for where we are, never for a rule. `harvest.md`
  and `old-mission.md` are records of the project as it was, and are not edited.

## The user

Denis. Fluent in Python — do not explain the language. He wants the *signal-processing
reasoning* made explicit, and intuition over formalism.

**He is the student, and the course is for him.** Go slow, basics first, one level at a
time, and go deeper only when he says he is ready. He predicts before he looks, and he
writes the closing notes of each lesson himself.

**Do not run ahead of him.** The last version of this project passed its test after he had
stopped following. If he has stopped following, stop and go back. A lesson finished without
him is the failure, not the progress.

**Scope discipline is still a feature request.** A lesson, a notebook or a line of code that
teaches nothing he asked to understand is not a harmless extra.

## Rules that are not negotiable

**New measurements come only from an initiative's nights** — the *Build* rule and
*Initiatives* in `MISSION.md`; cite them, do not restate them. The rules below were written for
measuring. They are **frozen, not repealed**: they say how every number in `results/` was made,
so a lesson that reads those numbers leans on them. They apply in full to every initiative's
night, and to a lesson the day it cannot work without a new measurement. Outside those, nothing
here is a to-do. Each rule is revisited — kept, reworded
or dropped, by Denis — when the lesson that covers it is done.

**A lesson is a small notebook in `lessons/`.** Before each cell that shows an answer, Denis
writes his guess into the notebook; the cell then shows the answer from his own frames. His
closing notes go in the notebook's last cell. A lesson uses only code that already exists.

- **Noise statistics happen on the CFA mosaic, split into RGGB sub-planes. Never debayer first.**
  Interpolated pixels have correlated noise and silently invalidate every variance estimate.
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
  **ZWO's published curves for this camera are in `vendor/asi585specs/`** — three charts, the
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
  ceiling remain in `results/bias_sweep.csv`, because descoping decides what we characterise
  and is never a licence to delete a measurement. Cite this rule; do not restate it.- **One unit, and this is where it is defined: the ADC count.** The camera digitises to 12 bits
  and stores the value bit-shifted x16 into a 16-bit FITS container, so a stored value is 16x the
  number the ADC actually produced. Measured, not assumed: `mult16_frac` in
  `results/frame_index.csv` is that check, and it is run on the index rather than believed.
  **Everything this project measures, publishes or models is in ADC counts = stored / 16.** Full
  scale is **4095**, and header `EGAIN` — quoted per ADC count — applies directly, with no
  factor to remember. That is the whole point of the convention. Pedestals are not quoted
  here: they are published with provenance in `results/bias_constants.json`.
  Cite this rule; do not restate it.
  - `stats.to_adc` is the only conversion, and it raises rather than truncate.
  - `fits.read` returns stored values untouched: the check that licenses the conversion cannot be
    run on data that has already been converted.
  - **Stored units survive in exactly four places, all deliberate.** The raw reader and its
    `% 16` test; `mult16_frac` itself, which is the check and not a curiosity; L01's
    white-balance step-of-16 diagnostic in gate 1 of every bench protocol, which goes vacuous in ADC
    counts; and the PixInsight boundary, where PI normalises by 65535, so a PI value converts as
    `v * 65535 >> 4` and **never** as `v * 4095` (L20 — 65535/16 is 4095.9375).
- **Two data sources, and only one of them owes us anything.**
  1. **`data/` — frames captured for this project.** Bench runs and deliberate on-sky tests, shot
     to a protocol in `protocols/` at -10 C. Gitignored. **Headers are trusted in full, type
     label included**, because the protocol is what set them. Every published constant comes from
     here. A session lives in `data/` on C: while it is being worked on, and is archived to
     `Z:\pix\_astro\astropix\data\` once it is finished. The working-drive rule under
     *Environment* gives the paths and the reason.
  2. **`Z:\pix\_astro\raw\_by_type\{light,dark,flat,bias}` — the historic archive.** Frames
     from a year of ordinary imaging, shot before this project or any of its conventions existed.
     It is a **test corpus** — real pixels to exercise code against, and the route into the
     NGC 7000 exposure ladder — and **no published constant comes from it**. Mixed gains,
     exposures and setpoints (it holds -20 C material; the -10 C convention came later). Indexed
     in `results/frame_index.csv`.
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
     - **Frozen while an analysis is producing numbers for `results/`** — refresh the index
       between runs, never during. New frames land in `raw\_inbox\`, not in the archive.
     - **If a frame or a verdict looks unreliable, reshoot.** Reasoning around suspect frames
       costs more than re-taking them and leaves a number nobody can defend.
- **If something cannot be done properly, say so and state the fallback.** Never substitute a
  mismatched dark, flat or constant silently.
- **A measurement must name what it pins down:** a term in the SNR equation, or an initiative's
  question that its protocol states. If it names neither, we do not run it.

## How work is recorded

These are rules, not conventions. **The record is the only thing that survives a restart**, and
work that outruns its record is work that has to be done again.

- **Reusable code lives in the `astropix/` package.** If a function will be called twice, it
  belongs in a module with a test. One-off analysis belongs in a notebook and stays there.
- **The library does one frame; the notebook does the loop.** `astropix` reads a frame, measures
  it, and describes it. Walking directories, deciding what to re-read, checkpointing, progress
  and assembling a table are *orchestration*, and they belong in the notebook that does them,
  where they can be read and changed without touching the library. What must never move into a
  notebook is physics: a measurement, a threshold, a correction. If a notebook cell starts
  deciding what a number *means*, the meaning is in the wrong place.
- **Nothing appears in `results/` except through a notebook.** Every file there is written by a
  cell in a numbered notebook, so the route from frames to a published number is readable end to
  end. Asserted by `tests/test_record.py`, which reads the notebook JSON and needs neither Z: nor
  an execution.
- **Notebooks are committed with their outputs stripped.** Run them freely — a working copy full
  of outputs is what a notebook is *for* — but what git stores is source only: no `outputs`, no
  `execution_count`. A pasted table is not a record; the numbers belong in `results/`, where they
  carry provenance and a diff means something. There is no `nbstripout` filter configured, so
  this is a manual step before staging, and `tests/test_record.py` checks what `HEAD` actually
  holds rather than trusting anyone to remember.
- **Nothing is committed without Denis's review and explicit confirmation.** Finish the change,
  run the suite, say what changed and what it cost — then stop, and leave it in the working tree.
  A commit is a claim that the work was checked, and the only person who can make that claim is
  the one who checked it. Silence is not confirmation and neither is an approving remark about
  the work; the instruction to commit is. This covers everything that moves the record —
  `commit`, `push`, `amend`, `rebase`, `reset` — and it is not waived by a previous session
  having said yes, because approval is given for a change, not for a habit.

The bar is *a cell writes it*, not *it byte-reproduces*: re-running an acquisition correctly
yields a **new** snapshot, and demanding byte equality would forbid the artifacts that cost hours
to make.

- **A measuring notebook is followed by an explaining one.** The pair is the unit of work: the
  numbered notebook that talks to the camera and writes `results/` is written for someone
  *checking* it, and a second numbered notebook reads those published files back and explains
  what was done, why, and what it changed, for someone *deciding what to do next*. The explainer
  measures nothing and writes nothing; if it ever disagrees with `results/`, `results/` is right
  and the explainer is the bug. Splitting them is what lets the first stay dense and the second
  stay slow, instead of one notebook doing both badly. The statistics they lean on are explained
  once, in `00`, and cited from there rather than re-derived per session.

## Library shape

Six modules — `fits.py`, `spatial.py`, `stats.py`, `model.py`, `asi.py`, `pixinsight.py`.
A seventh is a conversation, not a commit. Notebooks are the workspace and the narrative; the
library is only the distilled residue; `results/` is the record of truth.

**There was a line budget here and it is gone.** It was 1000, then 2000, and both figures were
set before the modules they were meant to bind existed — a tripwire that fired hardest on code
nobody had seen yet. What it was trying to buy was *the cost of holding the physics in your
head*, and the rule that actually buys that is the one next door: a measurement, a threshold or
a correction never moves into a notebook, so the reasoning sits beside the code. That rule is
worth more than any line count, and counting lines while most of them are docstring was
measuring the wrong thing.

**What replaces it is taste, stated so it can be checked.** Library code is **concise and
idiomatic Python** — the shortest version a fluent reader would write, not the shortest
possible. Long docstrings are welcome and long functions are not; a module that grows because
it is explaining itself is healthy, and one that grows because it has started orchestrating is
the thing the budget was ever for.

**Two invariants keep the first three apart.** *Only `spatial.py` and `stats.py` touch pixel
arrays* — `fits.py` moves bytes and never interprets a value. And *nothing in the package
loops over frames*: every function here takes one frame, or one array, and returns. `spatial.py`
asks *where* things are: the Bayer lattice today, vignetting and source detection when something
needs them. `stats.py` asks *how much* they vary, and carries the frame verdict those
numbers support. The dependency chain is one-way: `fits.py` → `stats.py` → `spatial.py`.
`model.py` sits at the end of it and touches no pixels at all: it reads published constants,
refuses the ones without provenance, and does arithmetic.

`tests/` carries no physics and nothing imports it. It mirrors the package: one
`test_<module>.py` per library module.

## Layout

```
astropix/     one frame at a time -- fits (bytes) | spatial (where) | stats (how much)
tests/        one test_<module>.py per library module
notebooks/    numbered, narrative, markdown + code
lessons/      the course's lesson notebooks; Denis's guesses and closing notes live in them
data/         gitignored; the sessions being worked on now. Finished sessions are archived to
              Z: -- see Environment
protocols/    numbered capture protocols, `light-source.md`, and the panel itself
              (grey-patch.html + patch-server.py); these are *run*, not just read
pjsr/         headless PixInsight scripts
results/      committed CSV (sweeps) and JSON (constants with provenance)
docs/         the course: the curriculum tree, the harvest of the old project, the old mission
processing/   the PixInsight recipe from session 08 and its star-measuring script; a reference
              for the last part of the course, followed so far without being understood
reference/    gitignored; third-party texts. A source of hypotheses to check, never of constants
vendor/       third-party binaries and vendor documents; licence or source beside each.
              asi585specs/ holds ZWO's published curves and the tables read off them
```

## Environment

- Python 3.14 venv. The packages and their versions are `requirements.txt`; it is the only
  place they are written down, because a version repeated here is a version that goes stale
  silently.
- PixInsight: `C:\Program Files\PixInsight\bin\PixInsight.exe`, driven headless via PJSR.
- ZWO SDK: vendored at `vendor/zwo-asi-sdk/ASICamera2.dll` (MIT), loaded with
  `zwoasi.init(...)` from `asi.py`.
- **C: is the working drive, and since the new laptop (2026-11-28) it has room — about 700 GB
  free.** So work happens locally: a session being captured, analysed or processed lives in
  `data/` on C:, where every read is a disk read. **`Z:` is the archive.** A session moves there
  once it is finished: its constants are published, or its processing is done.
  - **`Z:` is a NAS over the wire** (`\\ds1513\red`), not a disk. Every read of it crosses the
    network, and it may be asleep: check that `Z:` answers before blaming the code.
  - **Archived sessions are at `Z:\pix\_astro\astropix\data\`** — bench sessions 01-05 and 07,
    moved there on 2026-09-19 once their constants were published, and the on-sky sessions 06 and
    08, which joined them later. Lessons name the `Z:` path directly.
  - **The finished notebooks still say `data/sessionNN`.** To re-run one, copy its session back
    into `data/` for the run, and the notebook works unchanged; delete the copy afterwards, since
    `Z:` holds the original. Editing finished notebooks to chase a path was rejected because it
    writes a drive letter into the record of how a constant was measured. The affected notebooks
    are `00`, `03`-`07`, `09`-`11`, `13`, `15`-`17`, `19`, `25`, `27`, `29` and `35`, all of them
    done. `tests/test_record.py` never read the frames and is unaffected.
  - **PixInsight re-reads its inputs many times per run, so it runs on local frames.** Its
    intermediates (calibrated, debayered and registered copies, tens of GB per run) go beside the
    session on C:, as WBPP's `wbpp/` folder does. They are disposable: delete them once the
    masters are checked, and never archive them to `Z:`.
  - **Room on C: is not unlimited.** Check free space before a run that writes tens of GB, and
    archive finished sessions rather than letting `data/` grow.
  - **The historic archive stays on `Z:` and is never copied to C:.**

## The rig

ZWO ASI585MC Pro (OSC, RGGB, 3840x2160, 2.9 um, 12-bit ADC — see the units rule above)
on a SharpStar SQA55 (263-264 mm, f/4.8), ZWO AM5N mount, ASIAIR Plus, ZWO EAF.
32 mm f/4 guide scope. **Filter: a 2" Astronomik L-1 UV/IR-cut, screwed to the scope by
2026-12-04** (ordered 2026-11-29), so it stays on for a whole night. Every frame before that date,
the historic archive and the M33 night of 2026-11-14 included, is unfiltered. Frames on either
side of it need their own flats and their own SPCC sensor curves: `Sony Color Sensor R/G/B`
before, `Sony IMX 462-662-585-UVIRCut R/G/B` after.

**Cooling: -10 C** for every bench run and for the model's first pass, which treats temperature
as fixed rather than as an axis — a simplification to be revisited when the thermal term is
explored. **Why -10 and not -20: -20 is out of reach on summer nights.** The cooler gives what it
can without complaint; the archive holds flats commanded -20 C that read +4.5 C. So match
calibration by *achieved* temperature, never by setpoint.
