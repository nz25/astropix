# CLAUDE.md

How a session boots. This file is always read first. Then read what the table names for the
session's track, and nothing more until the work needs it.

| session | read next | for |
|---|---|---|
| **learning** | `learn/CLAUDE.md`, `learn/curriculum-tree.md`; a lesson that needs a new measurement adds `rig/CLAUDE.md` | the course: a lesson, a test, the tree |
| **project** | `projects/CLAUDE.md`, the project's `README.md`; a night or an analysis adds `rig/CLAUDE.md` | one target, from capture to the finished picture |
| **rig** | `rig/CLAUDE.md`, `rig/README.md` | the gear, the sky and the software; a bench or sky test |
| **code** | `lib/CLAUDE.md` | the `astropix` library, its tests and its tools |

`rig/results/` is the answer key: the measured numbers a lesson's guesses are checked against.

`Lnn` labels in the code and in the CLAUDE.md files name claims inherited from the retired
attempts. The queue that held them is gone; each label marks where its claim was checked and
landed.

## Mission

Understand how a photon from my sky becomes my finished picture, on the rig I own.
Well enough to say, at each step, why a setting or a processing step makes sense.
Without notes.

The picture is the means. The understanding is the end.

### Three tracks

The project is here to help me grow as an astrophotographer, and the course is one part of
that. It runs on three tracks, each in its own folder:

- **The rig** (`rig/`): understanding and enhancing my rig, my sky and my software. The camera,
  the scope and its filter, the mount, guiding and focus, the sky I shoot under, and PixInsight.
  The camera's measurements live here.
- **The course** (`learn/`): the statistics and theory behind capturing and processing well. It
  follows the photon: sky, scope, camera, one exposure, a night of exposures, the picture. Noise
  basics come first, because everything else leans on them. The parts, and where we are in them,
  are in `learn/curriculum-tree.md`.
- **Projects** (`projects/`): one target from capture to the finished picture, one goal at a
  time, divide and conquer. Each project states its own questions and keeps its protocols, its
  processing record, what it taught and its final picture. Stars come first, to nail down their
  size and colour. Narrowband may come later, and other things I do not know yet.

Education stays in focus. A project or a rig test may do one thing the course may not: shoot new
nights, each to a numbered protocol that names the questions it answers. The course's habits still
hold: I write my guesses before a night, and I close its analysis with three to five lines in my
own words, which Claude checks.

### How we know

Not a feeling: a passed test, and this time I am the one who takes it. A part of the
course is done when all three hold:

- **I predicted before I looked.** Each lesson ends with me guessing a number or an
  outcome from my own data, then checking it against what was measured.
- **I passed a short test** at the end of the part, written by Claude, taken without notes.
- **I wrote the notes.** Claude writes the lesson. I close it with three to five lines in
  my own words, and Claude checks them.

### The pace

One level at a time, basics first. We go deeper only when I say I am ready.
**Claude does not run ahead of me.** If I have stopped following, the work stops too.
A lesson I cannot follow is the bug.

### What we do not do

- **Build.** No new library code, unless a lesson, a project or a rig test cannot work without
  it. No new nights, except for a project or a rig test. My own frames are the lab, and
  `rig/results/` is the answer key.
- **Improve the answer.** Gain 50, subs of about two minutes, a dither after every
  frame: that stays for the course. A project may change how a picture is exposed
  and processed. Either way, the aim is to know why.

### Where this came from

Until October 2026 this project was a decision engine: a measured model that picks
gain and sub length. The model passed its test. I did not. I stopped following partway
and let Claude drive. That mission is kept whole in `rig/old-mission.md`, and its
numbers still stand. Where the code or a protocol says "MISSION", it means that file.

Then it was a course, and from December the stars initiative ran beside it. On 2026-12-05 it
took three tracks, each in its own folder, and the mission moved into this file.

## Document status

**Every CLAUDE.md is canonical**: this one, and one in each of `lib/`, `rig/`, `learn/` and
`projects/`, holding the rules for the files beside it. Every live rule is stated in one of them,
in full, and in only one. Nothing you are required to follow lives behind a citation: if
understanding a rule means opening a second document, the rule is in the wrong place. If a rule
turns out to be wrong, change it *here* — deliberately, in conversation — never work around it,
and never leave the written rule and the working practice disagreeing.

The repo holds other Markdown files, and none of them is read for rules. They are named here
once, so a new session knows what each is for and does not reach for one to find a rule:

- **State documents say where things stand.** `learn/curriculum-tree.md` is the course's map:
  the parts, what is agreed, what is open. `rig/README.md` is the rig, the sky and the software
  as they are, and the questions open about them. Each project's `README.md` opens with its
  status. Read them for where we are, never for a rule.
- **Protocols and processing records are run, not read for rules**: `rig/protocols/`, a
  project's night protocols, and its `processing.md`.
- **The archive is the project as it was, and is not edited.** `rig/DECISIONS.md` is the history
  of what changed and why, closed on 2026-12-05: choices made, choices rejected, and the work that
  followed from them. Open it when you want the reasoning *behind* a rule — never to find out
  what the rule is. `rig/old-mission.md` is the decision engine's mission. `learn/decisions.md`
  holds the course's decisions and lineage; it grows as the course agrees things, and like the
  archive it is read for reasons, never for rules.
- **Older text cites "CLAUDE.md"** — the code, and the protocols in `rig/protocols/` — from when
  there was only one. The rule it means now lives in the CLAUDE.md beside the files it governs:
  the units, CFA statistics and the record in this one, the measuring rules in `rig/CLAUDE.md`,
  the library's shape in `lib/CLAUDE.md`.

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

They hold on every track. The frozen measuring rules are in `rig/CLAUDE.md`, and the lesson
rule in `learn/CLAUDE.md`.

- **Noise statistics happen on the CFA mosaic, split into RGGB sub-planes. Never debayer first.**
  Interpolated pixels have correlated noise and silently invalidate every variance estimate.
- **One unit, and this is where it is defined: the ADC count.** The camera digitises to 12 bits
  and stores the value bit-shifted x16 into a 16-bit FITS container, so a stored value is 16x the
  number the ADC actually produced. Measured, not assumed: `mult16_frac` in
  `rig/results/frame_index.csv` is that check, and it is run on the index rather than believed.
  **Everything this project measures, publishes or models is in ADC counts = stored / 16.** Full
  scale is **4095**, and header `EGAIN` — quoted per ADC count — applies directly, with no
  factor to remember. That is the whole point of the convention. Pedestals are not quoted
  here: they are published with provenance in `rig/results/bias_constants.json`.
  Cite this rule; do not restate it.
  - `stats.to_adc` is the only conversion, and it raises rather than truncate.
  - `fits.read` returns stored values untouched: the check that licenses the conversion cannot be
    run on data that has already been converted.
  - **Stored units survive in exactly four places, all deliberate.** The raw reader and its
    `% 16` test; `mult16_frac` itself, which is the check and not a curiosity; L01's
    white-balance step-of-16 diagnostic in gate 1 of every bench protocol, which goes vacuous in ADC
    counts; and the PixInsight boundary, where PI normalises by 65535, so a PI value converts as
    `v * 65535 >> 4` and **never** as `v * 4095` (L20 — 65535/16 is 4095.9375).
- **If something cannot be done properly, say so and state the fallback.** Never substitute a
  mismatched dark, flat or constant silently.

## How work is recorded

These are rules, not conventions. **The record is the only thing that survives a restart**, and
work that outruns its record is work that has to be done again.

- **Reusable code lives in the `astropix` package, in `lib/astropix/`.** If a function will be
  called twice, it belongs in a module with a test. One-off analysis belongs in a notebook and
  stays there.
- **The library does one frame; the notebook does the loop.** `astropix` reads a frame, measures
  it, and describes it. Walking directories, deciding what to re-read, checkpointing, progress
  and assembling a table are *orchestration*, and they belong in the notebook that does them,
  where they can be read and changed without touching the library. What must never move into a
  notebook is physics: a measurement, a threshold, a correction. If a notebook cell starts
  deciding what a number *means*, the meaning is in the wrong place.
- **Nothing appears in `rig/results/` except through a notebook.** Every file there is written by
  a cell in a numbered notebook, so the route from frames to a published number is readable end
  to end. Asserted by `lib/tests/test_record.py`, which reads the notebook JSON and needs neither
  Z: nor an execution.
- **Notebooks are committed with their outputs stripped.** Run them freely — a working copy full
  of outputs is what a notebook is *for* — but what git stores is source only: no `outputs`, no
  `execution_count`. A pasted table is not a record; the numbers belong in `rig/results/`, where
  they carry provenance and a diff means something. There is no `nbstripout` filter configured,
  so this is a manual step before staging, and `lib/tests/test_record.py` checks what `HEAD`
  actually holds rather than trusting anyone to remember.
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

## Environment

- Python 3.14, in `.venv` at the repo root. The packages and their versions are
  `requirements.txt`; it is the only place they are written down, because a version repeated here
  is a version that goes stale silently. Its last line installs `lib/` in editable mode, so
  `import astropix` works from every folder: run pip from the repo root, and pick `.venv` as the
  notebook kernel.
- PixInsight: `C:\Program Files\PixInsight\bin\PixInsight.exe`, driven headless via PJSR.
- ZWO SDK: vendored at `lib/vendor/zwo-asi-sdk/ASICamera2.dll` (MIT), loaded with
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

**A change to the rig is dated here, with what it makes obsolete**, as the filter is above.
`rig/README.md` keeps the list of changes.

**Cooling: -10 C** for every bench run and for the model's first pass, which treats temperature
as fixed rather than as an axis — a simplification to be revisited when the thermal term is
explored. **Why -10 and not -20: -20 is out of reach on summer nights.** The cooler gives what it
can without complaint; the archive holds flats commanded -20 C that read +4.5 C. So match
calibration by *achieved* temperature, never by setpoint.
