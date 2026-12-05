# lib/ — the code every track shares

`astropix/` is the library, installed into `.venv` from `pyproject.toml`, so every folder of the
repo imports it. `tests/` mirrors it. `pjsr/` holds the PixInsight scripts that `pixinsight.py`
drives, with `NOTES.md` on how PixInsight behaves headless. `vendor/zwo-asi-sdk/` is the camera
SDK that `asi.py` loads. `tools/` holds the grey-patch panel and its server, which are *run* at
the bench beside `rig/protocols/`, and `star_core.py`, which measures how much of each star a
stretch turns into a bright core.

The suite runs from the repo root: `.venv\Scripts\python.exe -m pytest lib/tests`. The
dependency-free runner, `..\.venv\Scripts\python.exe -m tests` from inside `lib/`, cannot supply
pytest's fixtures, so the tests that take `tmp_path` or a parameter fail there and pass under
pytest.

## Library shape

Six modules — `fits.py`, `spatial.py`, `stats.py`, `model.py`, `asi.py`, `pixinsight.py`.
A seventh is a conversation, not a commit. Notebooks are the workspace and the narrative; the
library is only the distilled residue; `rig/results/` is the record of truth.

**There was a line budget here and it is gone.** It was 1000, then 2000, and both figures were
set before the modules they were meant to bind existed — a tripwire that fired hardest on code
nobody had seen yet. What it was trying to buy was *the cost of holding the physics in your
head*, and the rule that actually buys that is the one in *How work is recorded*, in the root
`CLAUDE.md`: a measurement, a threshold or a correction never moves into a notebook, so the
reasoning sits beside the code. That rule is worth more than any line count, and counting lines
while most of them are docstring was measuring the wrong thing.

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
