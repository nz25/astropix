# projects/ — one target, from capture to the finished picture

A project takes one target from capture to the finished picture, with questions of its own. Its
folder keeps what is worth keeping: its night protocols, its processing record, what it taught,
and its final picture. Its frames stay in `data/`.

## A project's folder

- **Numbered in the order the projects start, and named for the target**: `001_ngc7000`,
  `002_m33`, `003_double_cluster`, and next `004_<target>`. The numbered folders are the index.
- **`README.md` opens with a status line**, then the project's questions, its nights and what it
  taught. Denis's closing lines from each analysis go there.
- **A night's protocol lives in the folder of the project it serves**, and takes the next session
  number across the whole repo: after session 09 comes 10, whatever the project. A night that
  serves two projects lives in one of them; the other keeps its own half (questions, guesses,
  predictions and analysis rules) and points to the night, as session 09 does.
- **Denis writes his guesses into the protocol**, under *Denis's guesses*, before the first frame.
- **`processing.md` records how the picture was processed, in the shape of M33's**
  (`002_m33/processing.md`): every setting read back from the saved files' own process history or
  the WBPP log after the work, the reason beside every step chosen by eye, one numbered saved file
  per step, the numbers end to end, the files to keep, and *If doing it again*.
- **`001_ngc7000/processing.md` holds session 08's PixInsight recipe, followed so far without
  being understood.** Later projects start from it.
- **The final picture is a JPEG beside them**, exported from the last saved file. Edit that file
  and export again, never the JPEG.
- **Third-party images stay out of git**, in `data/`, like the Double Cluster's sample
  (`data/download.png`).

## Nights and processing

- **A night or an analysis reads `rig/CLAUDE.md` first.** Its frozen measuring rules apply in
  full, gate 1 included.
- **PixInsight re-reads its inputs many times per run, so it runs on local frames.** Its
  intermediates (calibrated, debayered and registered copies, tens of GB per run) go beside the
  session on C:, as WBPP's `wbpp/` folder does. They are disposable: delete them once the
  masters are checked, and never archive them to `Z:`.
- **A learning that holds beyond one target moves out of the project**: into `rig/README.md` if
  it is about the gear, the sky or the software, into the course if it is theory.
