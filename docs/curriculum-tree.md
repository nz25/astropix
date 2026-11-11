# astropix curriculum: photon to picture

## Lineage
- Previous version: astropix as a decision engine (this repo up to commit `36d7a43`, 2026-10-06).
  Harvest: `docs/harvest.md`.
- Old goal: pick the best capture settings from measured evidence; done means the model passes
  a ranking test.
- New goal: understand the path from incoming photon to final image -- my sky, my rig, my
  software -- well enough to reason out why a setting or a processing step makes sense.
- What changed, and why: the machine passed the test, not Denis. "At some point along the way,
  I gave up on understanding and let you drive it until mission completion." After that he shot
  and processed by recipe. The image is the means; "shaping a better me" is the end.
  Processing, ruled out before, is now in.

## Dropped
- Old-archive index: a validation aid, not something to understand.
- Record and rules, as a subject: governance scaffolding. A single rule comes back only as a
  `learned:` line where a lesson needs it.
- The ranking test as the definition of done: it was passed by the machine.
- A better answer: gain 50 stays. The aim is to know why, not to improve it.

## Retelling
astropix built a model that picks my capture settings. It passed its test, but I never
understood it. So the project becomes a course for one student: me. It follows a photon from
the sky through the scope and camera, into one exposure, a night of them, and the finished
picture. Nothing new gets built; the old measurements are the lab. A part is done when I can
predict results before I look, pass a short test, and have written the notes myself.

## Next
Stopped at the root gate on 2026-11-11, root agreed. Suggested next branch: **Noise basics**,
because every other part leans on it and Denis says it has not landed yet. Nothing is
mid-discussion. `MISSION.md` now states the new goal; the old one is `docs/old-mission.md`.
`CLAUDE.md` is patched to match (decision 8). Nothing is committed: `docs/` is untracked,
and the `MISSION.md` and `CLAUDE.md` changes are in the working tree, waiting for Denis.

## Tree
- [agreed] Root: Denis can follow a photon from the sky to the finished picture on his rig, and
  say at each step why a setting or a processing step makes sense, without notes.
  - not in scope: mount, guiding and focus (they appear only as "things that blur a star");
    new gear; a better answer than gain 50.
  - order: the parts follow the photon.
  - [open | high | ~2 levels | adapt] 1. Noise basics: what noise is, why averaging helps, how
    to measure it.
    - from: `notebooks/00_statistics.ipynb`
    - learned: starting from basics and descending only when Denis confirms he is ready was the
      promising path. It has not landed yet, so keep this part small. (harvest: Record and rules)
  - [open | medium | ~3 levels | new + adapt] 2. The rig: scope and camera. Unknown: how much
    star-size evidence is already in the frames.
    - scope half (new): aperture, focal length, image scale, seeing and sampling, how big a
      star lands on the pixels.
    - camera half (adapt): how a photon becomes a number.
    - from: `notebooks/03`-`16`, `results/*_constants.json`, `vendor/asi585specs/`
    - learned: the camera hid things no spec sheet shows -- white balance baked into "raw", a
      black level that jumps between states, a ceiling set by the converter. (harvest: Camera
      bench)
    - [parked] "Why are my stars blown?" The course must let Denis answer this himself.
      Claude's unchecked guess: not the small sensor; partly the 55 mm aperture; mostly big
      pixels against small stars, and a stretch that lifts stars with the nebula.
  - [open | high | ~2 levels | adapt] 3. One exposure: what lands in a sub, signal against
    noise, when a longer sub helps.
    - from: the model section of `docs/old-mission.md`, `astropix/model.py`, `notebooks/17`-`18`,
      `23`-`24`
    - learned: when the model and the measurement disagreed, the measurement was wrong -- star
      wings inflated the noise estimate. (harvest: Sky model and its test)
  - [open | medium | ~2 levels | adapt] 4. A night of exposures: stacking, dithering, dead
    time, the trade against star colour. Unknown: the evidence is one field.
    - from: `notebooks/25`-`36`, `results/stack_*`, `pareto_*`, `cadence_*`
    - learned: dead time between subs picks the gain, not read noise. (harvest: The answer)
    - leans on part 2 for star size.
  - [open | low | ~3 levels | new] 5. Stack to picture: what each processing step does to the
    numbers. Unknown: only a recipe exists.
    - reference: `processing/README.md` (a recipe, followed without understanding)
    - leans on part 2 for star size.
    - [parked] the blown-stars question lands here too: the stretch.

## Decisions
| # | Node | Decision | Rejected | Why | By | Capacity |
|---|------|----------|----------|-----|----|----------|
| 1 | Root | New tree, in this same folder. The old results are the lab. | Reopening one branch of the old project; a new folder. | The goal changed at the root, and the old work is the lesson material. | Denis | normal |
| 2 | Root | A part is in Denis's head when he predicts before he looks inside each lesson, and passes a short test written by Claude at the end of the part. | The old definition of done (the model passes a ranking test); prediction alone. | Last time the machine did the predicting. | Denis | normal |
| 3 | Root | No new nights and no new library code, unless a lesson cannot work without it. The product is course notes. | More measuring; more tooling. | The two projects before astropix were courses and died when the code outgrew one head. Notes without code avoid that. | Denis | normal |
| 4 | Root | Claude writes each lesson. Denis closes it with three to five lines in his own words, which Claude checks. | Claude writes all the notes. | Notes he writes stay in his head; notes Claude writes would be another recipe. | Denis | normal |
| 5 | Root | Optics, image scale, seeing and sampling are in, as the scope half of part 2. | Leaving them out (first draft); hanging them on Noise basics (Denis's first idea). | They are needed for the blown-stars question and a whole picture. Noise basics has not landed yet and should stay small; the scope comes before the camera on the photon's path. | Denis, on Claude's proposal | normal |
| 6 | Root | `MISSION.md` is replaced by a short new mission (goal, the three-part done rule, pace, what we do not do). The old one is kept whole as `docs/old-mission.md`. The parts are listed only in this tree. | Leaving the old mission in place; a full rewrite of `CLAUDE.md` at the same time. | Every session reads the mission first, and the old one would start Claude driving again. Rewriting the rulebook now would be Claude driving on a document Denis cannot yet judge. | Denis, on Claude's proposal | normal |
| 7 | Root | Ideas are the spine of the course. Denis's own frames are the lab. `results/` is the answer key a guess is checked against. | `results/` as the cornerstone (Claude's loose first wording, "the measurements are the lab"). | A course built around 42 result files becomes a tour of the old machinery, which is what Denis got lost in. Looking at his own frames teaches more than a table. | Denis, on Claude's proposal | normal |
| 8 | Root | `CLAUDE.md` gets four small patches: the boot order reads this tree; the section about Denis says go slow and do not run ahead; the measuring rules are marked frozen, not repealed; `docs/` is named in the document list and the layout. Every physics rule stays word for word. | A full rewrite of the rulebook. | A fresh session must not read the old habits. Each physics rule is revisited by Denis when the lesson that covers it is done. | Denis, on Claude's proposal | normal |

## Open questions
- What form a lesson takes (a notebook in the style of `00`, or plain notes), and where Denis's
  own notes live. Blocks part 1.
- How much star-size evidence the existing frames hold. Blocks the scope half of part 2.
- The physics rules in `CLAUDE.md` are untouched. Each is revisited (kept, reworded or
  dropped, by Denis) when the lesson that covers it is done. Blocks nothing.
- Proposed for the cross-project about-me file on 2026-11-11, not yet answered by Denis: "A
  project is not done for me until the understanding is in my own head." Blocks nothing.

## Handoff log
| Node | Depth at handoff | Confidence at handoff | Decisions made | Later changed by user |
|------|------------------|-----------------------|----------------|-----------------------|
